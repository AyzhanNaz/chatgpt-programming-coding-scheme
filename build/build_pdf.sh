#!/usr/bin/env bash
# Build Behavioural_Coding_Manual.pdf from CODING_MANUAL.md.
#
# CODING_MANUAL.md is the single source. The PDF is a rendering of it, committed
# for readers who want one file to open. Never edit the PDF: edit the Markdown
# and re-run this script, or the two will drift apart -- which is the failure
# this repository is structured to avoid.
#
#   bash build/build_pdf.sh
#
# Requires pandoc and LibreOffice (soffice).

set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

pandoc CODING_MANUAL.md \
  --standalone \
  --css=build/manual.css \
  --embed-resources \
  --variable pagetitle="Behavioural Coding Manual" \
  --metadata lang=en \
  -o "$TMP/manual.html"

soffice --headless --convert-to pdf --outdir "$TMP" "$TMP/manual.html" >/dev/null 2>&1

mv "$TMP/manual.pdf" Behavioural_Coding_Manual.pdf
echo "wrote Behavioural_Coding_Manual.pdf"
