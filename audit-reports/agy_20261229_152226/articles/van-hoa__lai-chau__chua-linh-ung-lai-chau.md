# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lai-chau/chua-linh-ung-lai-chau`

- **Route:** `/van-hoa/lai-chau/chua-linh-ung-lai-chau`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lai-chau/chua-linh-ung-lai-chau
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lai-chau__chua-linh-ung-lai-chau.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lai-chau/chua-linh-ung-lai-chau | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lai-chau/chua-linh-ung-lai-chau | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lai-chau/chua-linh-ung-lai-chau | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lai-chau/chua-linh-ung-lai-chau | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lai-chau/chua-linh-ung-lai-chau | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lai-chau/chua-linh-ung-lai-chau | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lai-chau/chua-linh-ung-lai-chau | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `headings[8], blocks[15]` | Bảo tàng tỉnh Lai Châu | tỉnh Lai Châu Museum | `leftover_vietnamese` | Từ 'tỉnh' bị sót lại bằng tiếng Việt trong tên tiếng Anh. | Lai Chau Provincial Museum |
| `ja` | 🟡 MEDIUM | `headings[8], blocks[15]` | Bảo tàng tỉnh Lai Châu | tỉnh Lai Châu博物館 | `leftover_vietnamese` | Cụm 'tỉnh Lai Châu' bị sót lại bằng tiếng Việt trong tên tiếng Nhật. | ライチャウ省博物館 |
| `ko` | 🟡 MEDIUM | `headings[8], blocks[15]` | Bảo tàng tỉnh Lai Châu | tỉnh Lai Châu 박물관 | `leftover_vietnamese` | Cụm 'tỉnh Lai Châu' bị sót lại bằng tiếng Việt trong tên tiếng Hàn. | 라이쩌우성 박물관 |
| `zh` | 🟡 MEDIUM | `headings[8], blocks[15]` | Bảo tàng tỉnh Lai Châu | tỉnh Lai Châu博物馆 | `leftover_vietnamese` | Cụm 'tỉnh Lai Châu' bị sót lại bằng tiếng Việt trong tên tiếng Trung. | 莱州省博物馆 |
| `de` | 🔵 LOW | `blocks[7]` | từ cổng tam quan đến Tam bảo, Nhà Tổ | vom dreitorigen Eingangsportal über Tam bảo, das Haus der Patriarchen | `leftover_vietnamese` | Thuật ngữ 'Tam bảo' để nguyên tiếng Việt không giải thích trong câu tiếng Đức. | über das Hauptheiligtum (Tam bảo) |
| `fr` | 🔵 LOW | `blocks[7]` | từ cổng tam quan đến Tam bảo, Nhà Tổ | du portique à trois entrées au Tam bảo, en passant par la Maison des Patriarches | `leftover_vietnamese` | Thuật ngữ 'Tam bảo' để nguyên tiếng Việt không giải thích trong câu tiếng Pháp. | au Sanctuaire principal (Tam bảo) |
| `ko` | 🔵 LOW | `blocks[5]` | thuộc phường Tân Phong, tỉnh Lai Châu | 라이쩌우성 떤퐁坊에 속한 | `mixed_script` | Trộn chữ Hán '坊' vào văn bản tiếng Hàn. | 라이쩌우성 떤퐁동에 속한 |
| `zh` | 🔵 LOW | `blocks[7]` | từ cổng tam quan đến Tam bảo | 从三观堂到三宝殿 | `mistranslation` | 'cổng tam quan' là cổng, dịch thành '三观堂' (điện/nhà) là sai loại công trình. | 从三观门到三宝殿 |
