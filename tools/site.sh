#!/usr/bin/env bash
# Collects what the website serves into _site.
set -euo pipefail
cd "$(dirname "$0")/.."
rm -rf _site && mkdir _site
cp -r index.html art.js manifest.webmanifest sw.js fonts icons _site/
