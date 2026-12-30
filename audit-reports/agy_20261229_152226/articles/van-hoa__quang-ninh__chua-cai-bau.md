# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/quang-ninh/chua-cai-bau`

- **Route:** `/van-hoa/quang-ninh/chua-cai-bau`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/quang-ninh/chua-cai-bau
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__quang-ninh__chua-cai-bau.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/quang-ninh/chua-cai-bau | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/quang-ninh/chua-cai-bau | 🟠 HIGH | 8 | 2 | 6 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/quang-ninh/chua-cai-bau | 🟡 MEDIUM | 9 | 0 | 9 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/quang-ninh/chua-cai-bau | 🟡 MEDIUM | 6 | 0 | 6 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/quang-ninh/chua-cai-bau | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/quang-ninh/chua-cai-bau | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/quang-ninh/chua-cai-bau | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[22]` | Chùa Bảo Hải Linh Thông | バオハイリンhton寺 | `garbled_text` | Tên chùa bị lỗi ký tự Latin 'hton' lẫn vào Katakana. | バオハイリントン寺 |
| `ja` | 🟠 HIGH | `headings[12]` | Chùa Bảo Hải Linh Thông | バオハイリンhton寺 | `garbled_text` | Tên chùa bị lỗi ký tự Latin 'hton' lẫn vào Katakana. | バオハイリントン寺 |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Đền Cặp Tiên | Cặp Tiên祠 | `mixed_script` | Sót tiếng Việt có dấu 'Cặp Tiên' ghép với chữ Hán '祠'. | カップティエン祠 |
| `ja` | 🟡 MEDIUM | `blocks[18]` | Đền Cửa Ông | Cửa Ông祠 | `mixed_script` | Sót tiếng Việt có dấu 'Cửa Ông' ghép với chữ Hán '祠'. | クアオン祠 |
| `ja` | 🟡 MEDIUM | `blocks[19]` | Chùa Phả Thiên | Phả Thiên寺 | `mixed_script` | Sót tiếng Việt có dấu 'Phả Thiên' ghép với chữ Hán '寺'. | パーティエン寺 |
| `ja` | 🟡 MEDIUM | `headings[7]` | Đền Cặp Tiên | Cặp Tiên祠 | `mixed_script` | Sót tiếng Việt có dấu 'Cặp Tiên' ghép với chữ Hán '祠'. | カップティエン祠 |
| `ja` | 🟡 MEDIUM | `headings[8]` | Đền Cửa Ông | Cửa Ông祠 | `mixed_script` | Sót tiếng Việt có dấu 'Cửa Ông' ghép với chữ Hán '祠'. | クアオン祠 |
| `ja` | 🟡 MEDIUM | `headings[9]` | Chùa Phả Thiên | Phả Thiên寺 | `mixed_script` | Sót tiếng Việt có dấu 'Phả Thiên' ghép với chữ Hán '寺'. | パーティエン寺 |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Đền Cặp Tiên | Cặp Tiên 사당 | `mixed_script` | Sót tiếng Việt có dấu 'Cặp Tiên' ghép với tiếng Hàn '사당'. | 깝띠엔 사당 |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Đền Cửa Ông | Cửa Ông 사당 | `mixed_script` | Sót tiếng Việt có dấu 'Cửa Ông' ghép với tiếng Hàn '사당'. | 끄어옹 사당 |
| `ko` | 🟡 MEDIUM | `blocks[19]` | Chùa Phả Thiên | Phả Thiên 사찰 | `mixed_script` | Sót tiếng Việt có dấu 'Phả Thiên' ghép với tiếng Hàn '사찰'. | 파티엔 사원 |
| `ko` | 🟡 MEDIUM | `blocks[7]` | Chùa Cái Bầu được xây dựng trên nền Phúc Linh Tự, một ngôi chùa cổ từng tồn tại tại khu vực này. | 까이바우 사원은 이 지역에 존재했던 고찰 푹린 사당 터 위에 세워졌다. | `cultural_term_mistranslation` | 'Phúc Linh Tự' là ngôi chùa cổ nhưng dịch thành '푹린 사당' (đền thờ). | 고찰 푹린사 터 위에 세워졌다. |
| `ko` | 🟡 MEDIUM | `blocks[9]` | Trải qua nhiều biến động, Phúc Linh Tự xuống cấp và hư hỏng. | 여러 변란을 겪으며 푹린 사당은 낡고 훼손되었다. | `cultural_term_mistranslation` | 'Phúc Linh Tự' là chùa nhưng dịch thành '푹린 사당' (đền thờ). | 푹린사는 낡고 훼손되었다. |
| `ko` | 🟡 MEDIUM | `headings[3]` | Phúc Linh Tự và dấu ấn lịch sử nhà Trần ở Vân Đồn | 푹린 사당과 번돈의 쩐 왕조 역사적 흔적 | `cultural_term_mistranslation` | 'Phúc Linh Tự' là ngôi chùa cổ (Tự) nhưng dịch thành '사당' (đền/miếu thờ). | 푹린사와 번돈의 쩐 왕조 역사적 흔적 |
| `ko` | 🟡 MEDIUM | `headings[7]` | Đền Cặp Tiên | Cặp Tiên 사당 | `mixed_script` | Sót tiếng Việt có dấu 'Cặp Tiên' ghép với tiếng Hàn '사당'. | 깝띠엔 사당 |
| `ko` | 🟡 MEDIUM | `headings[8]` | Đền Cửa Ông | Cửa Ông 사당 | `mixed_script` | Sót tiếng Việt có dấu 'Cửa Ông' ghép với tiếng Hàn '사당'. | 끄어옹 사당 |
| `ko` | 🟡 MEDIUM | `headings[9]` | Chùa Phả Thiên | Phả Thiên 사찰 | `mixed_script` | Sót tiếng Việt có dấu 'Phả Thiên' ghép với tiếng Hàn '사찰'. | 파티엔 사원 |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Đền Cặp Tiên | Cặp Tiên庙 | `mixed_script` | Sót tiếng Việt có dấu 'Cặp Tiên' ghép với chữ Hán '庙'. | 双仙庙 |
| `zh` | 🟡 MEDIUM | `blocks[18]` | Đền Cửa Ông | Cửa Ông庙 | `mixed_script` | Sót tiếng Việt có dấu 'Cửa Ông' ghép với chữ Hán '庙'. | 翁门庙 |
| `zh` | 🟡 MEDIUM | `blocks[19]` | Chùa Phả Thiên | Phả Thiên寺 | `mixed_script` | Sót tiếng Việt có dấu 'Phả Thiên' ghép với chữ Hán '寺'. | 普天寺 |
| `zh` | 🟡 MEDIUM | `headings[7]` | Đền Cặp Tiên | Cặp Tiên庙 | `mixed_script` | Sót tiếng Việt có dấu 'Cặp Tiên' ghép với chữ Hán '庙'. | 双仙庙 |
| `zh` | 🟡 MEDIUM | `headings[8]` | Đền Cửa Ông | Cửa Ông庙 | `mixed_script` | Sót tiếng Việt có dấu 'Cửa Ông' ghép với chữ Hán '庙'. | 翁门庙 |
| `zh` | 🟡 MEDIUM | `headings[9]` | Chùa Phả Thiên | Phả Thiên寺 | `mixed_script` | Sót tiếng Việt có dấu 'Phả Thiên' ghép với chữ Hán '寺'. | 普天寺 |
