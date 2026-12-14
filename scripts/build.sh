#!/usr/bin/env bash
# Build every doc to DOCX and HTML in dist/, plus one zip. Needs pandoc.
set -euo pipefail
cd "$(dirname "$0")/.."
rm -rf dist && mkdir -p dist/docx dist/html
for f in $(find docs content -name '*.md' ! -name README.md ! -path '*/templates/*' | sort); do
  name=$(echo "${f%.md}" | sed 's#^docs/##; s#^content/#content-#; s#/#-#g')
  dir=$(dirname "$f")
  pandoc "$f" --resource-path="$dir:." -o "dist/docx/$name.docx"
  pandoc "$f" --standalone --resource-path="$dir:." --embed-resources --css=scripts/sanea.css \
         --metadata pagetitle="$name" -o "dist/html/$name.html" 2>/dev/null \
  || pandoc "$f" --standalone --self-contained --resource-path="$dir:." --css=scripts/sanea.css \
         --metadata pagetitle="$name" -o "dist/html/$name.html"
done
(cd dist && zip -qr sanea-docs.zip docx html)
echo "Built $(ls dist/docx | wc -l) docs into dist/"
