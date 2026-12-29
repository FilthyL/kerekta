#!/usr/bin/env bash
# Builds pocket-dragon.apk from the website's own files. Needs a JDK and the Android SDK.
# BUILD_NUMBER sets the version; phones only accept an update with a higher one.
set -euo pipefail
cd "$(dirname "$0")/.."
SDK=${ANDROID_HOME:?Set ANDROID_HOME to your Android SDK}
BT=$(ls -d "$SDK"/build-tools/*/ | sort -V | tail -1) JAR=$SDK/platforms/android-34/android.jar
N=${BUILD_NUMBER:-1} OUT=$PWD/pocket-dragon.apk
tools/site.sh
W=$(mktemp -d); trap 'rm -rf "$W"' EXIT
mkdir -p "$W/res" "$W/assets" "$W/classes"
cp -r android/res/. "$W/res/"; mkdir -p "$W/res/mipmap-nodpi"
cp icons/android-foreground.png "$W/res/mipmap-nodpi/foreground.png"
cp -r _site/. "$W/assets/"; rm "$W/assets/icons/social.png"
"$BT/aapt2" compile --dir "$W/res" -o "$W/res.zip"
"$BT/aapt2" link -I "$JAR" --version-code "$N" --version-name "1.0.$N" --replace-version --manifest android/AndroidManifest.xml -A "$W/assets" -o "$W/a.apk" "$W/res.zip"
javac --release 8 -cp "$JAR" -d "$W/classes" $(find android/java -name '*.java')
"$BT/d8" --release --min-api 26 --lib "$JAR" --output "$W" $(find "$W/classes" -name '*.class')
(cd "$W" && zip -qj a.apk classes.dex)
"$BT/zipalign" -f 4 "$W/a.apk" "$W/b.apk"
"$BT/apksigner" sign --ks tools/pocket-dragon.keystore --ks-pass pass:pocketdragon --out "$OUT" "$W/b.apk"
rm -f "$OUT.idsig"
