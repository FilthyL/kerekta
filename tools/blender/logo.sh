#!/usr/bin/env bash
# Renders the logo and cuts every icon from it. Needs Python 3.13 with: pip install bpy numpy scikit-image pillow
set -euo pipefail
cd "$(dirname "$0")"; PY=${PYTHON:-python3}; R=$(mktemp -d); trap 'rm -rf "$R"' EXIT
"$PY" head.py out="$R/head.png" res=1100 spp=72 step=.0125
while read -r name size pad; do "$PY" comp.py "$R/head.png" "../../icons/$name.png" "$size" 1.5 "$pad"; done <<'SIZES'
icon-1024 1024 0
icon-512 512 0
icon-192 192 0
apple-touch-icon 180 0
maskable-512 512 .09
android-foreground 648 .15
SIZES
