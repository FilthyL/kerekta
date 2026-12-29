#!/usr/bin/env bash
# Builds pocket-dragon.apk. Usage: android/build.sh <build-tools dir> <android.jar> <keystore> <out.apk>
# The keystore password comes from KEY_PASS. Sign every version with the same keystore,
# or phones refuse the update.
set -euo pipefail
BT=$(realpath "$1") JAR=$(realpath "$2") KEY=$(realpath "$3") OUT=$(realpath -m "$4")
cd "$(dirname "$0")/.."
W=$(mktemp -d); trap 'rm -rf "$W"' EXIT
mkdir -p "$W/res/mipmap" "$W/assets" "$W/classes"
cp -r android/res/values "$W/res/"; cp icons/icon-512.png "$W/res/mipmap/icon.png"
cp -r index.html manifest.webmanifest fonts icons "$W/assets/"
"$BT/aapt2" compile --dir "$W/res" -o "$W/res.zip"
"$BT/aapt2" link -I "$JAR" --manifest android/AndroidManifest.xml -A "$W/assets" -o "$W/a.apk" "$W/res.zip"
javac --release 8 -cp "$JAR" -d "$W/classes" $(find android/java -name '*.java')
"$BT/d8" --release --min-api 26 --lib "$JAR" --output "$W" $(find "$W/classes" -name '*.class')
(cd "$W" && zip -qj a.apk classes.dex)
"$BT/zipalign" -f 4 "$W/a.apk" "$W/b.apk"
"$BT/apksigner" sign --ks "$KEY" --ks-pass env:KEY_PASS --out "$OUT" "$W/b.apk"
rm -f "$OUT.idsig"
