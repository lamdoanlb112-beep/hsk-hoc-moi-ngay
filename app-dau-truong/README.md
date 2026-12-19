# App iOS – Đấu Trường Hán Tự

Thư mục này chứa bản app iPhone/iPad của game (Capacitor). Không cần máy Mac: GitHub Actions dựng app trên máy Mac của GitHub.

- `www/` – game (chạy không cần mạng, phông chữ nhúng sẵn)
- `assets/` – biểu tượng app và màn hình chờ
- `store/` – mô tả App Store và ảnh chụp màn hình 6.9"
- Quy trình: `.github/workflows/ios.yml` ("Dung app iOS va tai len App Store Connect")

## Secrets cần có (Settings → Secrets and variables → Actions)
| Tên | Lấy ở đâu |
|---|---|
| `APPLE_TEAM_ID` | developer.apple.com → Account → Membership details → Team ID |
| `ASC_KEY_ID` | App Store Connect → Users and Access → Integrations → App Store Connect API → Key ID |
| `ASC_ISSUER_ID` | cùng trang, dòng Issuer ID |
| `ASC_KEY_P8` | mở file AuthKey_XXXX.p8 tải về, dán toàn bộ nội dung |

Khoá API cần quyền **Admin** để Xcode tự tạo chứng chỉ ký app.

## Cách chạy
- Mỗi lần đẩy code vào `app-dau-truong/` → tự kiểm tra biên dịch (không ký, không tải lên).
- Actions → "Dung app iOS va tai len App Store Connect" → Run workflow → nhập phiên bản → bật "Tải lên" → app lên TestFlight sau ~15–30 phút.
