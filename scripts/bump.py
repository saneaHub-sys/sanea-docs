#!/usr/bin/env python3
"""Bump a doc's version and date.  python scripts/bump.py <file.md> [patch|minor|major] [--status review]

patch = wording, typos.  minor = new or changed requirement, section, price.  major = scope change.
"""
import datetime, pathlib, re, sys

path = pathlib.Path(sys.argv[1])
part = sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith("--") else "patch"
status = sys.argv[sys.argv.index("--status") + 1] if "--status" in sys.argv else None
text = path.read_text(encoding="utf-8")
m = re.search(r"^version: (\d+)\.(\d+)\.(\d+)$", text, re.M)
a, b, c = map(int, m.groups())
a, b, c = {"major": (a + 1, 0, 0), "minor": (a, b + 1, 0), "patch": (a, b, c + 1)}[part]
text = text.replace(m.group(0), f"version: {a}.{b}.{c}", 1)
text = re.sub(r"^updated: .*$", f"updated: {datetime.date.today().isoformat()}", text, count=1, flags=re.M)
if status:
    text = re.sub(r"^status: .*$", f"status: {status}", text, count=1, flags=re.M)
path.write_text(text, encoding="utf-8")
print(f"{path}: {a}.{b}.{c}")
