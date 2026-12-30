# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hai-phong/chua-nam-hai`

- **Route:** `/van-hoa/hai-phong/chua-nam-hai`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hai-phong/chua-nam-hai
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hai-phong__chua-nam-hai.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/chua-nam-hai | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hai-phong/chua-nam-hai | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hai-phong/chua-nam-hai | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hai-phong/chua-nam-hai | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/chua-nam-hai | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hai-phong/chua-nam-hai | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hai-phong/chua-nam-hai | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟡 MEDIUM | `blocks[5],blocks[13]` | phường Lê Chân | 레쩐 프엉 | `untranslated_word_in_sentence` | Đơn vị hành chính 'phường' bị phiên âm nguyên văn thành '프엉' trong câu tiếng Hàn thay vì dịch nghĩa. | Đổi '레쩐 프엉' thành '레쩐구' hoặc '레쩐 방'. |
| `ko` | 🔵 LOW | `title` | Chùa Nam Hải - Hải Phòng \| Deep Culture | 남하이 사원 - 하이퐁 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
