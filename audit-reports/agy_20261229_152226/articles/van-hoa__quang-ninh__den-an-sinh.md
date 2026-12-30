# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/quang-ninh/den-an-sinh`

- **Route:** `/van-hoa/quang-ninh/den-an-sinh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/quang-ninh/den-an-sinh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__quang-ninh__den-an-sinh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/quang-ninh/den-an-sinh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/quang-ninh/den-an-sinh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/quang-ninh/den-an-sinh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/quang-ninh/den-an-sinh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/quang-ninh/den-an-sinh | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/quang-ninh/den-an-sinh | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/quang-ninh/den-an-sinh | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `headings[9], blocks[18]` | Thái miếu nhà Trần | Thái miếu nhà Trần | `untranslated_text` | Cụm từ 'Thái miếu nhà Trần' bị để nguyên tiếng Việt trong bản tiếng Anh. | Thai Mieu (Ancestral Temple of the Tran Dynasty) |
| `ja` | 🟡 MEDIUM | `headings[7..9], blocks[16..18]` | Chùa Trung Tiết / Chùa Quỳnh Lâm / Thái miếu nhà Trần | Trung Tiết寺 / Quỳnh Lâm寺 / Thái miếu nhà Trần | `mixed_script` | Sót tên tiếng Việt có dấu ghép với chữ Hán ('Trung Tiết寺', 'Quỳnh Lâm寺') và để nguyên 'Thái miếu nhà Trần'. | チュンティエット寺 / クインラム寺 / 陳朝太廟 |
| `ko` | 🟡 MEDIUM | `headings[7..9], blocks[16..18]` | Chùa Trung Tiết / Chùa Quỳnh Lâm / Thái miếu nhà Trần | Trung Tiết 사찰 / Quỳnh Lâm 사찰 / Thái miếu nhà Trần | `mixed_script` | Sót tên tiếng Việt có dấu trong mục Địa điểm gần đây ('Trung Tiết 사찰', 'Quỳnh Lâm 사찰', 'Thái miếu nhà Trần'). | 쭝띠엣 사찰 / 꾸인럼 사찰 / 쩐 왕조 태묘 |
| `zh` | 🟡 MEDIUM | `headings[7..9], blocks[16..18]` | Chùa Trung Tiết / Chùa Quỳnh Lâm / Thái miếu nhà Trần | Trung Tiết寺 / Quỳnh Lâm寺 / Thái miếu nhà Trần | `mixed_script` | Sót tên tiếng Việt có dấu ghép với chữ Hán ('Trung Tiết寺', 'Quỳnh Lâm寺') và để nguyên 'Thái miếu nhà Trần'. | 忠节寺 / 琼林寺 / 陈朝太庙 |
| `de` | 🔵 LOW | `headings[9], blocks[18]` | Thái miếu nhà Trần | Thái miếu nhà Trần | `untranslated_text` | Cụm từ 'Thái miếu nhà Trần' chưa được dịch sang tiếng Đức. | Ahnentempel der Trần-Dynastie (Thái Miếu) |
| `es` | 🔵 LOW | `headings[9], blocks[18]` | Thái miếu nhà Trần | Thái miếu nhà Trần | `untranslated_text` | Cụm từ 'Thái miếu nhà Trần' chưa được dịch sang tiếng Tây Ban Nha. | Templo Ancestral de la dinastía Trần (Thái Miếu) |
| `fr` | 🔵 LOW | `headings[9], blocks[18]` | Thái miếu nhà Trần | Thái miếu nhà Trần | `untranslated_text` | Cụm từ 'Thái miếu nhà Trần' chưa được dịch sang tiếng Pháp. | Temple ancestral de la dynastie Trần (Thái Miếu) |
