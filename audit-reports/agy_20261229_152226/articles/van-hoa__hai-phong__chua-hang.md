# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hai-phong/chua-hang`

- **Route:** `/van-hoa/hai-phong/chua-hang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hai-phong/chua-hang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hai-phong__chua-hang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/chua-hang | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hai-phong/chua-hang | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hai-phong/chua-hang | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hai-phong/chua-hang | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/chua-hang | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hai-phong/chua-hang | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hai-phong/chua-hang | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `title,h1,headings[0],headings[2],blocks[5]` | Chùa Hang | hang寺 | `untranslated_word_in_sentence` | Từ 'Hang' bị giữ nguyên chữ Latin viết thường lẫn trong câu tiếng Trung ('hang寺', kèm khoảng trắng thừa). | Dịch thống nhất thành '岩寺' hoặc '杭寺'. |
| `es` | 🟡 MEDIUM | `blocks[7]` | một nhà sư thường được gọi là sư Bần, người Thiên Trúc | un monje conocido como el monje Bần, originario de Thiên Trúc | `untranslated_word_in_sentence` | Danh từ 'Thiên Trúc' (Ấn Độ cổ) bị giữ nguyên tiếng Việt trong câu tiếng Tây Ban Nha mà không giải thích. | Đổi thành 'originario de la India (Thiên Trúc)' hoặc 'originario de la India'. |
| `ko` | 🟡 MEDIUM | `blocks[2]` | Chùa Hang | 쭈아 항 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hang' \| Thực tế='쭈아 항' \| Chuẩn H1='축항 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `fr` | 🔵 LOW | `blocks[10]` | một số dấu tích đã bị hư hỏng | certains vestiges ont été endommagrés | `grammar_typo` | Lỗi chính tả tiếng Pháp: 'endommagrés' thừa chữ 'r'. | Sửa thành 'endommagés'. |
