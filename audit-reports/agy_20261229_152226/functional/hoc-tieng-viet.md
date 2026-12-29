# Báo cáo Audit Trang Chức Năng — `/hoc-tieng-viet`

- **Route:** `/hoc-tieng-viet`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/hoc-tieng-viet
- **Nguồn dữ liệu:** `data/functional/by-slug/hoc-tieng-viet.json`
- **Người đánh giá:** AGY (Giai đoạn 2 — Functional)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | CRITICAL | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/hoc-tieng-viet | 🔴 CRITICAL | 5 | 5 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/hoc-tieng-viet | 🔴 CRITICAL | 5 | 5 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/hoc-tieng-viet | 🔴 CRITICAL | 5 | 5 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/hoc-tieng-viet | 🔴 CRITICAL | 5 | 5 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/hoc-tieng-viet | 🔴 CRITICAL | 5 | 5 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/hoc-tieng-viet | 🔴 CRITICAL | 5 | 5 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/hoc-tieng-viet | 🔴 CRITICAL | 5 | 5 | 0 | 0 | 0 |

## Chi tiết lỗi cần rà soát

| Locale | Mức độ | Trường (`field`) | Nguồn / Vị trí sửa | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de`, `en`, `es`, `fr`, `ja`, `ko`, `zh` | 🔴 CRITICAL | `blocks[0]` | i18n: `common.comingSoon.congDongEyebrow` | Cộng đồng Deep Culture | Cộng đồng Deep Culture | `untranslated` | Chưa dịch sang các ngôn ngữ này. **→ Gợi ý:** Dịch nội dung `blocks[0]` sang ngôn ngữ đích |
| `de`, `en`, `es`, `fr`, `ja`, `ko`, `zh` | 🔴 CRITICAL | `blocks[1]` | Component / CMS của `/hoc-tieng-viet` | Học tiếng Việt cùng Tiếng Việt TV | Học tiếng Việt cùng Tiếng Việt TV | `untranslated` | Chưa dịch sang các ngôn ngữ này. **→ Gợi ý:** Dịch nội dung `blocks[1]` sang ngôn ngữ đích |
| `de`, `en`, `es`, `fr`, `ja`, `ko`, `zh` | 🔴 CRITICAL | `blocks[2]` | Component / CMS của `/hoc-tieng-viet` | Từ lời chào đến câu chuyện bên mâm cơm, luyện phát âm và trò chuyện cùng AI qua những tình huống quen thuộc trong đời sống người Việt. | Từ lời chào đến câu chuyện bên mâm cơm, luyện phát âm và trò chuyện cùng AI qua những tình huống quen thuộc trong đời sống người Việt. | `untranslated` | Chưa dịch sang các ngôn ngữ này. **→ Gợi ý:** Dịch nội dung `blocks[2]` sang ngôn ngữ đích |
| `de`, `en`, `es`, `fr`, `ja`, `ko`, `zh` | 🔴 CRITICAL | `h1` | Component / CMS của `/hoc-tieng-viet` | Học tiếng Việt cùng Tiếng Việt TV | Học tiếng Việt cùng Tiếng Việt TV | `untranslated` | Chưa dịch sang các ngôn ngữ này. **→ Gợi ý:** Dịch nội dung `h1` sang ngôn ngữ đích |
| `de`, `en`, `es`, `fr`, `ja`, `ko`, `zh` | 🔴 CRITICAL | `headings[0]` | Component / CMS của `/hoc-tieng-viet` | Học tiếng Việt cùng Tiếng Việt TV | Học tiếng Việt cùng Tiếng Việt TV | `untranslated` | Chưa dịch sang các ngôn ngữ này. **→ Gợi ý:** Dịch nội dung `headings[0]` sang ngôn ngữ đích |
