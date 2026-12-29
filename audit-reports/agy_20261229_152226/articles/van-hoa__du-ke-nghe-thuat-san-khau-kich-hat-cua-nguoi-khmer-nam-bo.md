# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/du-ke-nghe-thuat-san-khau-kich-hat-cua-nguoi-khmer-nam-bo`

- **Route:** `/van-hoa/du-ke-nghe-thuat-san-khau-kich-hat-cua-nguoi-khmer-nam-bo`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/du-ke-nghe-thuat-san-khau-kich-hat-cua-nguoi-khmer-nam-bo
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__du-ke-nghe-thuat-san-khau-kich-hat-cua-nguoi-khmer-nam-bo.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/du-ke-nghe-thuat-san-khau-kich-hat-cua-nguoi-khmer-nam-bo | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/du-ke-nghe-thuat-san-khau-kich-hat-cua-nguoi-khmer-nam-bo | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/du-ke-nghe-thuat-san-khau-kich-hat-cua-nguoi-khmer-nam-bo | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/du-ke-nghe-thuat-san-khau-kich-hat-cua-nguoi-khmer-nam-bo | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/du-ke-nghe-thuat-san-khau-kich-hat-cua-nguoi-khmer-nam-bo | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/du-ke-nghe-thuat-san-khau-kich-hat-cua-nguoi-khmer-nam-bo | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/du-ke-nghe-thuat-san-khau-kich-hat-cua-nguoi-khmer-nam-bo | 🟠 HIGH | 2 | 1 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks[4]` | Dù kê là loại hình sân khấu kịch hát của người Khmer Nam Bộ, phát triển từ đầu thế kỷ XX... | (Thiếu đoạn mở đầu blocks[4]; de có 26 blocks so với 27 của vi, nhảy thẳng sang 'Die Geschichte des Dù kê beginnt...') | `array_mismatch` | Thiếu hoàn toàn đoạn dẫn mở đầu ở blocks[4] của bản vi, khiến mảng blocks chỉ còn 26 phần tử thay vì 27. **→ Gợi ý:** Bổ sung bản dịch tiếng Đức cho đoạn mở đầu ở blocks[4]. |
| `en` | 🟠 HIGH | `blocks[4]` | Dù kê là loại hình sân khấu kịch hát của người Khmer Nam Bộ, phát triển từ đầu thế kỷ XX... | (Thiếu đoạn mở đầu blocks[4]; en có 26 blocks so với 27 của vi, nhảy thẳng sang heading 'The story of dù kê...') | `array_mismatch` | Thiếu hoàn toàn đoạn dẫn mở đầu ở blocks[4] của bản vi, khiến mảng blocks chỉ còn 26 phần tử thay vì 27. **→ Gợi ý:** Bổ sung bản dịch tiếng Anh cho đoạn mở đầu ở blocks[4]. |
| `es` | 🟠 HIGH | `blocks[4]` | Dù kê là loại hình sân khấu kịch hát của người Khmer Nam Bộ, phát triển từ đầu thế kỷ XX... | (Thiếu đoạn mở đầu blocks[4]; es có 26 blocks so với 27 của vi, nhảy thẳng sang 'La historia del dù kê comienza...') | `array_mismatch` | Thiếu hoàn toàn đoạn dẫn mở đầu ở blocks[4] của bản vi, khiến mảng blocks chỉ còn 26 phần tử thay vì 27. **→ Gợi ý:** Bổ sung bản dịch tiếng Tây Ban Nha cho đoạn mở đầu ở blocks[4]. |
| `fr` | 🟠 HIGH | `blocks[4]` | Dù kê là loại hình sân khấu kịch hát của người Khmer Nam Bộ, phát triển từ đầu thế kỷ XX... | (Thiếu đoạn mở đầu blocks[4]; fr có 26 blocks so với 27 của vi, nhảy thẳng sang 'L'histoire du dù kê commence...') | `array_mismatch` | Thiếu hoàn toàn đoạn dẫn mở đầu ở blocks[4] của bản vi, khiến mảng blocks chỉ còn 26 phần tử thay vì 27. **→ Gợi ý:** Bổ sung bản dịch tiếng Pháp cho đoạn mở đầu ở blocks[4]. |
| `ja` | 🟠 HIGH | `blocks[4]` | Dù kê là loại hình sân khấu kịch hát của người Khmer Nam Bộ, phát triển từ đầu thế kỷ XX... | (Thiếu đoạn mở đầu blocks[4]; ja có 26 blocks so với 27 của vi, nhảy thẳng sang 'ドゥケの物語はバサック地方から始まる') | `array_mismatch` | Thiếu hoàn toàn đoạn dẫn mở đầu ở blocks[4] của bản vi, khiến mảng blocks chỉ còn 26 phần tử thay vì 27. **→ Gợi ý:** Bổ sung bản dịch tiếng Nhật cho đoạn mở đầu ở blocks[4]. |
| `ko` | 🟠 HIGH | `blocks[4]` | Dù kê là loại hình sân khấu kịch hát của người Khmer Nam Bộ, phát triển từ đầu thế kỷ XX... | (Thiếu đoạn mở đầu blocks[4]; ko có 26 blocks so với 27 của vi, nhảy thẳng sang '두께 이야기는 바삭 지역에서 시작되었다') | `array_mismatch` | Thiếu hoàn toàn đoạn dẫn mở đầu ở blocks[4] của bản vi, khiến mảng blocks chỉ còn 26 phần tử thay vì 27. **→ Gợi ý:** Bổ sung bản dịch tiếng Hàn cho đoạn mở đầu ở blocks[4]. |
| `zh` | 🟠 HIGH | `blocks[4]` | Dù kê là loại hình sân khấu kịch hát của người Khmer Nam Bộ, phát triển từ đầu thế kỷ XX... | (Thiếu đoạn mở đầu blocks[4]; zh có 26 blocks so với 27 của vi, nhảy thẳng sang '杜克故事始于巴萨克地区') | `array_mismatch` | Thiếu hoàn toàn đoạn dẫn mở đầu ở blocks[4] của bản vi, khiến mảng blocks chỉ còn 26 phần tử thay vì 27. **→ Gợi ý:** Bổ sung bản dịch tiếng Trung cho đoạn mở đầu ở blocks[4]. |
| `en` | 🟡 MEDIUM | `blocks[20]` | Có chuyến, đoàn sang tận Campuchia, Lào. | On some trips, the troupe travels as far as Campuchia and Lào. | `untranslated_fragment` | Sót tên quốc gia tiếng Việt 'Campuchia' và 'Lào' giữa câu tiếng Anh. **→ Gợi ý:** Sửa thành 'Cambodia and Laos'. |
| `es` | 🟡 MEDIUM | `headings[3], blocks[19], blocks[20], blocks[21], blocks[25]` | những đêm dù kê ở sân chùa / các chùa Khmer | en los patios de los chùa / los chùa jemeres / un chùa jemer | `untranslated_fragment` | Sót danh từ chung tiếng Việt 'chùa' giữa các câu tiếng Tây Ban Nha. **→ Gợi ý:** Dịch 'chùa' thành 'pagoda' hoặc 'templo' (vd: 'las pagodas jemeres'). |
