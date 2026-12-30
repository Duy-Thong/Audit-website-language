# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/quang-ngai/chua-minh-duc`

- **Route:** `/van-hoa/quang-ngai/chua-minh-duc`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/quang-ngai/chua-minh-duc
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__quang-ngai__chua-minh-duc.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/quang-ngai/chua-minh-duc | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/quang-ngai/chua-minh-duc | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/quang-ngai/chua-minh-duc | 🟡 MEDIUM | 4 | 0 | 4 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/quang-ngai/chua-minh-duc | 🟠 HIGH | 8 | 3 | 5 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/quang-ngai/chua-minh-duc | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/quang-ngai/chua-minh-duc | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/quang-ngai/chua-minh-duc | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `blocks[5]` | ...tỉnh Quảng Ngãi... cầu Cổ Lũy... cửa biển Cửa Đại... | ...广 Ngãi省... 古 Lũy 桥... 大 Cửa 海口... | `mixed_script` | Sót nhiều từ tiếng Việt có dấu (Ngãi, Lũy, Cửa) giữa đoạn văn tiếng Trung. | ...广义省... 古垒桥... 大岱海口... |
| `zh` | 🟠 HIGH | `blocks[8]` | ...gần cầu Cổ Lũy và cửa biển Cửa Đại... | ...靠近古 Lũy 桥和大 Cửa 海口... | `mixed_script` | Sót từ tiếng Việt có dấu 'Lũy' và 'Cửa' giữa câu tiếng Trung. | ...靠近古垒桥和大岱海口... |
| `zh` | 🟠 HIGH | `headings[3], blocks[6]` | Tượng Quán Thế Âm cao 125m nhìn ra cửa biển Cửa Đại | 高125米、面向大 Cửa 海口的观世音像 | `mixed_script` | Sót từ tiếng Việt có dấu 'Cửa' trong câu tiếng Trung và đảo ngược trật tự tên riêng 'Cửa Đại'. | 高125米、面向大岱海口的观世音像 |
| `ja` | 🟡 MEDIUM | `headings[7], blocks[15]` | Chùa Bửu Hoà | Bửu Hoà寺 | `mixed_script` | Trộn ký tự tiếng Việt có dấu với chữ Hán (寺) trong phần Địa điểm gần đây. | ブウホア寺 |
| `ja` | 🟡 MEDIUM | `headings[8], blocks[16]` | Chùa Bửu Châu | Bửu Châu寺 | `mixed_script` | Trộn ký tự tiếng Việt có dấu với chữ Hán (寺) trong phần Địa điểm gần đây. | ブウチャウ寺 |
| `ja` | 🟡 MEDIUM | `headings[9], blocks[17]` | Chùa Khánh Vân | Khánh Vân寺 | `mixed_script` | Trộn ký tự tiếng Việt có dấu với chữ Hán (寺) trong phần Địa điểm gần đây. | カインヴァン寺 |
| `ko` | 🟡 MEDIUM | `headings[3], blocks[5], blocks[6], blocks[8]` | cửa biển Cửa Đại | 쩌우다이 해구 | `wrong_name` | Phiên âm sai tên địa danh 'Cửa Đại' thành '쩌우다이' (nhầm với Châu Đại). | 끄어다이 해구 |
| `ko` | 🟡 MEDIUM | `headings[7], blocks[15]` | Chùa Bửu Hoà | Bửu Hoà 사찰 | `mixed_script` | Trộn ký tự tiếng Việt có dấu với chữ Hangul (사찰) trong phần Địa điểm gần đây. | 부우호아 사찰 |
| `ko` | 🟡 MEDIUM | `headings[8], blocks[16]` | Chùa Bửu Châu | Bửu Châu 사찰 | `mixed_script` | Trộn ký tự tiếng Việt có dấu với chữ Hangul (사찰) trong phần Địa điểm gần đây. | 부우쩌우 사찰 |
| `ko` | 🟡 MEDIUM | `headings[9], blocks[17]` | Chùa Khánh Vân | Khánh Vân 사찰 | `mixed_script` | Trộn ký tự tiếng Việt có dấu với chữ Hangul (사찰) trong phần Địa điểm gần đây. | 카인번 사찰 |
| `zh` | 🟡 MEDIUM | `blocks[10]` | Theo Báo Quảng Ngãi... | 据《广 Ngãi报》报道... | `mixed_script` | Sót từ tiếng Việt có dấu 'Ngãi' trong tên tờ báo tiếng Trung. | 据《广义报》报道... |
| `zh` | 🟡 MEDIUM | `blocks[12]` | ...thuộc xã Tịnh Khê, tỉnh Quảng Ngãi. | ...现属广 Ngãi省静溪社。 | `mixed_script` | Sót từ tiếng Việt có dấu 'Ngãi' trong tên tỉnh. | ...现属广义省静溪社。 |
| `zh` | 🟡 MEDIUM | `headings[7], blocks[15]` | Chùa Bửu Hoà | Bửu Hoà寺 | `mixed_script` | Trộn ký tự tiếng Việt có dấu với chữ Hán (寺) trong phần Địa điểm gần đây. | 宝和寺 |
| `zh` | 🟡 MEDIUM | `headings[8], blocks[16]` | Chùa Bửu Châu | Bửu Châu寺 | `mixed_script` | Trộn ký tự tiếng Việt có dấu với chữ Hán (寺) trong phần Địa điểm gần đây. | 宝珠寺 |
| `zh` | 🟡 MEDIUM | `headings[9], blocks[17]` | Chùa Khánh Vân | Khánh Vân寺 | `mixed_script` | Trộn ký tự tiếng Việt có dấu với chữ Hán (寺) trong phần Địa điểm gần đây. | 庆云寺 |
