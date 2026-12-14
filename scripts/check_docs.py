#!/usr/bin/env python3
"""SANEA docs checks. Run locally or in CI.

  python scripts/check_docs.py                 # front matter on every doc
  python scripts/check_docs.py --base origin/main   # + revision rules on changed docs

Rules
  1. Every .md under docs/ and content/ (except README/templates) has front matter:
     id, title, version (x.y.z), status, owner, updated (YYYY-MM-DD).
  2. A doc changed in this revision has a higher version and a newer-or-equal
     'updated' date than on the base branch.
  3. If any doc changed, CHANGELOG.md changed too.
  4. Added lines in changed docs do not use retired names (see RETIRED),
     unless the line also says one of ALLOW_WORDS.
"""
import argparse, datetime, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCOPE = ("docs/", "content/")
REQUIRED = ["id", "title", "version", "status", "owner", "updated"]
STATUSES = {"draft", "review", "approved", "needs-update", "archived"}
SEMVER = re.compile(r"^\d+\.\d+\.\d+$")
RETIRED = {
    r"\bSANA3\b": "SANEA",
    r"\bSANE3\b": "SANEA",
    r"Gen Z Coders": "SANEA",
    r"Student Passport": "Maker Record",
    r"\bPassport\b": "Maker Record",
    r"Baccalaureate": "(program retired)",
    r"\bWebCraft\b": "SANEA Web",
}
ALLOW_WORDS = ("retired", "old page", "replaces", "renamed", "formerly", "v0.1", "previously")


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True).stdout


def in_scope(path):
    p = str(path)
    return p.endswith(".md") and p.startswith(SCOPE) and "/templates/" not in p and not p.endswith("README.md")


def front_matter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    data = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            data[k.strip()] = v.strip().strip('"')
    return data


def vtuple(v):
    return tuple(int(x) for x in v.split("."))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", help="git ref to compare with, e.g. origin/main")
    args = ap.parse_args()
    errors = []

    files = [p.relative_to(ROOT) for p in ROOT.rglob("*.md")]
    files = [p for p in files if in_scope(p.as_posix())]
    for f in files:
        fm = front_matter((ROOT / f).read_text(encoding="utf-8"))
        if fm is None:
            errors.append(f"{f}: missing front matter")
            continue
        for k in REQUIRED:
            if not fm.get(k):
                errors.append(f"{f}: front matter '{k}' missing")
        if fm.get("version") and not SEMVER.match(fm["version"]):
            errors.append(f"{f}: version '{fm['version']}' is not x.y.z")
        if fm.get("status") and fm["status"] not in STATUSES:
            errors.append(f"{f}: status '{fm['status']}' not in {sorted(STATUSES)}")
        try:
            datetime.date.fromisoformat(fm.get("updated", ""))
        except ValueError:
            errors.append(f"{f}: updated '{fm.get('updated')}' is not YYYY-MM-DD")

    if args.base:
        merge_base = git("merge-base", args.base, "HEAD").strip() or args.base
        changed = [l for l in git("diff", "--name-only", "--diff-filter=AM", merge_base, "HEAD").splitlines()]
        changed_docs = [c for c in changed if in_scope(c)]
        if changed_docs and "CHANGELOG.md" not in changed:
            errors.append("CHANGELOG.md: add a line under '## [Unreleased]' for this revision")
        for c in changed_docs:
            new = front_matter((ROOT / c).read_text(encoding="utf-8")) or {}
            old_text = git("show", f"{merge_base}:{c}")
            old = front_matter(old_text) if old_text else None
            if old and new.get("version") and old.get("version"):
                try:
                    if vtuple(new["version"]) <= vtuple(old["version"]):
                        errors.append(f"{c}: bump version (base {old['version']}, now {new['version']})")
                except ValueError:
                    pass
                if new.get("updated", "") < old.get("updated", ""):
                    errors.append(f"{c}: 'updated' is older than on base")
            added = [l[1:] for l in git("diff", "-U0", merge_base, "HEAD", "--", c).splitlines()
                     if l.startswith("+") and not l.startswith("+++")]
            for line in added:
                low = line.lower()
                if any(w in low for w in ALLOW_WORDS):
                    continue
                for pat, use in RETIRED.items():
                    if re.search(pat, line):
                        errors.append(f"{c}: retired name /{pat}/ -> use {use}: {line.strip()[:90]}")

    if errors:
        print("Docs check failed:\n- " + "\n- ".join(errors))
        sys.exit(1)
    print(f"Docs check passed ({len(files)} docs).")


if __name__ == "__main__":
    main()
