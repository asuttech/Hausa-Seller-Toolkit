#!/usr/bin/env bash
# Build uploadable .skill packages (zip files) for claude.ai: Customize > Skills > Upload.
# Each zip contains the skill folder at the top level, as required.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p dist
for skill in skills/*/; do
  name=$(basename "$skill")
  rm -f "dist/$name.skill"
  (cd skills && zip -qr "../dist/$name.skill" "$name" -x "*/__pycache__/*" -x "*.DS_Store")
  echo "built dist/$name.skill"
done
