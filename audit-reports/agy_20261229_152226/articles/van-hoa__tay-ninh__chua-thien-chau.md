# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/tay-ninh/chua-thien-chau`

- **Route:** `/van-hoa/tay-ninh/chua-thien-chau`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/tay-ninh/chua-thien-chau
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__tay-ninh__chua-thien-chau.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/tay-ninh/chua-thien-chau | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/tay-ninh/chua-thien-chau | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/tay-ninh/chua-thien-chau | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/tay-ninh/chua-thien-chau | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/tay-ninh/chua-thien-chau | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/tay-ninh/chua-thien-chau | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/tay-ninh/chua-thien-chau | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks[12]` | Ngày nay, Chùa Thiên Châu vẫn là một địa chỉ sinh hoạt Phật giáo quan trọng tại phường Long An. Giá trị của ngôi chùa đư | Heute ist die Pagode Thiên Châu noch eine wichtige Adresse des buddhistischen Lebens in der Long-An-Ward. Der Wert der P | `en_admin_in_eu` | Lẫn từ hành chính tiếng Anh trong thân bài DE: Ward | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `de` | 🟠 HIGH | `blocks[5]` | Chùa Thiên Châu tọa lạc tại số 101 đường Huỳnh Văn Nhứt, phường Long An, tỉnh Tây Ninh, thuộc khu vực thành phố Tân An t | Die Pagode Thiên Châu befindet sich an der 101 Huỳnh-Văn-Nhứt-Straße, Long-An-Ward, Provinz Tây Ninh, im Gebiet der früh | `en_admin_in_eu` | Lẫn từ hành chính tiếng Anh trong thân bài DE: Ward | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `ko` | 🟡 MEDIUM | `blocks[5], blocks[12]` | phường Long An | 롱안坊 | `mixed_script` | Trộn chữ Hán '坊' vào giữa câu tiếng Hàn. | 롱안동 (hoặc 롱안구) |
