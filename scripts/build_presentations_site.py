#!/usr/bin/env python3
"""Build a clean, self-contained static presentations site from the Courses repo.

Scans `<course>/lesson-<NN>/index.html` across all courses, copies ONLY the
presentation `index.html` files into `dist_presentations/<course>/<N>/index.html`
(stripping `lesson-` and leading zeros: `lesson-01` -> `1`, `lesson-12` -> `12`),
adds `.nojekyll`, and generates a Material Design 3 root landing page.
"""

from __future__ import annotations

import argparse
import html
import re
import shutil
from collections import defaultdict
from pathlib import Path

LESSON_DIR_RE = re.compile(r"^lesson-(\d+)$")
TITLE_RE = re.compile(r"<title>(.*?)</title>", re.IGNORECASE | re.DOTALL)

COURSE_LABELS = {
    "3d-school-junior": ("3D School Junior", "7–9 ani"),
    "3d-school-start": ("3D School Start", "10–12 ani"),
    "3d-school-pro": ("3D School Pro", "12–14 ani"),
    "databases": ("Databases", "SQL & Data"),
    "robot-factory-creation": ("Robot Factory Creation", "Robotics"),
    "robot-factory-evolution": ("Robot Factory Evolution", "11–15 ani"),
}

ACCENT_TOKENS = [
    ("#D3E3FD", "#041E49"),
    ("#C4EED0", "#072711"),
    ("#FEEFC3", "#2C1600"),
    ("#FAD2CF", "#410E0B"),
]


def extract_title(html_path: Path, fallback: str) -> str:
    try:
        head = html_path.read_text(encoding="utf-8", errors="ignore")[:8192]
        m = TITLE_RE.search(head)
        if m:
            return html.unescape(re.sub(r"\s+", " ", m.group(1)).strip())
    except OSError:
        pass
    return fallback


