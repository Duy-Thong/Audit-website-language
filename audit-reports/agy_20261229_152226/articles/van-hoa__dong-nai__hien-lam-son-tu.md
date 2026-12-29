# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-nai/hien-lam-son-tu`

- **Route:** `/van-hoa/dong-nai/hien-lam-son-tu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-nai/hien-lam-son-tu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-nai__hien-lam-son-tu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/hien-lam-son-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-nai/hien-lam-son-tu | 🟡 MEDIUM | 4 | 0 | 2 | 2 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-nai/hien-lam-son-tu | 🟡 MEDIUM | 4 | 0 | 2 | 2 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-nai/hien-lam-son-tu | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/hien-lam-son-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-nai/hien-lam-son-tu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-nai/hien-lam-son-tu | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `blocks[7], blocks[8], blocks[12]` | do Thiền sư Huệ Lâm / của vị Thiền sư | von Thiền sư Huệ Lâm / des Thiền sư | `untranslated_word` | Sót danh từ tiếng Việt "Thiền sư" giữa câu tiếng Đức. | von Zen-Meister Huệ Lâm / des Zen-Meisters |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Tổ đình Long Thiền | Tổ đình Long Thiền | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tổ, đình, Thiền) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Khu di tích lịch sử Đình Tân Lân | Khu di tích lịch sử Đình Tân Lân | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (lịch, sử, Đình) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Tổ đình Long Thiền | Tổ đình Long Thiền | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tổ, đình, Thiền) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Khu di tích lịch sử Đình Tân Lân | Khu di tích lịch sử Đình Tân Lân | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (lịch, sử, Đình) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Tổ đình Long Thiền | Tổ đình Long Thiền | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tổ, đình, Thiền) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Khu di tích lịch sử Đình Tân Lân | Khu di tích lịch sử Đình Tân Lân | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (lịch, sử, Đình) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `ja` | 🔵 LOW | `headings[9]` | Chùa Thanh Lương | Thanh Lương寺 | `mixed_script` | Trộn ký tự Latin có dấu tiếng Việt với chữ Hán (寺) trong mục địa điểm gần đây. | タインレオン寺 |
| `ja` | 🔵 LOW | `title` | Hiển Lâm Sơn Tự - Đồng Nai \| Deep Culture | 顕林山寺 - ドンナイ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `headings[9]` | Chùa Thanh Lương | Thanh Lương 사찰 | `mixed_script` | Trộn ký tự Latin có dấu tiếng Việt với chữ Hangul (사찰) trong mục địa điểm gần đây. | 타인르엉 사원 |
| `ko` | 🔵 LOW | `title` | Hiển Lâm Sơn Tự - Đồng Nai \| Deep Culture | 히엔럼선사 - 동나이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `zh` | 🔵 LOW | `headings[9]` | Chùa Thanh Lương | Thanh Lương寺 | `mixed_script` | Trộn ký tự Latin có dấu tiếng Việt với chữ Hán (寺) trong mục địa điểm gần đây. | 清凉寺 |
