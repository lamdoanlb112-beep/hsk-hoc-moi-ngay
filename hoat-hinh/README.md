# Phim hoạt hình thiếu nhi (lồng tiếng Việt)

Mỗi tập trong `episodes/` gồm 3 file:
- `tapNN.html`: hoạt hình vẽ bằng canvas (hàm `draw(t)`, biến `TOTAL` = độ dài giây, mảng `LINES` = lời thoại để hiện phụ đề)
- `tapNN_audio.py`: nhạc nền + hiệu ứng (tự tạo bằng numpy)
- `tapNN.json`: tên video + lời thoại (`who`: narr / bear / bunny, `start`, `end`, `text`)

Đẩy lên nhánh main → GitHub Actions (`.github/workflows/hoat-hinh.yml`) dựng video có giọng đọc tiếng Việt (edge-tts: HoaiMy, NamMinh)
và lưu vào nhánh **`videos-hoat-hinh`** (thư mục `video/`).

Chạy thử trên máy không có mạng: `FAKE_TTS=1 python build.py episodes/tap01.json`.
