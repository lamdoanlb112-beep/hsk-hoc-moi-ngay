#!/usr/bin/env bash
# Chạy trên GitHub Actions: dựng các bài mới, lưu video vào nhánh "videos" (thư mục video/<ngày>/).
set -euo pipefail
CHANGED=$(git diff --name-only HEAD~1 HEAD -- 'lessons/*.json' 2>/dev/null | grep -E '^lessons/.+\.json$' || true)
if [ -n "${INPUT_LESSONS:-}" ]; then CHANGED=$(ls $INPUT_LESSONS); fi
if [ -z "$CHANGED" ]; then
  LATEST=$(ls -d lessons/*/ | sort | tail -1)
  CHANGED=$(ls ${LATEST}*.json)
fi
echo "Dựng các bài:"; echo "$CHANGED"
rm -rf out build
for f in $CHANGED; do
  [ -f "$f" ] || continue
  case "$(basename "$f")" in
    hsklong*) python build_hsk_long.py "$f" 2>&1 | tee -a out_log.txt ;;
    podcast*) python build_podcast.py "$f" 2>&1 | tee -a out_log.txt ;;
    *) python build_hsk.py "$f" 2>&1 | tee -a out_log.txt ;;
  esac
done
mkdir -p /tmp/vids && cp out/*.mp4 /tmp/vids/
# caption cho từng video
for f in $CHANGED; do
  [ -f "$f" ] || continue
  d=$(basename "$(dirname "$f")")
  mkdir -p "/tmp/pub/video/$d"
  name=$(python -c "import json,sys;print(json.load(open(sys.argv[1],encoding='utf-8'))['file'])" "$f")
  cp "out/$name.mp4" "/tmp/pub/video/$d/"
  python -c "import json,sys;L=json.load(open(sys.argv[1],encoding='utf-8'));print(L.get('caption',''))" "$f" > "/tmp/pub/video/$d/$name - caption.txt"
done
cp out_log.txt "/tmp/pub/video/nhat-ky-$(date -u +%Y%m%d-%H%M).txt"
git config user.name "github-actions"
git config user.email "github-actions@users.noreply.github.com"
git fetch origin videos || true
if git rev-parse --verify -q origin/videos >/dev/null; then
  git worktree add -B videos /tmp/vb origin/videos
else
  git worktree add --detach /tmp/vb && (cd /tmp/vb && git checkout --orphan videos && git rm -rf -q . || true)
fi
cp -r /tmp/pub/. /tmp/vb/
cd /tmp/vb && git add -A && git commit -m "Video $(date -u +%F)" && git push origin videos
