# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/khu-di-tich-quoc-gia-dac-biet-den-soc`

- **Route:** `/van-hoa/ha-noi/khu-di-tich-quoc-gia-dac-biet-den-soc`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/khu-di-tich-quoc-gia-dac-biet-den-soc
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__khu-di-tich-quoc-gia-dac-biet-den-soc.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/khu-di-tich-quoc-gia-dac-biet-den-soc | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/khu-di-tich-quoc-gia-dac-biet-den-soc | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/khu-di-tich-quoc-gia-dac-biet-den-soc | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/khu-di-tich-quoc-gia-dac-biet-den-soc | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/khu-di-tich-quoc-gia-dac-biet-den-soc | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-noi/khu-di-tich-quoc-gia-dac-biet-den-soc | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-noi/khu-di-tich-quoc-gia-dac-biet-den-soc | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `blocks[5]` | chủ yếu dưới các triều Lê và Nguyễn | 主要在李朝和阮朝时期 | `historical_error` | Sai triều đại lịch sử: dịch nhầm 'triều Lê' (黎朝) thành '李朝' (triều Lý). | 主要在黎朝和阮朝时期 |
| `ja` | 🟡 MEDIUM | `blocks[5]` | Đền Trình (Đền Hạ) | ディン寺（下寺） | `wrong_name` | Sai tên di tích: 'Đền Trình' bị phiên âm nhầm thành 'ディン' (Đình). | チン祠（下祠） |
| `ko` | 🟡 MEDIUM | `description, blocks[4]` | Thánh Gióng | 탄조인 성자 지옹 | `wrong_name` | Phiên âm sai và lặp tên 'Thánh Gióng' thành '탄조인' ngay trước '성자 지옹'. | 성자 지옹(Thánh Gióng) |
| `ko` | 🔵 LOW | `title` | Khu di tích quốc gia đặc biệt Đền Sóc - Hà Nội \| Deep Culture | 특별국가유적지 덴속 사원 - 하노이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
