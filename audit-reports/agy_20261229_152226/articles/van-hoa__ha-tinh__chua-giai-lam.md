# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-tinh/chua-giai-lam`

- **Route:** `/van-hoa/ha-tinh/chua-giai-lam`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-tinh/chua-giai-lam
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-tinh__chua-giai-lam.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-giai-lam | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-tinh/chua-giai-lam | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-tinh/chua-giai-lam | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-tinh/chua-giai-lam | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-giai-lam | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-tinh/chua-giai-lam | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-tinh/chua-giai-lam | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `blocks[10]` | “Chùa Giai gió mát trăng thanh / Ai đi đến đó, thấy mình thảnh thơi” | „Chùa Giai gió mát trăng thanh / Ai đi đến đó, thấy mình thảnh thơi“ | `untranslated_term` | Để nguyên cả câu thơ tiếng Việt trong bản tiếng Đức mà không dịch nghĩa. | „Giai-Pagode, kühler Wind, klarer Mond / Wer dorthin geht, fühlt sich unbeschwert“ |
| `fr` | 🟡 MEDIUM | `blocks[10]` | “Chùa Giai gió mát trăng thanh / Ai đi đến đó, thấy mình thảnh thơi” | « Chùa Giai gió mát trăng thanh / Ai đi đến đó, thấy mình thảnh thơi » | `untranslated_term` | Để nguyên cả câu thơ tiếng Việt trong bản tiếng Pháp mà không dịch nghĩa. | « Pagode Giai, vent frais, lune claire / Quiconque s'y rend se sent apaisé » |
| `ko` | 🟡 MEDIUM | `description, blocks[5]` | phường Hà Huy Tập | 하후이떱坊 | `mixed_script` | Trộn chữ Hán ("坊") vào giữa câu tiếng Hàn ("하후이떱坊"). | 하후이떱 방 |
| `ko` | 🔵 LOW | `title` | Chùa Giai Lam - Hà Tĩnh \| Deep Culture | 자이람 사원 - 하띤 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
