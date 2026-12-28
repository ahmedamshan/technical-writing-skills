#!/usr/bin/env bash
# Builds the golden example's DITA topics as a website and a PDF.
#
# Usage: site/build.sh [output folder]
# Needs: Java 17 or later, and DITA-OT. Set DITA to the path of the "dita"
# command if it isn't on your path.

set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OUT="${1:-$ROOT/_site}"
DITA="${DITA:-dita}"
MAP="$ROOT/skills/verified-feature-docs/examples/golden/output/hold-reasons.ditamap"

# args.draft=yes shows the open questions, because this is a review copy.
"$DITA" --input="$MAP" --format=html5 --output="$OUT" \
  --args.draft=yes --nav-toc=full \
  --args.css=dita.css --args.cssroot="$ROOT/site" --args.copycss=yes --args.csspath=css \
  --args.hdr="$ROOT/site/header.html" --args.hdf="$ROOT/site/head.html"

# Open the first topic instead of the bare table of contents that DITA-OT creates.
cp "$ROOT/site/index.html" "$OUT/index.html"

"$DITA" --input="$MAP" --format=pdf --output="$OUT" --args.draft=yes \
  --customization.dir="$ROOT/site/pdf"

test -s "$OUT/index.html"
test -s "$OUT/hold-reasons.pdf"
echo "Built the website and PDF in $OUT"
