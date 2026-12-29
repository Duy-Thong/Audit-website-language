# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-tinh/chua-dai-hung`

- **Route:** `/van-hoa/ha-tinh/chua-dai-hung`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-tinh/chua-dai-hung
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-tinh__chua-dai-hung.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-dai-hung | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-tinh/chua-dai-hung | 🟠 HIGH | 2 | 1 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-tinh/chua-dai-hung | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-tinh/chua-dai-hung | 🔵 LOW | 1 | 0 | 0 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-dai-hung | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-tinh/chua-dai-hung | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-tinh/chua-dai-hung | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[8], blocks[9]` | Thủy tổ Kinh Dương Vương | 水祖京陽王 | `mistranslation` | Dịch sai từ Hán-Việt "Thủy tổ" (始祖 - tổ tiên đầu tiên) thành "水祖" (Thủy = nước). **→ Gợi ý:** 始祖京陽王 |
| `ko` | 🟠 HIGH | `blocks[8], blocks[9]` | Thủy tổ Kinh Dương Vương | 수조 경양왕 | `mistranslation` | Dịch sai từ Hán-Việt "Thủy tổ" (始祖 - tổ tiên đầu tiên) thành "수조" (水祖 = tổ nước); tiếng Hàn đúng là "시조". **→ Gợi ý:** 시조 경양왕 |
| `en` | 🟡 MEDIUM | `blocks[8], blocks[9]` | Thủy tổ Kinh Dương Vương | Temple of Thủy tổ Kinh Dương Vương | `untranslated_term` | Sót danh từ chung tiếng Việt "Thủy tổ" chưa dịch trong câu tiếng Anh. **→ Gợi ý:** Founding Ancestor Kinh Dương Vương |
| `ja` | 🔵 LOW | `headings[7], blocks[17]` | Chùa Đá (Thạch Động Tự) | Đá寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt ("Đá") với chữ Hán ("寺"), không nhất quán với "石寺（石洞寺）". **→ Gợi ý:** 石寺（石洞寺） |
| `zh` | 🔵 LOW | `headings[7], blocks[17]` | Chùa Đá (Thạch Động Tự) | Đá寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt ("Đá") với chữ Hán ("寺"), không nhất quán với "石寺（石洞寺）". **→ Gợi ý:** 石寺（石洞寺） |
