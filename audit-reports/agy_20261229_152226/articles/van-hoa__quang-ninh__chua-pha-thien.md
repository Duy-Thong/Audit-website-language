# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/quang-ninh/chua-pha-thien`

- **Route:** `/van-hoa/quang-ninh/chua-pha-thien`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/quang-ninh/chua-pha-thien
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__quang-ninh__chua-pha-thien.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/quang-ninh/chua-pha-thien | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/quang-ninh/chua-pha-thien | 🟠 HIGH | 3 | 2 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/quang-ninh/chua-pha-thien | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/quang-ninh/chua-pha-thien | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/quang-ninh/chua-pha-thien | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/quang-ninh/chua-pha-thien | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/quang-ninh/chua-pha-thien | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[5]` | phường Cửa Ông | クアオンチン街区 | `wrong_place_name` | Dịch sai tên địa danh "phường Cửa Ông" thành "クアオンチン街区" (thừa âm "チン"). | クアオン街区 |
| `ja` | 🟠 HIGH | `headings[12], blocks[23]` | Chùa Bảo Hải Linh Thông | バオハイリンhton寺 | `mixed_script` | Lỗi chính tả/trộn ký tự Latin "hton" vào giữa tên tiếng Nhật. | バオハイリントン寺 |
| `de` | 🟡 MEDIUM | `blocks[14]` | những ngày sóc, vọng | an sóc- und vọng-Tagen | `untranslated_term` | Để sót từ tiếng Việt có dấu "sóc" và "vọng" chưa dịch trong câu tiếng Đức. | an Neumond- und Vollmondtagen |
| `en` | 🟡 MEDIUM | `blocks[14]` | những ngày sóc, vọng | on the days of sóc and vọng | `untranslated_term` | Để sót từ tiếng Việt có dấu "sóc" và "vọng" chưa dịch trong câu tiếng Anh. | on the new moon and full moon days |
| `es` | 🟡 MEDIUM | `blocks[14]` | những ngày sóc, vọng | en los días de sóc y vọng | `untranslated_term` | Để sót từ tiếng Việt có dấu "sóc" và "vọng" chưa dịch trong câu tiếng Tây Ban Nha. | en los días de luna nueva y luna llena |
| `fr` | 🟡 MEDIUM | `blocks[14]` | những ngày sóc, vọng | lors des jours de sóc, de vọng | `untranslated_term` | Để sót từ tiếng Việt có dấu "sóc" và "vọng" chưa dịch trong câu tiếng Pháp. | lors des jours de nouvelle et de pleine lune |
| `ja` | 🟡 MEDIUM | `headings[7..9], blocks[18..20]` | Đền Cửa Ông / Đền Cặp Tiên / Bảo Tàng Quảng Ninh | Cửa Ông祠 / Cặp Tiên祠 / Quảng Ninh博物館 | `mixed_script` | Phần Địa điểm gần đây trộn tiếng Việt có dấu với chữ Hán trong bản tiếng Nhật. | クアオン祠 / カップティエン祠 / クアンニン博物館 |
| `ko` | 🟡 MEDIUM | `headings[7..9], blocks[18..20]` | Đền Cửa Ông / Đền Cặp Tiên / Bảo Tàng Quảng Ninh | Cửa Ông 사당 / Cặp Tiên 사당 / Quảng Ninh 박물관 | `mixed_script` | Phần Địa điểm gần đây trộn tiếng Việt có dấu với chữ Hangul trong bản tiếng Hàn. | 꾸어옹 사당 / 깝띠엔 사당 / 꽝닌 박물관 |
| `zh` | 🟡 MEDIUM | `headings[7..9], blocks[18..20]` | Đền Cửa Ông / Đền Cặp Tiên / Bảo Tàng Quảng Ninh | Cửa Ông庙 / Cặp Tiên庙 / Quảng Ninh博物馆 | `mixed_script` | Phần Địa điểm gần đây trộn tiếng Việt có dấu với chữ Hán trong bản tiếng Trung. | 翁门庙 / 锦仙庙 / 广宁博物馆 |
