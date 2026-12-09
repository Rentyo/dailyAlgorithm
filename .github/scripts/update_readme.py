import calendar
import json
import os
import re
import subprocess
from datetime import datetime
from urllib.parse import quote
from zoneinfo import ZoneInfo

SOLVED_AC_HANDLE = "olevelo"
KST = ZoneInfo("Asia/Seoul")
ROOT_README = "README.md"
GRASS_SVG_PATH = ".github/assets/grass.svg"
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

    header = f"# 백준 - {problem['folder_tier']}\n\n| 날짜 | 문제 번호 | 문제 이름 | 난이도 |\n| :---: | :---: | :--- | :---: |\n"

    if os.path.exists(readme_path):
        with open(readme_path, "r", encoding="utf-8") as f:
            content = f.read()
    else:
        content = header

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


def load_solved_counts() -> dict[str, int]:
    """루트 README.md의 숨김 주석에서 날짜별 풀이 수 로드"""
    if not os.path.exists(ROOT_README):
        return {}
    with open(ROOT_README, "r", encoding="utf-8") as f:
        content = f.read()

    m = re.search(r"<!--\s*SOLVED_COUNTS:\s*(\{.*?\})\s*-->", content)
    if not m:
        return {}
    try:
        data = json.loads(m.group(1))
        return {str(k): int(v) for k, v in data.items()}
    except (json.JSONDecodeError, ValueError):
        return {}


def get_cell_color(count: int) -> str:
    if count <= 0:
        return "#ebedf0"
    if count == 1:
        return "#9be9a8"
    if count == 2:
        return "#40c463"
    return "#216e39"


def render_grass_svg(solved_counts: dict[str, int], last_solved: str) -> None:
    """연도 및 월별로 구분된 잔디밭 SVG 이미지 생성"""
    os.makedirs(os.path.dirname(GRASS_SVG_PATH), exist_ok=True)
    years = sorted({int(d[:4]) for d in solved_counts.keys()}, reverse=True)
    if not years:
        years = [int(last_solved[:4])]

    width = 620
    year_block_height = 260
    height = 60 + len(years) * year_block_height + 12
    total_days = len(solved_counts)

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        f'  <rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="10" fill="#ffffff" stroke="#e1e4e8" />',
        f'  <text x="24" y="34" font-family="-apple-system, BlinkMacSystemFont, Segoe UI, Helvetica, Arial, sans-serif" font-size="16" font-weight="700" fill="#24292f">{SOLVED_AC_HANDLE}</text>',
        f'  <text x="{width - 24}" y="34" text-anchor="end" font-family="-apple-system, BlinkMacSystemFont, Segoe UI, Helvetica, Arial, sans-serif" font-size="12" font-weight="600" fill="#57606a">마지막 풀이: {last_solved} · 누적 {total_days}일</text>',
    ]

    for idx, year in enumerate(years):
        base_y = 60 + idx * year_block_height
        svg.append(
            f'  <text x="24" y="{base_y + 16}" font-family="-apple-system, BlinkMacSystemFont, Segoe UI, Helvetica, Arial, sans-serif" font-size="14" font-weight="700" fill="#24292f">{year}년</text>'
        )

        for month in range(1, 13):
            row_y = base_y + 28 + (month - 1) * 18
            svg.append(
                f'  <text x="24" y="{row_y + 11}" font-family="-apple-system, BlinkMacSystemFont, Segoe UI, Helvetica, Arial, sans-serif" font-size="11" fill="#57606a">{month}월</text>'
            )
            days_in_month = calendar.monthrange(year, month)[1]
            for day in range(1, days_in_month + 1):
                date_str = f"{year:04d}-{month:02d}-{day:02d}"
                color = get_cell_color(solved_counts.get(date_str, 0))
                cell_x = 62 + (day - 1) * 17
                svg.append(
                    f'  <rect x="{cell_x}" y="{row_y}" width="13" height="13" rx="3" fill="{color}"><title>{date_str}</title></rect>'
                )

    svg.append("</svg>")

    with open(GRASS_SVG_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(svg) + "\n")


def render_root_readme(solved_counts: dict[str, int], last_solved: str) -> None:
    """루트 README.md에 마지막 푼 날짜, solved.ac 배지, 잔디 SVG 렌더링"""
    badge_url = f"http://mazassumnida.wtf/api/v2/generate_badge?handle={SOLVED_AC_HANDLE}"
    solved_ac_profile = f"https://solved.ac/{SOLVED_AC_HANDLE}"
    serialized = json.dumps(dict(sorted(solved_counts.items())))

    content = (
        "# dailyAlgorithm\n\n"
        f"- **마지막으로 푼 날짜:** `{last_solved}`\n\n"
        f"[![Solved.ac 프로필]({badge_url})]({solved_ac_profile})\n\n"
        f"![잔디밭](./{GRASS_SVG_PATH})\n\n"
        f"<!-- SOLVED_COUNTS: {serialized} -->\n"
    )

    with open(ROOT_README, "w", encoding="utf-8") as f:
        f.write(content)


def main() -> None:
    today = get_today_kst()
    event_name = os.getenv("GITHUB_EVENT_NAME", "push")

    problems = parse_latest_commit_problems()

    if not problems and event_name == "workflow_dispatch":
        problems = scan_all_existing_problems()

    if not problems and event_name != "workflow_dispatch":
        return

    for problem in problems:
        update_tier_readme(problem, today)

    solved_counts = load_solved_counts()
    added_count = len(problems) if problems else 0
    solved_counts[today] = max(solved_counts.get(today, 0) + added_count, 1)

    render_grass_svg(solved_counts, today)
    render_root_readme(solved_counts, today)


if __name__ == "__main__":
    main()
