#!/bin/bash
# Mở app, vào cửa hàng, bấm xem quảng cáo THỬ của Google, chụp từng bước.
K="$GITHUB_WORKSPACE/kq"; P=vn.metiengtrung.gautruchauan
c(){ adb exec-out screencap -p > "$K/$1.png"; }
adb install -r "$K/GauTruc-thu.apk"; adb logcat -c
adb shell am start -W -n $P/.MainActivity; sleep 25; c 1
S=$(adb shell wm size | grep -oE '[0-9]+x[0-9]+' | tail -1); W=${S%x*}; H=${S#*x}
adb shell input tap $((W*88/100)) $((H*6/100)); sleep 4; c 2
adb shell uiautomator dump /sdcard/u.xml; adb pull /sdcard/u.xml "$K/u.xml"
XY=$(python3 - "$K/u.xml" <<'P'
import re,sys
s=open(sys.argv[1],encoding='utf8').read()
b=[(m.group(1),list(map(int,m.group(2,3,4,5)))) for m in re.finditer(r'text="([^"]*)"[^>]*?bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"',s)]
c=[r for t,r in b if t.strip().startswith('+15')] or [r for t,r in b if '+15' in t]
if c: r=c[0];print((r[0]+r[2])//2,(r[1]+r[3])//2)
P
)
echo "nut xem: $XY $W $H" > "$K/con-chay.txt"
adb shell input tap ${XY:-$((W*85/100)) $((H*32/100))}; sleep 4; c 3; sleep 14; c 4; sleep 25; c 5
adb shell input keyevent 4; sleep 4; c 6
adb shell input keyevent 4; sleep 3; c 7
adb shell pidof $P >> "$K/con-chay.txt" || echo "APP DA TAT" >> "$K/con-chay.txt"
adb logcat -d | grep -iE "AndroidRuntime|FATAL|Capacitor/|Ads  *:|AdMob|chromium.*(error|Uncaught)" | tail -150 > "$K/nhat-ky.txt"
exit 0