def render_hub_html(courses_map: dict[str, list[dict]]) -> str:
    sections_html = []
    for c_idx, course_slug in enumerate(sorted(courses_map.keys())):
        lessons = sorted(courses_map[course_slug], key=lambda item: item["num"])
        course_name, course_tag = COURSE_LABELS.get(
            course_slug, (course_slug.replace("-", " ").title(), "Course")
        )
        chip_bg, chip_fg = ACCENT_TOKENS[c_idx % len(ACCENT_TOKENS)]

        cards = []
        for item in lessons:
            n = item["num"]
            href = f"{course_slug}/{n}/"
            title = html.escape(item["title"])
            cards.append(
                f"""
          <a class="lesson-card" href="{href}">
            <div class="lesson-num" style="background:{chip_bg}; color:{chip_fg};">{n}</div>
            <div class="lesson-meta">
              <div class="lesson-kicker">Lecția {n}</div>
              <div class="lesson-title">{title}</div>
            </div>
            <div class="lesson-arrow">→</div>
          </a>"""
            )

        sections_html.append(
            f"""
      <section class="course-section">
        <div class="course-head">
          <h2>{html.escape(course_name)}</h2>
          <span class="course-chip" style="background:{chip_bg}; color:{chip_fg};">{html.escape(course_tag)} • {len(lessons)} {'prezentare' if len(lessons) == 1 else 'prezentări'}</span>
        </div>
        <div class="cards-grid">
          {''.join(cards)}
        </div>
      </section>"""
        )

    if not sections_html:
        sections_html.append(
            '<div class="empty-state">Nu există încă prezentări HTML publicate.</div>'
        )

    return f"""<!DOCTYPE html>
<html lang="ro">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Prezentări Interactive • Courses Hub</title>
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;600;700;800&family=Roboto:wght@400;500&display=swap');
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{
  font-family: 'Roboto', 'Segoe UI', system-ui, sans-serif;
  background: #F7F9FC;
  color: #1A1C1E;
  min-height: 100vh;
  padding: 48px 24px 64px;
}}
.container {{
  max-width: 1040px;
  margin: 0 auto;
  display: flex;
  flex-direction: column;
  gap: 40px;
}}
.hero {{
  display: flex;
  flex-direction: column;
  gap: 12px;
}}
.hero-badge {{
  display: inline-flex;
  width: fit-content;
  background: #D3E3FD;
  color: #041E49;
  font-family: 'Plus Jakarta Sans', sans-serif;
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 0.05em;
  text-transform: uppercase;
  padding: 7px 16px;
  border-radius: 999px;
}}
.hero h1 {{
  font-family: 'Plus Jakarta Sans', sans-serif;
  font-size: 40px;
  font-weight: 800;
  letter-spacing: -0.025em;
}}
.hero p {{
  font-size: 17px;
  color: #44474E;
}}
.course-section {{
  display: flex;
  flex-direction: column;
  gap: 18px;
}}
.course-head {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 12px;
}}
.course-head h2 {{
  font-family: 'Plus Jakarta Sans', sans-serif;
  font-size: 24px;
  font-weight: 800;
}}
.course-chip {{
  font-family: 'Plus Jakarta Sans', sans-serif;
  font-size: 13px;
  font-weight: 700;
  padding: 6px 14px;
  border-radius: 999px;
}}
.cards-grid {{
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(310px, 1fr));
  gap: 16px;
}}
.lesson-card {{
  text-decoration: none;
  color: inherit;
  background: #FFFFFF;
  border-radius: 24px;
  padding: 20px 22px;
  display: flex;
  align-items: center;
  gap: 18px;
  box-shadow: 0 1px 3px rgba(0,0,0,0.07), 0 6px 18px rgba(15,23,42,0.05);
  transition: transform 0.16s ease, box-shadow 0.16s ease;
}}
.lesson-card:hover {{
  transform: translateY(-2px);
  box-shadow: 0 4px 10px rgba(0,0,0,0.09), 0 14px 28px rgba(15,23,42,0.09);
}}
.lesson-num {{
  width: 50px;
  height: 50px;
  min-width: 50px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-family: 'Plus Jakarta Sans', sans-serif;
  font-size: 20px;
  font-weight: 800;
}}
.lesson-meta {{
  flex: 1;
  min-width: 0;
  display: flex;
  flex-direction: column;
  gap: 4px;
}}
.lesson-kicker {{
  font-family: 'Plus Jakarta Sans', sans-serif;
  font-size: 12px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: #5F6368;
}}
.lesson-title {{
  font-family: 'Plus Jakarta Sans', sans-serif;
  font-size: 16px;
  font-weight: 700;
  line-height: 1.3;
  color: #1A1C1E;
}}
.lesson-arrow {{
  font-size: 20px;
  font-weight: 700;
  color: #1A73E8;
}}
.empty-state {{
  background: #FFFFFF;
  border-radius: 24px;
  padding: 36px;
  text-align: center;
  color: #44474E;
  box-shadow: 0 1px 3px rgba(0,0,0,0.07);
}}
</style>
</head>
<body>
  <main class="container">
    <header class="hero">
      <div class="hero-badge">Prezentări Interactive • Classroom Hub</div>
      <h1>Prezentări de Curs</h1>
      <p>Selectează lecția dorită pentru a deschide prezentarea în browser (← / → navigare, F pentru fullscreen).</p>
    </header>
    {''.join(sections_html)}
  </main>
</body>
</html>
"""


def build_site(repo_root: Path, out_dir: Path) -> int:
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    courses_map: dict[str, list[dict]] = defaultdict(list)
    count = 0

    for html_path in sorted(repo_root.glob("*/lesson-*/index.html")):
        course_slug = html_path.parent.parent.name
        m = LESSON_DIR_RE.match(html_path.parent.name)
        if not m or course_slug.startswith("."):
            continue

        lesson_num = int(m.group(1))
        dest_dir = out_dir / course_slug / str(lesson_num)
        dest_dir.mkdir(parents=True, exist_ok=True)
        shutil.copy2(html_path, dest_dir / "index.html")

        title = extract_title(html_path, fallback=f"Lecția {lesson_num}")
        courses_map[course_slug].append({"num": lesson_num, "title": title})
        count += 1
        print(f"Published: {html_path.relative_to(repo_root)} -> {course_slug}/{lesson_num}/index.html")

    (out_dir / "index.html").write_text(render_hub_html(courses_map), encoding="utf-8")
    (out_dir / ".nojekyll").write_text("", encoding="utf-8")
    print(f"Built presentations site at {out_dir} ({count} presentation(s)).")
    return count


def main() -> None:
    parser = argparse.ArgumentParser(description="Build static presentations directory.")
    parser.add_argument(
        "--repo-root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Path to the root of the Courses repository.",
    )
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=Path(__file__).resolve().parent.parent / "dist_presentations",
        help="Output directory for the built presentations site.",
    )
    args = parser.parse_args()
    build_site(args.repo_root, args.out_dir)


if __name__ == "__main__":
    main()
