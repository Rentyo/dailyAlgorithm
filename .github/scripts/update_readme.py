import os
import re
import subprocess
from datetime import datetime
from urllib.parse import quote
from zoneinfo import ZoneInfo

# ==========================================
# 본인 백준(solved.ac) 아이디와 테마를 입력하세요
SOLVED_AC_HANDLE = "본인_백준_아이디"
MAZANDI_THEME = "warm"  # "warm", "cold", "dark" 중 선택
# ==========================================

KST = ZoneInfo("Asia/Seoul")
ROOT_README = "README.md"
BASE_DIR = "백준"


def run_git(args: list[str]) -> str:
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


def render_root_readme(last_solved_date: str) -> None:
    """루트 README.md에 마지막으로 푼 날짜와 mazandi 프로필 카드 렌더링"""
    mazandi_url = (
        f"http://mazandi.herokuapp.com/api?handle={SOLVED_AC_HANDLE}&theme={MAZANDI_THEME}"
    )
    solved_ac_profile = f"https://solved.ac/{SOLVED_AC_HANDLE}"

    content = (
        "# dailyAlgorithm\n\n"
        f"- **마지막으로 푼 날짜:** `{last_solved_date}`\n\n"
        f"[![mazandi profile]({mazandi_url})]({solved_ac_profile})\n"
    )

    with open(ROOT_README, "w", encoding="utf-8") as f:
        f.write(content)


def main() -> None:
    today = get_today_kst()
    event_name = os.getenv("GITHUB_EVENT_NAME", "push")

    problems = parse_latest_commit_problems()

    # 수동 실행 시 기존에 이미 올라가 있던 문제도 난이도별 테이블에 반영
    if not problems and event_name == "workflow_dispatch":
        problems = scan_all_existing_problems()

    if not problems and event_name != "workflow_dispatch":
        return

    for problem in problems:
        update_tier_readme(problem, today)

    render_root_readme(today)


if __name__ == "__main__":
    main()
