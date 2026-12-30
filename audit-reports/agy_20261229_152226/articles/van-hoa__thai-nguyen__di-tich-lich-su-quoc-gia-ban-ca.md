# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thai-nguyen/di-tich-lich-su-quoc-gia-ban-ca`

- **Route:** `/van-hoa/thai-nguyen/di-tich-lich-su-quoc-gia-ban-ca`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thai-nguyen/di-tich-lich-su-quoc-gia-ban-ca
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thai-nguyen__di-tich-lich-su-quoc-gia-ban-ca.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thai-nguyen/di-tich-lich-su-quoc-gia-ban-ca | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thai-nguyen/di-tich-lich-su-quoc-gia-ban-ca | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thai-nguyen/di-tich-lich-su-quoc-gia-ban-ca | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thai-nguyen/di-tich-lich-su-quoc-gia-ban-ca | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thai-nguyen/di-tich-lich-su-quoc-gia-ban-ca | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thai-nguyen/di-tich-lich-su-quoc-gia-ban-ca | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thai-nguyen/di-tich-lich-su-quoc-gia-ban-ca | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `blocks[6]` | được sử dụng để đặt máy in chữ và làm nơi làm việc | used to house a typewriter and as a workplace | `mistranslation` | "máy in chữ" (máy in typô/chữ chì) bị dịch nhầm thành "typewriter" (máy đánh chữ). | Đổi "typewriter" thành "printing press". |
| `zh` | 🟠 HIGH | `blocks[6]` | được sử dụng để đặt máy in chữ và làm nơi làm việc | 用于放置打字机并作为服务干部的工作场所 | `mistranslation` | "máy in chữ" (máy in typô/chữ chì) bị dịch nhầm thành "打字机" (máy đánh chữ). | Đổi "打字机" thành "活字印刷机" hoặc "印刷机". |
| `en` | 🟡 MEDIUM | `blocks[4]` | vừa trải qua Chiến dịch Việt Bắc Thu – Đông 1947 | had just gone through the Việt Bắc Thu – Đông 1947 Campaign | `untranslated_term` | Cụm "Thu – Đông" trong tên chiến dịch không được dịch sang tiếng Anh. | Dịch thành "the 1947 Autumn–Winter Việt Bắc Campaign". |
| `zh` | 🟡 MEDIUM | `blocks[13]` | Quy hoạch năm 2023 xác định Bản Ca cùng Nà Pậu, Pù Cọ và Nà Quân là những khu vực cần được tổ chức thành các điểm nhấn v | 2023年规划确定班卡与 Nà Pậu、Pù Cọ 和 Nà Quân 是需组织为 Cho Don 安全区（ATK Chợ Đồn）建筑和景观亮点的区域。对于班卡，方向是修缮、恢复遗迹点，美化生态景观，并在必要时补充一些服务参观的工程。文件 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: Pậu、Pù, Cọ | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
