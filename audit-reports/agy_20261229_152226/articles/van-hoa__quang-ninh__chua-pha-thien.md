# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/quang-ninh/chua-pha-thien`

- **Route:** `/van-hoa/quang-ninh/chua-pha-thien`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/quang-ninh/chua-pha-thien
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__quang-ninh__chua-pha-thien.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/quang-ninh/chua-pha-thien | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/quang-ninh/chua-pha-thien | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/quang-ninh/chua-pha-thien | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/quang-ninh/chua-pha-thien | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/quang-ninh/chua-pha-thien | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/quang-ninh/chua-pha-thien | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/quang-ninh/chua-pha-thien | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[5]` | phường Cửa Ông | クアオンチン街区 | `wrong_place_name` | Dịch sai tên địa danh "phường Cửa Ông" thành "クアオンチン街区" (thừa âm "チン"). | クアオン街区 |
| `de` | 🟡 MEDIUM | `blocks[14]` | những ngày sóc, vọng | an sóc- und vọng-Tagen | `untranslated_term` | Để sót từ tiếng Việt có dấu "sóc" và "vọng" chưa dịch trong câu tiếng Đức. | an Neumond- und Vollmondtagen |
| `en` | 🟡 MEDIUM | `blocks[14]` | những ngày sóc, vọng | on the days of sóc and vọng | `untranslated_term` | Để sót từ tiếng Việt có dấu "sóc" và "vọng" chưa dịch trong câu tiếng Anh. | on the new moon and full moon days |
| `es` | 🟡 MEDIUM | `blocks[14]` | những ngày sóc, vọng | en los días de sóc y vọng | `untranslated_term` | Để sót từ tiếng Việt có dấu "sóc" và "vọng" chưa dịch trong câu tiếng Tây Ban Nha. | en los días de luna nueva y luna llena |
| `fr` | 🟡 MEDIUM | `blocks[14]` | những ngày sóc, vọng | lors des jours de sóc, de vọng | `untranslated_term` | Để sót từ tiếng Việt có dấu "sóc" và "vọng" chưa dịch trong câu tiếng Pháp. | lors des jours de nouvelle et de pleine lune |
