# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/gia-lai/to-dinh-son-long`

- **Route:** `/van-hoa/gia-lai/to-dinh-son-long`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/gia-lai/to-dinh-son-long
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__gia-lai__to-dinh-son-long.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/to-dinh-son-long | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/gia-lai/to-dinh-son-long | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/gia-lai/to-dinh-son-long | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/gia-lai/to-dinh-son-long | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/to-dinh-son-long | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/gia-lai/to-dinh-son-long | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/gia-lai/to-dinh-son-long | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `headings[9], blocks[16]` | Tháp đôi | đôi Tower | `untranslated_word` | Dịch sót chữ 'đôi' trong 'Tháp đôi', tạo thành tên lai ghép lỗi 'đôi Tower'. **→ Gợi ý:** Twin Towers |
| `ja` | 🟠 HIGH | `headings[9], blocks[16]` | Tháp đôi | đôi塔 | `mixed_script` | Dịch sót chữ 'đôi' viết thường bằng chữ Latin ghép với chữ Hán '塔'. **→ Gợi ý:** 双塔 |
| `ko` | 🟠 HIGH | `headings[9], blocks[16]` | Tháp đôi | đôi 탑 | `mixed_script` | Dịch sót chữ 'đôi' bằng chữ Latin có dấu ghép với Hangul '탑'. **→ Gợi ý:** 쌍탑 |
| `zh` | 🟠 HIGH | `headings[9], blocks[16]` | Tháp đôi | đôi塔 | `mixed_script` | Dịch sót chữ 'đôi' bằng chữ Latin có dấu ghép với chữ Hán '塔'. **→ Gợi ý:** 双塔 |
| `en` | 🟡 MEDIUM | `headings[8], blocks[15]` | Nhà thờ Lòng Sông | Lòng Sông Cathedral | `mistranslation` | 'Nhà thờ Lòng Sông' là nhà thờ / tiểu chủng viện, không phải nhà thờ chính tòa (Cathedral). **→ Gợi ý:** Lòng Sông Church |
| `ja` | 🟡 MEDIUM | `headings[8], blocks[15]` | Nhà thờ Lòng Sông | Lòng Sông大聖堂 | `mistranslation` | 'Nhà thờ Lòng Sông' bị dịch nâng cấp sai thành '大聖堂' (nhà thờ chính tòa). **→ Gợi ý:** ロンソン教会 |
| `ko` | 🟡 MEDIUM | `headings[8], blocks[15]` | Nhà thờ Lòng Sông | Lòng Sông 대성당 | `mistranslation` | 'Nhà thờ Lòng Sông' bị dịch sai thành '대성당' (nhà thờ chính tòa). **→ Gợi ý:** 롱송 성당 |
| `zh` | 🟡 MEDIUM | `headings[8], blocks[15]` | Nhà thờ Lòng Sông | Lòng Sông大教堂 | `mistranslation` | 'Nhà thờ Lòng Sông' bị dịch sai thành '大教堂' (nhà thờ chính tòa / đại giáo đường). **→ Gợi ý:** 泷江教堂 |
