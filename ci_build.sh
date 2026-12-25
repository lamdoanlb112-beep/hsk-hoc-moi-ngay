#!/usr/bin/env bash
# Chạy trên GitHub Actions: dựng mọi bài trong lessons/<ngày>/ CHƯA có video trên nhánh "videos" (video/<ngày>/<file>.mp4).
# Mỗi lượt chỉ bắt đầu bài mới trong ~22 phút đầu (giới hạn 30 phút của workflow); bài còn lại để lượt sau
# (đẩy thêm 1 commit nhỏ, ví dụ sửa lessons/lan-chay.txt, để chạy tiếp).
set -euo pipefail
START=$(date +%s)
git config user.name "github-actions"
git config user.email "github-actions@users.noreply.github.com"
git fetch origin videos || true
HAVE=""
if git rev-parse --verify -q origin/videos >/dev/null; then
  HAVE=$(git ls-tree -r --name-only origin/videos -- video video-en | grep '\.mp4$' || true)
fi
TODO=""
# lessons/<ngày>/ -> video/<ngày>/ (kênh Mê Tiếng Trung); lessons-en/<ngày>/ -> video-en/<ngày>/ (kênh tiếng Anh)
vroot() { case "$1" in lessons-en/*) echo video-en ;; *) echo video ;; esac; }
for f in $(ls lessons/*/*.json lessons-en/*/*.json 2>/dev/null | sort); do
  d=$(basename "$(dirname "$f")"); [ "$d" = "0000-mau" ] && continue
  name=$(python -c "import json,sys;print(json.load(open(sys.argv[1],encoding='utf-8'))['file'])" "$f")
  if ! printf '%s\n' "$HAVE" | grep -qxF "$(vroot "$f")/$d/$name.mp4"; then TODO="$TODO $f"; fi
done
# Dựng lại bài đã có video: ghi đường dẫn bài vào lessons/lam-lai.txt rồi đẩy lên (chỉ có tác dụng ở lượt đẩy có sửa file này)
if git diff --name-only HEAD~1 HEAD 2>/dev/null | grep -qx 'lessons/lam-lai.txt'; then
  for f in $(grep -v '^#' lessons/lam-lai.txt); do [ -f "$f" ] && case " $TODO " in *" $f "*) ;; *) TODO="$TODO $f" ;; esac; done
fi
if [ -n "${INPUT_LESSONS:-}" ]; then TODO=$(ls $INPUT_LESSONS); fi
echo "Cần dựng:"; for f in $TODO; do echo "  $f"; done
[ -z "$TODO" ] && { echo "Không có bài mới."; exit 0; }
rm -rf out build; mkdir -p /tmp/pub/video /tmp/pub/video-en; : > out_log.txt
LEFT=""
for f in $TODO; do
  if [ $(( $(date +%s) - START )) -gt 5400 ]; then LEFT="$LEFT $f"; continue; fi
  case "$(basename "$f")" in
    en*) (python build_phim.py "$f" || python build_anim.py "$f") 2>&1 | tee -a out_log.txt ;;
    hsklong*) python build_hsk_long.py "$f" 2>&1 | tee -a out_log.txt ;;
    podcast*) python build_podcast.py "$f" 2>&1 | tee -a out_log.txt ;;
    *) (python build_phim.py "$f" || python build_anim.py "$f") 2>&1 | tee -a out_log.txt ;;
  esac
  d=$(basename "$(dirname "$f")"); R=$(vroot "$f"); mkdir -p "/tmp/pub/$R/$d"
  name=$(python -c "import json,sys;print(json.load(open(sys.argv[1],encoding='utf-8'))['file'])" "$f")
  cp "out/$name.mp4" "/tmp/pub/$R/$d/"
  python -c "import json,sys;L=json.load(open(sys.argv[1],encoding='utf-8'));print(L.get('caption',''))" "$f" > "/tmp/pub/$R/$d/$name - caption.txt"
done
echo "CÒN LẠI (lượt sau):$LEFT" | tee -a out_log.txt
cp out_log.txt "/tmp/pub/video/nhat-ky-$(date -u +%Y%m%d-%H%M).txt"
if git rev-parse --verify -q origin/videos >/dev/null; then
  git worktree add -B videos /tmp/vb origin/videos
else
  git worktree add --detach /tmp/vb && (cd /tmp/vb && git checkout --orphan videos && git rm -rf -q . || true)
fi
cp -r /tmp/pub/. /tmp/vb/
cd /tmp/vb && git add -A && git commit -m "Video $(date -u +%F)" && git push origin videos
