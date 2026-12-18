# Video học tiếng Trung HSK 1 → 9 (tự động)

Mỗi sáng Claude viết 3 bài học mới (5 từ/bài, theo chương trình HSK 3.0) vào `lessons/<ngày>/`.
Khi đẩy lên GitHub, **GitHub Actions** tự dựng video dọc 1080×1920 có giọng đọc tiếng Trung + tiếng Việt
và lưu vào nhánh **`videos`** (thư mục `video/<ngày>/`, kèm caption để đăng TikTok).

- `build_hsk.py`: dựng video từ file bài học `.json`
- `curriculum/tien_do.json`: tiến độ (cấp hiện tại, bài tiếp theo, các từ đã dạy)
- Giọng đọc: edge-tts (zh-CN-XiaoxiaoNeural, vi-VN-HoaiMyNeural); dự phòng Google TTS.
- Font Montserrat (OFL) trong `fonts/`.
- **Bắt buộc dùng nhân vật hoạt hình động vật (yêu cầu 17/12/2026):** mọi video dạy tiếng Trung và tiếng Anh phải có hình động vật hoạt hình (chó – mèo hoặc mèo – chuột), có chuyển cảnh, để thu hút người xem. Bài ngắn (hsk1-*, en-*) dựng bằng `build_anim.py` + `dongvat.py`: Mèo Mướp (mèo cam, nói tiếng Việt) và Chuột Tí (chuột xám, đọc tiếng Trung/Anh) đứng trên sân cỏ dưới bảng bài học, nhép miệng theo giọng đọc, cảnh mới trượt vào. Bài dài (hsklong) và podcast cần làm tiếp bản có nhân vật.

## Quy tắc podcast (từ 18/12/2026)
- Podcast của cả hai kênh (Mê Tiếng Trung và tiếng Anh) **chỉ dùng giọng đọc tiếng Trung / tiếng Anh**. **Không** đọc lời dịch tiếng Việt nữa.
- Lời dịch tiếng Việt vẫn hiện chữ trên màn hình; mỗi câu được để đủ thời gian cho người xem đọc.

## Kênh Thỏ Bông Tinh Nghịch
- Phim hoạt hình thiếu nhi, nội dung thay đổi linh hoạt (không cố định một dạng).
- Luôn đặt **"Nội dung dành cho trẻ em"** khi đăng.
- Đăng **3 video mỗi ngày** (khung giờ VN: khoảng 8:00, 12:00, 18:00).
- Lời thoại cách nhau đủ rộng để giọng đọc không chồng lên nhau (ước lượng ~0,28 giây/âm tiết).
