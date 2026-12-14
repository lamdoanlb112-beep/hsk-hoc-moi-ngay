# Video học tiếng Trung HSK 1 → 9 (tự động)

Mỗi sáng Claude viết 3 bài học mới (5 từ/bài, theo chương trình HSK 3.0) vào `lessons/<ngày>/`.
Khi đẩy lên GitHub, **GitHub Actions** tự dựng video dọc 1080×1920 có giọng đọc tiếng Trung + tiếng Việt
và lưu vào nhánh **`videos`** (thư mục `video/<ngày>/`, kèm caption để đăng TikTok).

- `build_hsk.py`: dựng video từ file bài học `.json`
- `curriculum/tien_do.json`: tiến độ (cấp hiện tại, bài tiếp theo, các từ đã dạy)
- Giọng đọc: edge-tts (zh-CN-XiaoxiaoNeural, vi-VN-HoaiMyNeural); dự phòng Google TTS.
- Font Montserrat (OFL) trong `fonts/`.
