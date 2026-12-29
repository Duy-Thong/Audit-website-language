# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/an-giang/dien-preah-vihear`

- **Route:** `/van-hoa/an-giang/dien-preah-vihear`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/dien-preah-vihear
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__an-giang__dien-preah-vihear.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/an-giang/dien-preah-vihear | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/an-giang/dien-preah-vihear | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/an-giang/dien-preah-vihear | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/an-giang/dien-preah-vihear | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/dien-preah-vihear | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/an-giang/dien-preah-vihear | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/an-giang/dien-preah-vihear | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `headings[11]` | Miếu Bà Chúa Xứ Núi Sam | 사미산 바쭈아쓰 사당 | `mistranslated` | Phiên âm sai tên Núi Sam thành '사미산' (Sami). **→ Gợi ý:** 삼산 바쭈아쓰 사당 |
| `zh` | 🟠 HIGH | `headings[10]` | Chùa Ông Bắc (Bắc Đế Miếu) | 北帝庙（关帝庙） | `cultural_term_error` | Nhầm lẫn đối tượng thờ tự: Bắc Đế Miếu bị chú thích thành 关帝庙 (Quan Đế Miếu). **→ Gợi ý:** 北帝庙（翁北寺） |
| `ja` | 🟡 MEDIUM | `description` | người dân vùng Bảy Núi tìm đến chiêm bái | ここはバインヌイ山地域の人々が巡礼や参拝 | `mistranslated` | Phiên âm sai địa danh Bảy Núi thành バインヌイ. **→ Gợi ý:** ここはバイヌイ（七山）地域の人々が |
| `ko` | 🟡 MEDIUM | `blocks[5]` | nằm trong khuôn viên chùa Serey Meang Kolsakor | 쩌우 세레이 미앙 꼴사꼬 사찰 경내에 있으며 | `mistranslated` | Từ 'chùa' bị phiên âm sai thành '쩌우' (Châu) và lặp thêm '사찰'. **→ Gợi ý:** 세레이 메앙 콜사코르 사찰 경내에 있으며 |
| `ko` | 🟡 MEDIUM | `headings[12]` | Chùa Hang | 축항 사원 | `mistranslated` | Phiên âm sai 'Chùa Hang' thành '축항 사원'. **→ Gợi ý:** 항 사원 (동굴 사찰) |
