# Video học tiếng Trung HSK 1 → 9 (tự động)

Mỗi sáng Claude viết 3 bài học mới (5 từ/bài, theo chương trình HSK 3.0) vào `lessons/<ngày>/`.
Khi đẩy lên GitHub, **GitHub Actions** tự dựng video dọc 1080×1920 có giọng đọc tiếng Trung + tiếng Việt
và lưu vào nhánh **`videos`** (thư mục `video/<ngày>/`, kèm caption để đăng TikTok).

- `build_hsk.py`: dựng video từ file bài học `.json`
- `curriculum/tien_do.json`: tiến độ (cấp hiện tại, bài tiếp theo, các từ đã dạy)
- **Giọng đọc nhẹ nhàng (yêu cầu 23/12/2026, áp dụng cho mọi video tiếng Trung và tiếng Anh từ nay về sau):** giọng chậm, trầm, êm. Bảng giọng ở `giong.py` (Trung: Xiaoyi hạ tông, Anh: Ava, Việt: HoaiMy đọc chậm); nhạc nền là đệm êm và piano thưa.
- **Podcast kiểu "nghe để chữa lành":** hai giọng nhẹ, nghỉ lâu giữa các câu, nền piano chậm và mưa rất nhỏ, hình đêm sao màu dịu. Chọn chủ đề yên bình, lời thoại an ủi, không ồn ào.
- **Mỗi ngày đăng đủ cả YouTube và Facebook.** Đăng xong thì làm luôn video cho ngày hôm sau.
- Font Montserrat (OFL) trong `fonts/`.
- **Bắt buộc dùng nhân vật hoạt hình động vật (yêu cầu 17/12/2026):** mọi video dạy tiếng Trung và tiếng Anh phải có hình động vật hoạt hình (chó – mèo hoặc mèo – chuột), có chuyển cảnh, để thu hút người xem. Bài ngắn (hsk1-*, en-*) dựng bằng `build_anim.py` + `dongvat.py`: Mèo Mướp (mèo cam, nói tiếng Việt) và Chuột Tí (chuột xám, đọc tiếng Trung/Anh) đứng trên sân cỏ dưới bảng bài học, nhép miệng theo giọng đọc, cảnh mới trượt vào. Bài dài (hsklong) và podcast cần làm tiếp bản có nhân vật.

## Lịch làm video (từ 19/12/2026)
- **Đăng xong video của ngày nào thì làm luôn video cho ngày hôm sau** (cả 3 kênh: Mê Tiếng Trung, Học Tiếng Anh Mỗi Ngày, Thỏ Bông Tinh Nghịch), dựng xong thì tải lên và hẹn giờ.
- Sang ngày hôm sau chỉ cần đăng, không phải làm nữa. Đăng xong lại làm tiếp cho ngày kế tiếp.

## Quy tắc podcast (từ 18/12/2026)
- Podcast của cả hai kênh (Mê Tiếng Trung và tiếng Anh) **chỉ dùng giọng đọc tiếng Trung / tiếng Anh**. **Không** đọc lời dịch tiếng Việt nữa.
- Lời dịch tiếng Việt vẫn hiện chữ trên màn hình; mỗi câu được để đủ thời gian cho người xem đọc.

## Kênh Thỏ Bông Tinh Nghịch
- Phim hoạt hình thiếu nhi, nội dung thay đổi linh hoạt (không cố định một dạng).
- Luôn đặt **"Nội dung dành cho trẻ em"** khi đăng.
- Đăng **3 video mỗi ngày** (khung giờ VN: khoảng 8:00, 12:00, 18:00).
- Lời thoại cách nhau đủ rộng để giọng đọc không chồng lên nhau (ước lượng ~0,28 giây/âm tiết).

## Video bài học dạng phim hoạt hình (từ 19/12/2026)
- Bài ngắn tiếng Trung (hsk1-baiXX) và tiếng Anh (en-baiXX) dựng bằng `build_phim.py` + khuôn `phimhoc/template.html`.
- Lớp học hoạt hình: Mèo Mướp (cô giáo, nói tiếng Việt) và Chuột Tí (đọc tiếng Trung/Anh) nhép miệng, nhảy, chỉ bảng.
- Câu mở đầu gây chú ý hiện ngay giây đầu; chữ hiện như nét bút; pinyin tô màu theo thanh điệu; emoji minh hoạ mỗi từ
  (thêm trường `"emoji"` cho từng từ trong file bài để chọn hình đúng ý); câu ví dụ tô màu karaoke; đố vui đếm ngược 3-2-1 + pháo giấy; màn kết kêu gọi đăng ký.
- Video đã dựng theo kiểu cũ thì giữ nguyên, vẫn đăng bình thường.
