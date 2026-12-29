# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/nghe-an/chua-duc-hau`

- **Route:** `/van-hoa/nghe-an/chua-duc-hau`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/nghe-an/chua-duc-hau
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__nghe-an__chua-duc-hau.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/chua-duc-hau | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/nghe-an/chua-duc-hau | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/nghe-an/chua-duc-hau | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/nghe-an/chua-duc-hau | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/chua-duc-hau | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/nghe-an/chua-duc-hau | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/nghe-an/chua-duc-hau | 🟡 MEDIUM | 3 | 0 | 2 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟡 MEDIUM | `blocks[11]` | Chính điện... lầu khánh... thất chuyên tu | Chính điện... torre de khánh... thất chuyên tu | `untranslated_fragment` | Sót các từ tiếng Việt 'Chính điện' và 'thất chuyên tu' trong câu tiếng Tây Ban Nha. | salón principal... torre del khánh... celdas de práctica intensiva |
| `es` | 🟡 MEDIUM | `blocks[8]` | thờ Đức Tam Bảo, Phật Thích Ca, Phật Bà Quan Thế Âm, Thánh Mẫu Liễu Hạnh | se venera Đức Tam Bảo, Buda Thích Ca, Buda Quan Thế Âm... Thánh Mẫu Liễu Hạnh | `untranslated_fragment` | Sót nhiều thuật ngữ tôn giáo tiếng Việt ('Đức Tam Bảo', 'Thích Ca', 'Quan Thế Âm', 'Thánh Mẫu') chưa dịch. | las Tres Joyas, Buda Sakyamuni, Bodhisattva Avalokiteshvara, la Santa Madre Liễu Hạnh |
| `ja` | 🟡 MEDIUM | `headings[9,11], blocks[19,21]` | Chùa Hưng Khánh, Chùa Cần Linh | Hưng Khánh寺, Cần Linh寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Nhật/Hán ở mục địa điểm gần đây. | フンカイン寺, カンリン寺 |
| `ko` | 🟡 MEDIUM | `headings[9,11], blocks[19,21]` | Chùa Hưng Khánh, Chùa Cần Linh | Hưng Khánh 사찰, Cần Linh 사찰 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hangul ở mục địa điểm gần đây. | 흥카인 사원, 껀린 사원 |
| `zh` | 🟡 MEDIUM | `blocks[5]` | tọa lạc tại khối Nghi Đức, phường Vinh Phú, tỉnh Nghệ An | 坐落于 乂安省荣富坊 Nghi Đức 街区 | `untranslated_fragment` | Để sót tên địa danh tiếng Việt có dấu 'Nghi Đức' trong câu tiếng Trung. | 坐落于乂安省荣富坊宜德街区 |
| `zh` | 🟡 MEDIUM | `headings[9,11], blocks[19,21]` | Chùa Hưng Khánh, Chùa Cần Linh | Hưng Khánh寺, Cần Linh寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán ở mục địa điểm gần đây. | 兴庆寺, 芹灵寺 |
| `en` | 🔵 LOW | `blocks[12]` | mái ngói mũi hài, “lưỡng long chầu nguyệt” | the "mũi hài" tile roof and "lưỡng long chầu nguyệt" | `untranslated_fragment` | Sót thuật ngữ kiến trúc tiếng Việt trong ngoặc kép mà không có giải thích tiếng Anh. | the "mũi hài" (shoe-tip) tile roof and "two dragons flanking the moon" motif |
| `es` | 🔵 LOW | `blocks[12]` | “lưỡng long chầu nguyệt” | "lưỡng long chầu nguyệt" | `untranslated_fragment` | Sót cụm thuật ngữ kiến trúc tiếng Việt không được dịch hay chú thích. | "dos dragones adorando la luna" |
