# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/theo-dau-nghe-ve-tranh-truyen-than-giua-long-ha-noi`

- **Route:** `/van-hoa/theo-dau-nghe-ve-tranh-truyen-than-giua-long-ha-noi`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/theo-dau-nghe-ve-tranh-truyen-than-giua-long-ha-noi
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__theo-dau-nghe-ve-tranh-truyen-than-giua-long-ha-noi.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/theo-dau-nghe-ve-tranh-truyen-than-giua-long-ha-noi | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/theo-dau-nghe-ve-tranh-truyen-than-giua-long-ha-noi | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/theo-dau-nghe-ve-tranh-truyen-than-giua-long-ha-noi | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/theo-dau-nghe-ve-tranh-truyen-than-giua-long-ha-noi | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/theo-dau-nghe-ve-tranh-truyen-than-giua-long-ha-noi | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/theo-dau-nghe-ve-tranh-truyen-than-giua-long-ha-noi | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/theo-dau-nghe-ve-tranh-truyen-than-giua-long-ha-noi | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `blocks` | Nghệ nhân Nguyễn Bảo Nguyên luôn trăn trở cho lớp kế cận của nghề. Ảnh: Internet | (Thiếu phần tử blocks[18], mảng có 25 phần tử so với 26 của vi) | `array_length_mismatch` | Bản tiếng Anh bỏ sót hoàn toàn chú thích ảnh ở blocks[18] của bản tiếng Việt. | Bổ sung bản dịch cho blocks[18]: 'Artisan Nguyen Bao Nguyen is always concerned about the next generation of the craft. Photo: Internet'. |
| `en` | 🟡 MEDIUM | `headings[6..8], blocks[22..24]` | Từ mái đình đến tình làng... / Quan niệm về “An cư lạc nghiệp” / Mùa nào thức nấy... | Từ mái đình đến tình làng ở miền quê Bắc Bộ / Quan niệm về “An cư lạc nghiệp” / Mùa nào thức nấy... | `untranslated_text` | 3 tiêu đề bài viết liên quan ở cuối bài không được dịch sang tiếng Anh. | Dịch 3 tiêu đề bài viết liên quan sang tiếng Anh. |
| `ja` | 🟡 MEDIUM | `blocks` | Nghệ nhân Nguyễn Bảo Nguyên luôn trăn trở cho lớp kế cận của nghề. Ảnh: Internet | (Thiếu phần tử blocks[18], mảng có 25 phần tử so với 26 của vi) | `array_length_mismatch` | Bản tiếng Nhật bỏ sót hoàn toàn chú thích ảnh ở blocks[18] của bản tiếng Việt. | Bổ sung bản dịch tiếng Nhật cho chú thích ảnh ở blocks[18]. |
| `ja` | 🟡 MEDIUM | `blocks[7], blocks[9], blocks[10], blocks[17], blocks[18]` | phố Hàng Ngang, Hàng Đào và Hàng Đường / nghệ nhân Nguyễn Bảo Nguyên | Hàng Ngang通り / 47 Hàng Ngang / 職人Nguyễn Bảo Nguyên | `mixed_script_untranslated` | Để nguyên tên phố và tên nghệ nhân tiếng Việt có dấu xen giữa câu tiếng Nhật. | Phiên âm katakana (vd: ハンガン通り, グエン・バオ・グエン) để đồng nhất văn bản tiếng Nhật. |
| `ja` | 🟡 MEDIUM | `headings[6..8], blocks[22..24]` | Từ mái đình đến tình làng... / Quan niệm về “An cư lạc nghiệp” / Mùa nào thức nấy... | Từ mái đình đến tình làng ở miền quê Bắc Bộ / Quan niệm về “An cư lạc nghiệp” / Mùa nào thức nấy... | `untranslated_text` | 3 tiêu đề bài viết liên quan ở cuối bài không được dịch sang tiếng Nhật. | Dịch 3 tiêu đề bài viết liên quan sang tiếng Nhật. |
| `ko` | 🟡 MEDIUM | `blocks` | Nghệ nhân Nguyễn Bảo Nguyên luôn trăn trở cho lớp kế cận của nghề. Ảnh: Internet | (Thiếu phần tử blocks[18], mảng có 25 phần tử so với 26 của vi) | `array_length_mismatch` | Bản tiếng Hàn bỏ sót hoàn toàn chú thích ảnh ở blocks[18] của bản tiếng Việt. | Bổ sung bản dịch tiếng Hàn cho chú thích ảnh ở blocks[18]. |
| `ko` | 🟡 MEDIUM | `blocks[7], blocks[10], blocks[17], blocks[18]` | phố Hàng Ngang, Hàng Đào... / Hà Nội / Nguyễn Bảo Nguyên | 47 Hàng Ngang(Hà Nội) / Hà Nội, Hoàn Kiếm군, Hàng Ngang 거리에 있다 | `mixed_script_untranslated` | Giữ nguyên chữ Latin tiếng Việt có dấu (Hàng Ngang, Hà Nội, Hoàn Kiếm, Nguyễn Bảo Nguyên) giữa câu tiếng Hàn. | Phiên âm Hangul (vd: 항응앙, 하노이, 호안끼엠, 응우옌 바오 응우옌). |
| `ko` | 🟡 MEDIUM | `headings[6..8], blocks[22..24]` | Từ mái đình đến tình làng... / Quan niệm về “An cư lạc nghiệp” / Mùa nào thức nấy... | Từ mái đình đến tình làng ở miền quê Bắc Bộ / Quan niệm về “An cư lạc nghiệp” / Mùa nào thức nấy... | `untranslated_text` | 3 tiêu đề bài viết liên quan ở cuối bài không được dịch sang tiếng Hàn. | Dịch 3 tiêu đề bài viết liên quan sang tiếng Hàn. |
| `zh` | 🟡 MEDIUM | `blocks` | Nghệ nhân Nguyễn Bảo Nguyên luôn trăn trở cho lớp kế cận của nghề. Ảnh: Internet | (Thiếu phần tử blocks[18], mảng có 25 phần tử so với 26 của vi) | `array_length_mismatch` | Bản tiếng Trung bỏ sót hoàn toàn chú thích ảnh ở blocks[18] của bản tiếng Việt. | Bổ sung bản dịch tiếng Trung cho chú thích ảnh ở blocks[18]. |
| `zh` | 🟡 MEDIUM | `blocks[7], blocks[9], blocks[10], blocks[17], blocks[18]` | phố Hàng Ngang, Hàng Đào và Hàng Đường / nghệ nhân Nguyễn Bảo Nguyên | Hàng Ngang街、Hàng Đào街和Hàng Đường街 / 艺人Nguyễn Bảo Nguyên | `mixed_script_untranslated` | Trộn tên phố và tên riêng tiếng Việt có dấu giữa câu tiếng Trung. | Dịch/phiên âm Hán Việt sang tiếng Trung (vd: 行横街, 行桃街, 行糖街, 阮保原). |
| `zh` | 🟡 MEDIUM | `headings[6..8], blocks[22..24]` | Từ mái đình đến tình làng... / Quan niệm về “An cư lạc nghiệp” / Mùa nào thức nấy... | Từ mái đình đến tình làng ở miền quê Bắc Bộ / Quan niệm về “An cư lạc nghiệp” / Mùa nào thức nấy... | `untranslated_text` | 3 tiêu đề bài viết liên quan ở cuối bài không được dịch sang tiếng Trung. | Dịch 3 tiêu đề bài viết liên quan sang tiếng Trung. |
