# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-nai/hien-lam-son-tu`

- **Route:** `/van-hoa/dong-nai/hien-lam-son-tu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-nai/hien-lam-son-tu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-nai__hien-lam-son-tu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/hien-lam-son-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-nai/hien-lam-son-tu | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-nai/hien-lam-son-tu | 🔵 LOW | 1 | 0 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-nai/hien-lam-son-tu | 🔵 LOW | 1 | 0 | 0 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/hien-lam-son-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-nai/hien-lam-son-tu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-nai/hien-lam-son-tu | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `blocks[7], blocks[8], blocks[12]` | do Thiền sư Huệ Lâm / của vị Thiền sư | von Thiền sư Huệ Lâm / des Thiền sư | `untranslated_word` | Sót danh từ tiếng Việt "Thiền sư" giữa câu tiếng Đức. **→ Gợi ý:** von Zen-Meister Huệ Lâm / des Zen-Meisters |
| `ja` | 🔵 LOW | `headings[9]` | Chùa Thanh Lương | Thanh Lương寺 | `mixed_script` | Trộn ký tự Latin có dấu tiếng Việt với chữ Hán (寺) trong mục địa điểm gần đây. **→ Gợi ý:** タインレオン寺 |
| `ko` | 🔵 LOW | `headings[9]` | Chùa Thanh Lương | Thanh Lương 사찰 | `mixed_script` | Trộn ký tự Latin có dấu tiếng Việt với chữ Hangul (사찰) trong mục địa điểm gần đây. **→ Gợi ý:** 타인르엉 사원 |
| `zh` | 🔵 LOW | `headings[9]` | Chùa Thanh Lương | Thanh Lương寺 | `mixed_script` | Trộn ký tự Latin có dấu tiếng Việt với chữ Hán (寺) trong mục địa điểm gần đây. **→ Gợi ý:** 清凉寺 |
