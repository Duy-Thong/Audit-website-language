# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hung-yen/den-tien-la`

- **Route:** `/van-hoa/hung-yen/den-tien-la`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hung-yen/den-tien-la
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hung-yen__den-tien-la.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hung-yen/den-tien-la | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hung-yen/den-tien-la | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hung-yen/den-tien-la | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hung-yen/den-tien-la | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hung-yen/den-tien-la | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hung-yen/den-tien-la | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hung-yen/den-tien-la | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[4]` | đánh đuổi quân Đông Hán do Thái thú Tô Định cầm đầu. | 太守ス・ディンを首領とする東漢軍を撃退する功績を挙げました。 | `wrong_name` | Tên Thái thú Tô Định bị phiên âm sai thành 'ス・ディン' (Su Định). | Sửa thành '蘇定（ト・ディン）'. |
| `de` | 🟡 MEDIUM | `description` | đền Tiên La thờ Đông Nhung Đại Tướng Quân Vũ Thị Thục. | ist der Tiên La-Tempel dem Đông Nhung Đại Tướng Quân Vũ Thị Thục gewidmet. | `untranslated_term` | Danh hiệu 'Đông Nhung Đại Tướng Quân' (và 'Bát Nạn Tướng Quân' ở blocks[4], blocks[6]) bị để nguyên tiếng Việt. | Dịch danh hiệu sang tiếng Đức kèm chú thích nếu cần. |
| `fr` | 🟡 MEDIUM | `description` | đền Tiên La thờ Đông Nhung Đại Tướng Quân Vũ Thị Thục. | le temple de Tiên La est dédié au Đông Nhung Đại Tướng Quân Vũ Thị Thục. | `untranslated_term` | Danh hiệu tiếng Việt 'Đông Nhung Đại Tướng Quân' bị để nguyên giữa câu tiếng Pháp; lỗi tương tự ở blocks[4] với 'Bát Nạn Tướng Quân'. | Dịch sang tiếng Pháp (ví dụ 'à la Grande Générale Đông Nhung Vũ Thị Thục'). |
| `ko` | 🟡 MEDIUM | `blocks[6]` | tứ linh (Long - Lân - Quy - Phượng) đan xen với tứ quý (Tùng - Trúc - Cúc - Mai) | 사룡(용-린-귀-봉)과 사계(송-죽-국-매)가 조화롭게 얽힌 부조 주제로 | `cultural_mistranslation` | 'tứ linh' (四靈) bị dịch nhầm thành '사룡' (Tứ Long / 四龍). | Sửa '사룡' thành '사령(四靈)'. |
| `es` | 🔵 LOW | `description` | kiến trúc "Tiền nhất – Hậu đinh" | destaca por su arquitectura "Tien nhat – Hau..." | `untranslated_term` | Thuật ngữ kiến trúc 'Tiền nhất – Hậu đinh' bị để nguyên tiếng Việt không dịch ở description và blocks[5]. | Dịch hoặc giải thích ngắn gọn (ví dụ 'Pabellón frontal en Nhất – Santuario en Đinh'). |
| `fr` | 🔵 LOW | `blocks[5]` | kiểu "Tiền nhất – Hậu đinh"... Tam quan ngoại, Tam quan nội, Tiền tế, Trung tế và Hậu cung. | modèle « Tiền nhất – Hậu đinh »... Tam quan ngoại, Tam quan nội, Tiền tế, Trung tế et Hậu cung. | `untranslated_term` | Hàng loạt thuật ngữ kiến trúc để nguyên tiếng Việt không chú thích trong blocks[5] và blocks[6]. | Bổ sung giải thích tiếng Pháp cho các hạng mục kiến trúc. |
