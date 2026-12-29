#!/usr/bin/env bash
# Plays pocket-dragon.apk on a running emulator: does an egg hatch, and does the
# dragon survive closing the app, having no internet, an update and a restart?
set -euo pipefail
APP=app.pocketdragon
say() { echo "::notice title=Emulator::$*"; }
# Saved as an artifact, and printed so the log alone is enough to see it.
shot() { adb exec-out screencap -p > "$1.png" || true; echo "PNG $1 $(base64 -w0 "$1.png")"; }
fail() { shot failed; adb logcat -d | grep -iE 'chromium|AndroidRuntime' | tail -40 || true; cat ui.xml 2>/dev/null || true; echo "::error title=Emulator::$*"; exit 1; }
look() { adb shell rm -f /sdcard/ui.xml; adb shell uiautomator dump /sdcard/ui.xml >/dev/null 2>&1 || true; adb exec-out cat /sdcard/ui.xml > ui.xml 2>/dev/null || true; }
sees() { look; [ "$(grep -c "$1" ui.xml)" -gt 0 ]; }
until_true() { for _ in $(seq "$1"); do "${@:2}" && return 0; sleep 2; done; return 1; }
boot() { adb wait-for-device; until_true 60 sh -c '[ "$(adb shell getprop sys.boot_completed | tr -d "\r")" = 1 ]'; }
start() { adb shell am start -W -n $APP/.MainActivity >/dev/null; }
# Taps the middle of the first thing on screen whose text or label matches.
# Waits for it first: a phone that has just restarted can be slow to answer.
tap() { until_true 20 sees "$1" || fail "could not find $1 to tap"; python3 - "$1" <<'PY' | xargs adb shell input tap
import re, sys
for n in re.findall(r'<node [^>]*>', open('ui.xml').read()):
    if re.search(r'(text|content-desc)="' + sys.argv[1], n) or sys.argv[1] in n:
        a, b, c, d = map(int, re.search(r'bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', n).groups()); print((a + c) // 2, (b + d) // 2); break
PY
}

boot
adb logcat -c
adb install -r pocket-dragon.apk
start
until_true 30 sees 'Choose an egg' || fail 'the game did not open'
sleep 1; shot 0-choose; tap 'Lung'; sleep 2
read -r W H < <(adb shell wm size | grep -oE '[0-9]+x[0-9]+' | tail -1 | tr x ' ')
shot 1-egg
for _ in $(seq 20); do adb shell input tap $((W / 2)) $((H * 60 / 100)); done
sleep 7; shot 2-hatched
until_true 10 sees 'Still forming' || fail 'the egg did not hatch'
tap 'class="android.widget.EditText"'; sleep 1; adb shell input text Vex; sleep 1; tap 'Save'
until_true 10 sees 'Baby lung, day 1' || fail 'it did not take its name'
say 'An egg hatched and took a name'

adb shell am force-stop $APP; start
until_true 20 sees 'Vex' || fail 'the dragon was lost when the app closed'
sleep 8; shot 3-back
say 'It was still there after closing the app'

adb shell cmd connectivity airplane-mode enable
adb shell am force-stop $APP; start
until_true 20 sees 'Vex' || fail 'the app does not open without internet'
say 'It opens without internet'

adb install -r pocket-dragon.apk; start
until_true 20 sees 'Vex' || fail 'the dragon was lost in an update'
say 'It survived an update'

adb reboot; sleep 10; boot; sleep 10; start
until_true 30 sees 'Vex' || fail 'the dragon was lost in a restart'
sleep 8; tap 'Feed'
until_true 10 sees 'River fish' || fail 'it could not be fed after a restart'
shot 4-after-restart
say 'It survived a restart'
[ "$(adb logcat -d | grep -cE 'FATAL EXCEPTION|Uncaught')" = 0 ] || fail 'something crashed along the way'
