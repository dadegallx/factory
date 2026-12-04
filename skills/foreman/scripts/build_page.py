#!/usr/bin/env python3
"""Stitch a job folder into one page.

    build_page.py <job-folder>

Reads <job-folder>/cover.md, every <job-folder>/specs/*.md (in name order) and
<job-folder>/plan.md when there is one,
and writes <job-folder>/page.html. No file is rewritten by an agent: each
writer owns its own .md file and this script only puts them side by side.
"""
import json
import sys
from datetime import datetime
from pathlib import Path

TEMPLATE = Path(__file__).parent.parent / "assets" / "page-template.html"


def main() -> None:
    job = Path(sys.argv[1])
    parts = [{"kind": "cover", "name": "cover", "text": (job / "cover.md").read_text()}]
    for spec in sorted((job / "specs").glob("*.md")):
        parts.append({"kind": "spec", "name": spec.stem, "text": spec.read_text()})
    plan = job / "plan.md"
    if plan.exists():
        parts.append({"kind": "plan", "name": "plan", "text": plan.read_text()})
    data = json.dumps(parts).replace("</", "<\\/")
    out = job / "page.html"
    built = datetime.now().astimezone().strftime("%-d %b %Y, %H:%M")
    out.write_text(TEMPLATE.read_text().replace("__PARTS__", data).replace("__BUILT__", built))
    print(out)


if __name__ == "__main__":
    main()
