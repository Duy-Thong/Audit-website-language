# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/nghe-an/bao-tang-nghe-an`

- **Route:** `/van-hoa/nghe-an/bao-tang-nghe-an`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/nghe-an/bao-tang-nghe-an
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__nghe-an__bao-tang-nghe-an.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/bao-tang-nghe-an | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/nghe-an/bao-tang-nghe-an | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/nghe-an/bao-tang-nghe-an | 🟠 HIGH | 2 | 1 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/nghe-an/bao-tang-nghe-an | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/bao-tang-nghe-an | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/nghe-an/bao-tang-nghe-an | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/nghe-an/bao-tang-nghe-an | 🟡 MEDIUM | 2 | 0 | 1 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[5]` | thuộc phường Thành Vinh, tỉnh Nghệ An | 응에안성 타인빈坊 다오떤 거리 7번지와 10번지에 | `mixed_script` | Trộn chữ Hán '坊' vào giữa câu tiếng Hàn ('타인빈坊'). | Sửa thành '타인빈 프엉(phường)' hoặc '타인빈 동'. |
| `de` | 🟡 MEDIUM | `blocks[5]` | Tiền thân là Bảo tàng Nghệ An | Es ist der ehemalige Museum von Nghệ An | `grammar` | Sai giống danh từ tiếng Đức: 'Museum' là giống trung (das Museum), không dùng 'der ehemalige Museum'. | Sửa thành 'Es ist das ehemalige Museum von Nghệ An'. |
| `es` | 🟡 MEDIUM | `blocks[8]` | Dao găm chuôi hình rắn ngậm chân voi | también cuenta con el Daga con mango en forma de serpiente | `grammar` | Sai giống danh từ tiếng Tây Ban Nha: 'Daga' là giống cái (la Daga), không dùng 'el Daga'. | Sửa thành 'la Daga con mango en forma de serpiente'. |
| `ja` | 🟡 MEDIUM | `headings[11]` | Đền Yên Duệ | イエンズエ寺 | `mistranslation` | 'Đền' (miếu/đền thờ) bị dịch nhầm thành '寺' (chùa Phật giáo), không nhất quán với '祠'/'廟' ở các đền khác (lặp lại ở blocks[22]). | Sửa 'イエンズエ寺' thành 'イエンズエ廟' hoặc 'イエンズエ祠'. |
| `de` | 🔵 LOW | `headings[8]` | Chùa Diệc / Đền Hồng Sơn / Chùa Cần Linh | Chùa Diệc / Đền Hồng Sơn / Chùa Cần Linh | `untranslated_term` | 3 địa danh đầu trong 'Orte in der Nähe' để nguyên 'Chùa'/'Đền', không dịch như 5 địa danh sau (Tempel/Pagode) (lặp lại ở blocks[19..21]). | Dịch thống nhất thành 'Pagode Diệc', 'Hồng-Sơn-Tempel', 'Pagode Cần Linh'. |
| `es` | 🔵 LOW | `headings[8]` | Chùa Diệc / Đền Hồng Sơn / Chùa Cần Linh | Chùa Diệc / Đền Hồng Sơn / Chùa Cần Linh | `untranslated_term` | 3 địa danh đầu trong 'Lugares cercanos' để nguyên 'Chùa'/'Đền', không dịch như 5 địa danh sau (Templo/Pagoda) (lặp lại ở blocks[19..21]). | Dịch thống nhất thành 'Pagoda Diệc', 'Templo Hồng Sơn', 'Pagoda Cần Linh'. |
| `fr` | 🔵 LOW | `headings[8]` | Chùa Diệc / Đền Hồng Sơn / Chùa Cần Linh | Chùa Diệc / Đền Hồng Sơn / Chùa Cần Linh | `untranslated_term` | 3 địa danh đầu trong mục 'Lieux à proximité' để nguyên 'Chùa'/'Đền', không dịch như 5 địa danh sau (Temple/Pagode) (lặp lại ở blocks[19..21]). | Dịch thống nhất thành 'Pagode Diệc', 'Temple Hồng Sơn', 'Pagode Cần Linh'. |
| `ko` | 🔵 LOW | `headings[13]` | Đền Ông Hoàng Mười | 오황무이 사당 | `transliteration_error` | 'Ông' bị phiên âm thiếu phụ âm cuối thành '오' (lặp lại ở blocks[24]). | Sửa thành '옹 호앙 므어이 사당' hoặc '옹황무이 사당'. |
