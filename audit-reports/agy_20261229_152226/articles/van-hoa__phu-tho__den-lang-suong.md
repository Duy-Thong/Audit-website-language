# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/phu-tho/den-lang-suong`

- **Route:** `/van-hoa/phu-tho/den-lang-suong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/phu-tho/den-lang-suong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__phu-tho__den-lang-suong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/den-lang-suong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/phu-tho/den-lang-suong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/phu-tho/den-lang-suong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/phu-tho/den-lang-suong | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/den-lang-suong | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/phu-tho/den-lang-suong | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/phu-tho/den-lang-suong | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `headings[4], blocks[10]` | Làng cổ Sơn Vi | cổ Sơn Vi Village | `untranslated_fragment` | Sót từ tiếng Việt có dấu 'cổ' trong tên tiếng Anh thay vì 'Ancient'. | Sơn Vi Ancient Village |
| `ja` | 🟡 MEDIUM | `headings[4,8,10], blocks[10,14,16]` | Làng cổ Sơn Vi / Động Tiên Phi / Đền Ngự Dội | cổ Sơn Vi村 / Tiên Phi洞窟 / Ngự Dội祠 | `mixed_script` | Tên địa điểm gần đây trộn tiếng Việt có dấu (gồm cả 'cổ') với Hán tự tiếng Nhật. | ソンヴィ古村 / ティエン・フィ洞窟 / グー・ゾイ祠 |
| `ko` | 🟡 MEDIUM | `headings[4,8,10], blocks[10,14,16]` | Làng cổ Sơn Vi / Động Tiên Phi / Đền Ngự Dội | cổ Sơn Vi 마을 / Tiên Phi 동굴 / Ngự Dội 사당 | `mixed_script` | Tên địa điểm gần đây trộn tiếng Việt có dấu (gồm cả 'cổ') với tiếng Hàn. | 선비 고대 마을 / 띠엔피 동굴 / 응으조이 사당 |
| `zh` | 🟡 MEDIUM | `headings[4,8,10], blocks[10,14,16]` | Làng cổ Sơn Vi / Động Tiên Phi / Đền Ngự Dội | cổ Sơn Vi村 / Tiên Phi洞 / Ngự Dội庙 | `mixed_script` | Tên địa điểm gần đây trộn tiếng Việt có dấu (gồm cả 'cổ') với chữ Hán. | 山围古村 / 仙妃洞 / 御濑庙 |
| `zh` | 🔵 LOW | `blocks[4]` | huyện Thanh Xuyên | 清川縣 | `mixed_script` | Lẫn chữ Hán phồn thể '縣' trong văn bản tiếng Trung giản thể. | 清川县 |
