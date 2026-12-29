#!/bin/bash
# Cài bản thử lên máy ảo, mở app, chụp vài màn hình và ghi lỗi nếu có.
K="$GITHUB_WORKSPACE/kq"; P=vn.metiengtrung.gautruchauan
adb install -r "$K/GauTruc-thu.apk"
adb logcat -c
adb shell am start -W -n $P/.MainActivity
sleep 25; adb exec-out screencap -p > "$K/1.png"
S=$(adb shell wm size | grep -oE '[0-9]+x[0-9]+' | tail -1); W=${S%x*}; H=${S#*x}
adb shell input tap $((W*88/100)) $((H*6/100)); sleep 4; adb exec-out screencap -p > "$K/2.png"
adb shell input keyevent 4; sleep 4; adb exec-out screencap -p > "$K/3.png"
adb shell pidof $P > "$K/con-chay.txt" || echo "APP DA TAT" > "$K/con-chay.txt"
adb shell dumpsys package com.google.android.webview | grep -m1 versionName >> "$K/con-chay.txt"
adb logcat -d | grep -iE "AndroidRuntime|FATAL|Capacitor/Console|chromium.*(error|Uncaught)" | tail -60 > "$K/nhat-ky.txt"
exit 0
