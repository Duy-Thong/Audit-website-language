# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dien-bien/thanh-ban-phu`

- **Route:** `/van-hoa/dien-bien/thanh-ban-phu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dien-bien/thanh-ban-phu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dien-bien__thanh-ban-phu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/thanh-ban-phu | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dien-bien/thanh-ban-phu | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dien-bien/thanh-ban-phu | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dien-bien/thanh-ban-phu | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/thanh-ban-phu | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dien-bien/thanh-ban-phu | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dien-bien/thanh-ban-phu | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `zh` | 🟡 MEDIUM | `description` | Thành Bản Phủ (còn gọi là Thành Chiềng Lề) nằm tại xã Noong Hẹt, tỉnh Điện Biên | 班府城（又称 Chiềng Lề 城）位于奠边省清安县（原属奠边县） | `wrong_place_name` | Dịch sai tên địa danh 'xã Noong Hẹt' thành '清安县' (Thanh An) và dùng sai cấp hành chính '县' (huyện) thay vì '社' (xã). **→ Gợi ý:** 班府城（又称 Chiềng Lề 城）位于奠边省农赫社（原属奠边县） |
| `zh` | 🔵 LOW | `blocks[5]` | nằm tại thôn Tân Lập, xã Thanh An, tỉnh Điện Biên | 位于奠边省清安县新立村 | `wrong_terminology` | Dịch cấp hành chính 'xã Thanh An' thành '清安县' (huyện Thanh An) gây nhầm lẫn cấp xã và cấp huyện. **→ Gợi ý:** 位于奠边省清安社新立村 |
