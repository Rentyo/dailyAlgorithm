import calendar
import json
import os
import re
import subprocess
from datetime import datetime
from urllib.parse import quote
from zoneinfo import ZoneInfo

KST = ZoneInfo("Asia/Seoul")
ROOT_README = "README.md"
BASE_DIR = "백준"


def run_git(args: list[str]) -> str:
    # 한글 폴더명이 깨지지 않도록 core.quotepath=false 적용
    result = subprocess.run(
        ["git", "-c", "core.quotepath=false", *args],
        capture_output=True,
        text=True,
        check=False,
    )
    return result.stdout.strip()


def get_today_kst() -> str:
    return datetime.now(KST).strftime("%Y-%m-%d")


def parse_latest_commit_problems() -> list[dict]:
    """가장 최근 커밋에서 추가/수정된 백준 문제 정보 추출"""
    raw = run_git(["show", "--name-status", "--pretty=format:%s", "HEAD"])
    if not raw:
        return []

    lines = raw.splitlines()
    commit_subject = lines[0]

    # 커밋 메시지 앞부분의 세부 난이도 추출 (예: [Bronze IV] -> Bronze IV)
    tier_match = re.match(r"^\[([^\]]+)\]", commit_subject)
    exact_tier = tier_match.group(1) if tier_match else None

    problems = {}
    pattern = re.compile(r"^([AM])\s+백준/([^/]+)/(\d+)\.\s*(.+?)/[^/]+$")

    for line in lines[1:]:
        m = pattern.match(line.strip())
        if not m:
            continue
        _, folder_tier, prob_num, prob_title = m.groups()
        key = (folder_tier, prob_num)
        problems[key] = {
            "folder_tier": folder_tier,
            "prob_num": prob_num,
            "prob_title": prob_title,
            "tier": exact_tier if exact_tier else folder_tier,
        }

    return list(problems.values())


def scan_all_existing_problems() -> list[dict]:
    """수동 실행(workflow_dispatch) 시 기존 폴더의 문제들을 초기화하기 위한 스캔"""
    problems = []
    if not os.path.isdir(BASE_DIR):
        return problems

    for folder_tier in sorted(os.listdir(BASE_DIR)):
        tier_path = os.path.join(BASE_DIR, folder_tier)
        if not os.path.isdir(tier_path):
            continue
        for entry in sorted(os.listdir(tier_path)):
            m = re.match(r"^(\d+)\.\s*(.+)$", entry)
            if m and os.path.isdir(os.path.join(tier_path, entry)):
                prob_num, prob_title = m.groups()
                problems.append(
                    {
                        "folder_tier": folder_tier,
                        "prob_num": prob_num,
                        "prob_title": prob_title,
                        "tier": folder_tier,
                    }
                )
    return problems


def update_tier_readme(problem: dict, today: str) -> None:
    """각 난이도 폴더 내 README.md 테이블에 문제 추가"""
    tier_dir = os.path.join(BASE_DIR, problem["folder_tier"])
    os.makedirs(tier_dir, exist_ok=True)
    readme_path = os.path.join(tier_dir, "README.md")

    header = (
        f"# 백준 - {problem['folder_tier']}\n\n"
        "| 날짜 | 문제 번호 | 문제 이름 | 난이도 |\n"
        "| :---: | :---: | :--- | :---: |\n"
    )

    if os.path.exists(readme_path):
        with open(readme_path, "r", encoding="utf-8") as f:
            content = f.read()
    else:
        content = header

    # 이미 테이블에 등록된 문제 번호면 중복 추가 방지
    if re.search(rf"\|\s*\[?{re.escape(problem['prob_num'])}\]?(?:\(|\s*\|)", content):
        return

    folder_name = f"{problem['prob_num']}. {problem['prob_title']}"
    encoded_folder = quote(folder_name)
    prob_link = f"[{problem['prob_num']}](https://www.acmicpc.net/problem/{problem['prob_num']})"
    title_link = f"[{problem['prob_title']}](./{encoded_folder})"

    new_row = f"| {today} | {prob_link} | {title_link} | {problem['tier']} |\n"

    if not content.endswith("\n"):
        content += "\n"
    content += new_row

    with open(readme_path, "w", encoding="utf-8") as f:
        f.write(content)


def load_solved_dates() -> set[str]:
    """루트 README.md의 숨김 주석에서 기존 잔디 날짜 목록 로드"""
    if not os.path.exists(ROOT_README):
        return set()
    with open(ROOT_README, "r", encoding="utf-8") as f:
        content = f.read()

    m = re.search(r"<!--\s*SOLVED_DATES:\s*(\[.*?\])\s*-->", content)
    if not m:
        return set()
    try:
        return set(json.loads(m.group(1)))
    except json.JSONDecodeError:
        return set()


def render_root_readme(solved_dates: set[str]) -> None:
    """루트 README.md에 마지막 푼 날짜 및 연도/월별 잔디밭 렌더링"""
    sorted_dates = sorted(solved_dates)
    last_solved = sorted_dates[-1] if sorted_dates else "-"
    years = sorted({int(d[:4]) for d in sorted_dates}, reverse=True)

    lines = [
        "# dailyAlgorithm",
        "",
        f"- **마지막으로 푼 날짜:** `{last_solved}`",
        f"- **누적 잔디 일수:** `{len(sorted_dates)}일`",
        "",
    ]

    for year in years:
        lines.append(f"## 📅 {year}년")
        lines.append("")
        lines.append("| 월 | 잔디밭 (1일 ~ 말일) | 달성 |")
        lines.append("| :---: | :--- | :---: |")

        for month in range(1, 13):
            days_in_month = calendar.monthrange(year, month)[1]
            cells = []
            solved_count = 0
            for day in range(1, days_in_month + 1):
                date_str = f"{year:04d}-{month:02d}-{day:02d}"
                if date_str in solved_dates:
                    cells.append("🟩")
                    solved_count += 1
                else:
                    cells.append("⬜")
            grass_bar = "".join(cells)
            lines.append(f"| **{month}월** | {grass_bar} | {solved_count} / {days_in_month} |")

        lines.append("")

    # 상태 보존용 메타데이터 (GitHub 화면에는 보이지 않음)
    lines.append(f"<!-- SOLVED_DATES: {json.dumps(sorted_dates)} -->")
    lines.append("")

    with open(ROOT_README, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def main() -> None:
    today = get_today_kst()
    event_name = os.getenv("GITHUB_EVENT_NAME", "push")

    problems = parse_latest_commit_problems()

    # 수동 실행 시 기존에 이미 올라가 있던 문제(예: 2439번)도 테이블에 반영
    if not problems and event_name == "workflow_dispatch":
        problems = scan_all_existing_problems()

    # 백준 문제 커밋이 아니고 수동 실행도 아니면 종료
    if not problems and event_name != "workflow_dispatch":
        return

    for problem in problems:
        update_tier_readme(problem, today)

    solved_dates = load_solved_dates()
    solved_dates.add(today)  # 오늘 날짜만 잔디에 추가
    render_root_readme(solved_dates)


if __name__ == "__main__":
    main()
