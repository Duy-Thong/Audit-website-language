# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/phu-tho/den-ngu-doi`

- **Route:** `/van-hoa/phu-tho/den-ngu-doi`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/phu-tho/den-ngu-doi
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__phu-tho__den-ngu-doi.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/den-ngu-doi | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/phu-tho/den-ngu-doi | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/phu-tho/den-ngu-doi | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/phu-tho/den-ngu-doi | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/den-ngu-doi | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/phu-tho/den-ngu-doi | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/phu-tho/den-ngu-doi | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟠 HIGH | `headings, blocks` | headings (12), blocks (22): Thành cổ Sơn Tây, Đình Tây Đằng, Làng cổ Đường Lâm, Chùa Chu Quyến, Chùa Tây Phương | headings (7), blocks (17): chỉ còn Đền Bắc Cung, Đình Thổ Tang, Đền Tam Giang Bạch Hạc | `array_length_mismatch` | Lệch số phần tử (headings 7 vs 12; blocks 17 vs 22) do thiếu 5 địa điểm gần đây: Thành cổ Sơn Tây, Đình Tây Đằng, Làng cổ Đường Lâm, Chùa Chu Quyến, Chùa Tây Phương. | Bổ sung đầy đủ và dịch 5 địa điểm gần đây bị thiếu trong headings và blocks. |
| `ko` | 🟠 HIGH | `blocks[10]` | những lá cờ Tổ quốc, cờ thần, cờ hội | 태극기, 신기(神旗), 축제 깃발 | `mistranslation` | 'cờ Tổ quốc' (quốc kỳ Việt Nam) bị dịch sai nghiêm trọng thành '태극기' (Thái Cực Kỳ - quốc kỳ Hàn Quốc). | 국기, 신기(神旗), 축제 깃발 |
| `de` | 🟡 MEDIUM | `blocks[8]` | tế đốn | Tế đốn (Ritual des Baumstumpfes) | `mistranslation` | Chú thích sai nghĩa 'tế đốn' thành 'Ritual des Baumstumpfes' (nghi lễ gốc cây/khúc gỗ). | Tế đốn |
| `ja` | 🟡 MEDIUM | `headings[8..10], blocks[18..20]` | Đền Bắc Cung / Đình Thổ Tang / Đền Tam Giang Bạch Hạc | Bắc Cung祠 / Thổ Tang亭 / Tam Giang Bạch Hạc祠 | `mixed_script` | Tên địa điểm gần đây trộn tiếng Việt có dấu với Hán tự tiếng Nhật. | バック・クン祠 / トー・タン亭 / 三江白鶴神社 |
| `ko` | 🟡 MEDIUM | `description, blocks[4,5,10]` | đỉnh non Tản / núi Tản | 땀산 | `wrong_proper_name` | Núi Tản (Tản Viên) bị phiên âm sai thành '땀산' (Tam Sơn), đúng phải là '딴산'. | 딴산 |
| `ko` | 🟡 MEDIUM | `headings[8..10], blocks[18..20]` | Đền Bắc Cung / Đình Thổ Tang / Đền Tam Giang Bạch Hạc | Bắc Cung 사당 / Thổ Tang 정자 / Tam Giang Bạch Hạc 사당 | `mixed_script` | Tên địa điểm gần đây trộn tiếng Việt có dấu với tiếng Hàn. | 박궁 사당 / 토탕 정자 / 땀장 백학 사원 |
| `zh` | 🟡 MEDIUM | `headings[8..10], blocks[18..20]` | Đền Bắc Cung / Đình Thổ Tang / Đền Tam Giang Bạch Hạc | Bắc Cung庙 / Thổ Tang古亭 / Tam Giang Bạch Hạc庙 | `mixed_script` | Tên địa điểm gần đây trộn tiếng Việt có dấu với chữ Hán. | 北宫祠 / 土塘古亭 / 三江白鹤庙 |
