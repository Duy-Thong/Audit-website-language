# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/quang-ngai/chua-bao-linh`

- **Route:** `/van-hoa/quang-ngai/chua-bao-linh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/quang-ngai/chua-bao-linh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__quang-ngai__chua-bao-linh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/quang-ngai/chua-bao-linh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/quang-ngai/chua-bao-linh | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/quang-ngai/chua-bao-linh | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/quang-ngai/chua-bao-linh | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/quang-ngai/chua-bao-linh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/quang-ngai/chua-bao-linh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/quang-ngai/chua-bao-linh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[8]` | chùa ban đầu nằm trên khu đất khoảng 3 sào | 사원은 처음에 짱로의 한 불자가 헌납한 약 3사오(약 3,600㎡)의 땅에 있었습니다. | `factual_error` | Quy đổi sai đơn vị diện tích: 1 sào Trung Bộ là 500 m² (3 sào = 1.500 m²), Bắc Bộ là 360 m², không phải 3.600 m². | 사원은 처음에 짱로의 한 불자가 헌납한 약 3사오(약 1,500㎡)의 땅에 있었습니다. |
| `fr` | 🟡 MEDIUM | `description, headings[2..3], blocks[4..12]` | Chùa Bảo Linh là một trong những chốn tổ đình Phật giáo trang nghiêm... | Le pagode Bảo Linh est l'un des temples ancestraux bouddhiques les plus solennels... | `grammar_error` | Sai giống ngữ pháp xuyên suốt toàn bài: danh từ 'pagode' trong tiếng Pháp là giống cái (la pagode), không phải giống đực (le/du/au pagode). | Dùng 'La pagode' / 'de la pagode' / 'à la pagode' thay cho 'Le pagode' / 'du pagode' / 'au pagode'. |
| `ja` | 🟡 MEDIUM | `blocks[11]` | do Hòa thượng Như Lợi Huyền Đạt làm Đường đầu. | ニュー・ロイ・フエン・ダット和尚が頭領を務めました。 | `cultural_term_mistranslation` | 'Đường đầu' (Đường đầu Hòa thượng - 堂頭和尚 / 戒和尚 trong Phật giáo) bị dịch thành '頭領' (thủ lĩnh băng nhóm). | ニュー・ロイ・フエン・ダット和尚が戒和尚（堂頭）を務めました。 |
| `ja` | 🟡 MEDIUM | `headings[7], blocks[19]` | Chùa Long An | Long An寺 | `mixed_script` | Trộn chữ Latin ('Long An') với chữ Hán '寺' trong tiếng Nhật. | ロンアン寺 |
| `ja` | 🟡 MEDIUM | `headings[8], blocks[20]` | Chùa Phước Lộc | Phước Lộc寺 | `mixed_script` | Sót chữ Latin có dấu tiếng Việt ('Phước Lộc') ghép với chữ Hán '寺'. | フオックロック寺 |
| `ko` | 🟡 MEDIUM | `headings[7], blocks[19]` | Chùa Long An | Long An 사찰 | `mixed_script` | Trộn chữ Latin ('Long An') với tiếng Hàn '사찰'. | 롱안 사원 |
| `ko` | 🟡 MEDIUM | `headings[8], blocks[20]` | Chùa Phước Lộc | Phước Lộc 사찰 | `mixed_script` | Sót chữ Latin có dấu tiếng Việt ('Phước Lộc') ghép với tiếng Hàn '사찰'. | 프억록 사찰 |
| `zh` | 🟡 MEDIUM | `headings[7], blocks[19]` | Chùa Long An | Long An寺 | `mixed_script` | Trộn chữ Latin ('Long An') với chữ Hán '寺' trong tiếng Trung. | 隆安寺 |
| `zh` | 🟡 MEDIUM | `headings[8], blocks[20]` | Chùa Phước Lộc | Phước Lộc寺 | `mixed_script` | Sót chữ Latin có dấu tiếng Việt ('Phước Lộc') ghép với chữ Hán '寺'. | 福禄寺 |
