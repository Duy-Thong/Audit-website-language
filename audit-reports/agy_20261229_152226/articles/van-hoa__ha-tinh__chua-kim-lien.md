# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-tinh/chua-kim-lien`

- **Route:** `/van-hoa/ha-tinh/chua-kim-lien`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-tinh/chua-kim-lien
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-tinh__chua-kim-lien.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-kim-lien | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-tinh/chua-kim-lien | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-tinh/chua-kim-lien | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-tinh/chua-kim-lien | 🔵 LOW | 1 | 0 | 0 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-kim-lien | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-tinh/chua-kim-lien | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-tinh/chua-kim-lien | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `headings[11], blocks[21]` | Chùa Phổ Độ | 포득사 | `wrong_name` | Sai tên chùa: "Phổ Độ" (普度) bị dịch thành "포득사" (Phổ Đức tự), đúng phải là "포도사". **→ Gợi ý:** 포도사 |
| `de` | 🟡 MEDIUM | `blocks[12]` | Pháp đàn hướng về thân quyến... | Das Pháp đàn richtete sich an Verwandte... | `untranslated_term` | Sót danh từ tiếng Việt "Pháp đàn" chưa dịch trong câu tiếng Đức. **→ Gợi ý:** Der Gebetsaltar richtete sich an Verwandte... |
| `fr` | 🟡 MEDIUM | `blocks[12]` | Pháp đàn hướng về thân quyến... | Le pháp đàn était dédié aux proches... | `untranslated_term` | Sót danh từ tiếng Việt "pháp đàn" chưa dịch trong câu tiếng Pháp. **→ Gợi ý:** L'autel de prière était dédié aux proches... |
| `ko` | 🟡 MEDIUM | `headings[12], blocks[22]` | Chùa Triệu Sơn | 사오 찌에우선 | `mistranslation` | Sai từ loại: "Chùa" bị dịch nhầm thành "사오", đúng phải là "찌에우선 사찰" hoặc "조산사". **→ Gợi ý:** 찌에우선 사찰 |
| `ja` | 🔵 LOW | `headings[8..9], blocks[18..19]` | Chùa Đại Hùng, Chùa Đá (Thạch Động Tự) | Đại Hùng寺, Đá寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán ("寺"). **→ Gợi ý:** 大雄寺、石寺（石洞寺） |
| `zh` | 🔵 LOW | `headings[8..9], blocks[18..19]` | Chùa Đại Hùng, Chùa Đá (Thạch Động Tự) | Đại Hùng寺, Đá寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán ("寺"). **→ Gợi ý:** 大雄寺、石寺（石洞寺） |
