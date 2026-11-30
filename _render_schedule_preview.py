import html
import pathlib

import yaml

root = pathlib.Path(__file__).resolve().parent
items = yaml.safe_load((root / "_data" / "schedule.yml").read_text(encoding="utf-8"))
rows = []
for item in items:
    papers = ""
    if item.get("papers"):
        lis = []
        for paper in item["papers"]:
            title = html.escape(paper["title"])
            authors = html.escape(paper.get("authors", ""))
            if paper.get("url"):
                title_html = (
                    f'<a class="schedule-paper-title" href="{html.escape(paper["url"])}" '
                    f'target="_blank" rel="noopener">{title}</a>'
                )
            else:
                title_html = f'<span class="schedule-paper-title">{title}</span>'
            author_html = (
                f'<span class="schedule-paper-authors">{authors}</span>' if authors else ""
            )
            lis.append(f"<li>{title_html}{author_html}</li>")
        papers = '<ul class="schedule-papers">' + "".join(lis) + "</ul>"
    css = item["type"] + (" has-papers" if item.get("papers") else "")
    rows.append(
        f'<tr class="{css}"><td class="col-time">{html.escape(item["time"])}</td>'
        f"<td>{html.escape(item['event'])}{papers}</td></tr>"
    )

page = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Schedule preview</title>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="/assets/css/style.css" />
</head>
<body>
  <header class="site-header"><nav class="nav"><span class="nav-brand-text"><span class="brand-accent">PTA</span> @ NeurIPS 2026</span></nav></header>
  <main>
    <div class="page-banner"><div class="container"><h1>Schedule</h1><p class="page-banner-sub">Draft schedule — subject to change.</p></div></div>
    <div class="container page-content">
      <div class="schedule-wrap">
        <table class="schedule-table">
          <thead><tr><th class="col-time">Time</th><th>Event</th></tr></thead>
          <tbody>
            {''.join(rows)}
          </tbody>
        </table>
      </div>
    </div>
  </main>
</body>
</html>
"""
(root / "_schedule-preview.html").write_text(page, encoding="utf-8")
print(f"wrote {len(rows)} rows")
