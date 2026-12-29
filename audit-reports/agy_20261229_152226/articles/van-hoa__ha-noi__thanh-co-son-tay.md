# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/thanh-co-son-tay`

- **Route:** `/van-hoa/ha-noi/thanh-co-son-tay`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/thanh-co-son-tay
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__thanh-co-son-tay.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/thanh-co-son-tay | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/thanh-co-son-tay | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/thanh-co-son-tay | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/thanh-co-son-tay | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/thanh-co-son-tay | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-noi/thanh-co-son-tay | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-noi/thanh-co-son-tay | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `headings[9], blocks[17]` | Đình Thổ Tang | 土江亭 | `wrong_proper_name` | Dịch sai địa danh 'Thổ Tang' thành '土江' (Thổ Giang). **→ Gợi ý:** Đổi thành '土唐亭' hoặc 'Thổ Tang亭'. |
| `en` | 🟡 MEDIUM | `headings[5], blocks[13]` | Làng cổ Đường Lâm | cổ Đường Lâm Village | `untranslated_fragment` | Từ tiếng Việt 'cổ' bị sót lại nguyên dạng trong cụm tiếng Anh 'cổ Đường Lâm Village'. **→ Gợi ý:** Đổi thành 'Đường Lâm Ancient Village'. |
| `ja` | 🟡 MEDIUM | `headings[5], blocks[13]` | Làng cổ Đường Lâm | cổ Đường Lâm村 | `untranslated_fragment` | Từ tiếng Việt 'cổ' bị sót lại và ghép trực tiếp với hậu tố tiếng Nhật '村'. **→ Gợi ý:** Đổi thành 'ドゥオンラム古村' hoặc 'Đường Lâm古村'. |
| `ko` | 🟡 MEDIUM | `blocks[4]` | phường Sơn Tây, thành phố Hà Nội | 하노이시 선떠이坊에 위치해 있습니다. | `mixed_script` | Trộn ký tự Hán tự '坊' trực tiếp vào giữa câu tiếng Hàn (Hangul). **→ Gợi ý:** Thay '선떠이坊' bằng '선떠이방' hoặc '선떠이동'. |
| `ko` | 🟡 MEDIUM | `headings[5], blocks[13]` | Làng cổ Đường Lâm | cổ Đường Lâm 마을 | `untranslated_fragment` | Từ tiếng Việt 'cổ' bị sót lại nguyên dạng trong cụm tiếng Hàn. **→ Gợi ý:** Đổi thành '드엉럼 고대 마을' hoặc 'Đường Lâm 고대 마을'. |
| `zh` | 🟡 MEDIUM | `headings[5], blocks[13]` | Làng cổ Đường Lâm | cổ Đường Lâm村 | `untranslated_fragment` | Từ tiếng Việt 'cổ' bị sót lại và ghép với chữ Hán '村'. **→ Gợi ý:** Đổi thành '唐林古村'. |
