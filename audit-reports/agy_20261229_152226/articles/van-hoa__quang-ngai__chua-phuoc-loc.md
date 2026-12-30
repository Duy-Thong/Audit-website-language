# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/quang-ngai/chua-phuoc-loc`

- **Route:** `/van-hoa/quang-ngai/chua-phuoc-loc`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/quang-ngai/chua-phuoc-loc
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__quang-ngai__chua-phuoc-loc.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/quang-ngai/chua-phuoc-loc | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/quang-ngai/chua-phuoc-loc | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/quang-ngai/chua-phuoc-loc | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/quang-ngai/chua-phuoc-loc | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/quang-ngai/chua-phuoc-loc | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/quang-ngai/chua-phuoc-loc | 🔵 LOW | 2 | 0 | 0 | 2 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/quang-ngai/chua-phuoc-loc | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟡 MEDIUM | `headings[7], blocks[15]` | Chùa Long An | Long An寺 | `mixed_script` | Trộn ký tự Latin với chữ Hán (寺) trong phần Địa điểm gần đây. | ロンアン寺 |
| `ja` | 🟡 MEDIUM | `headings[8], blocks[16]` | Chùa Bảo Linh | Bảo Linh寺 | `mixed_script` | Trộn ký tự tiếng Việt có dấu với chữ Hán (寺) trong phần Địa điểm gần đây. | バオリン寺 |
| `ko` | 🟡 MEDIUM | `headings[7], blocks[15]` | Chùa Long An | Long An 사찰 | `mixed_script` | Trộn ký tự Latin với chữ Hangul (사찰) trong phần Địa điểm gần đây. | 롱안 사찰 |
| `ko` | 🟡 MEDIUM | `headings[8], blocks[16]` | Chùa Bảo Linh | Bảo Linh 사찰 | `mixed_script` | Trộn ký tự tiếng Việt có dấu với chữ Hangul (사찰) trong phần Địa điểm gần đây. | 바오린 사찰 |
| `zh` | 🟡 MEDIUM | `headings[7], blocks[15]` | Chùa Long An | Long An寺 | `mixed_script` | Trộn ký tự Latin với chữ Hán (寺) trong phần Địa điểm gần đây. | 隆安寺 |
| `zh` | 🟡 MEDIUM | `headings[8], blocks[16]` | Chùa Bảo Linh | Bảo Linh寺 | `mixed_script` | Trộn ký tự tiếng Việt có dấu với chữ Hán (寺) trong phần Địa điểm gần đây. | 宝灵寺 |
| `de` | 🔵 LOW | `blocks[7]` | ...có thời gian gắn bó với Tổ đình Thiên Ấn. | ...und war einige Zeit mit der Ahnentempel Thiên Ấn verbunden. | `grammar` | Sai giống danh từ tiếng Đức: 'Tempel' là giống đực (der Tempel), ở cách tặng (Dativ) sau 'mit' phải dùng 'dem', không phải 'der'. | ...und war einige Zeit mit dem Ahnentempel Thiên Ấn verbunden. |
| `de` | 🔵 LOW | `blocks[8]` | ...trùng hưng Tổ đình Thiên Ấn... và Tổ đình Quảng Ân... | ...die Ahnentempel Thiên Ấn wiederbelebte... sowie die Ahnentempel Quảng Ân... | `grammar` | Sai giống danh từ tiếng Đức: 'Ahnentempel' số ít giống đực ở đối cách (Akkusativ) phải là 'den Ahnentempel', không phải 'die'. | ...den Ahnentempel Thiên Ấn wiederbelebte... sowie den Ahnentempel Quảng Ân... |
