# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/quang-ninh/thai-mieu-nha-tran`

- **Route:** `/van-hoa/quang-ninh/thai-mieu-nha-tran`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/quang-ninh/thai-mieu-nha-tran
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__quang-ninh__thai-mieu-nha-tran.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/quang-ninh/thai-mieu-nha-tran | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/quang-ninh/thai-mieu-nha-tran | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/quang-ninh/thai-mieu-nha-tran | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/quang-ninh/thai-mieu-nha-tran | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/quang-ninh/thai-mieu-nha-tran | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/quang-ninh/thai-mieu-nha-tran | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/quang-ninh/thai-mieu-nha-tran | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[7]` | vua Trần Thái Tông ban vùng Ngũ Yên cho Trần Liễu | 陳太宗皇帝はグエン五県を陳柳に | `wrong_place_name` | Dịch sai địa danh 'vùng Ngũ Yên' thành 'グエン五県' (ngũ huyện Nguyên). | 陳太宗皇帝はグエン（Ngũ Yên）地域を陳柳に |
| `ja` | 🟡 MEDIUM | `headings[7..9], blocks[16..18]` | Chùa Trung Tiết / Đền An Sinh / Chùa Quỳnh Lâm | Trung Tiết寺 / An Sinh祠 / Quỳnh Lâm寺 | `mixed_script_nearby_place` | Trộn chữ Latin tiếng Việt có dấu với Hán tự trong mục Địa điểm gần đây. | チュンティエット寺 / アンシン祠 / クインラム寺 |
| `ko` | 🟡 MEDIUM | `blocks[7]` | An Sinh Vương xây dựng phủ đệ | 안신왕은 부저와 티엔미에우를 세워 | `mistranslation` | Phiên âm máy móc 'phủ đệ' thành '부저' khiến người đọc tiếng Hàn không hiểu nghĩa. | 안신왕은 저택과 티엔미에우를 세워 |
| `ko` | 🟡 MEDIUM | `headings[7..9], blocks[16..18]` | Chùa Trung Tiết / Đền An Sinh / Chùa Quỳnh Lâm | Trung Tiết 사찰 / An Sinh 사당 / Quỳnh Lâm 사찰 | `mixed_script_nearby_place` | Trộn chữ Latin tiếng Việt có dấu với tiếng Hàn trong mục Địa điểm gần đây. | 쭝띠엣 사찰 / 안신 사당 / 꾸인럼 사찰 |
| `zh` | 🟡 MEDIUM | `headings[7..9], blocks[16..18]` | Chùa Trung Tiết / Đền An Sinh / Chùa Quỳnh Lâm | Trung Tiết寺 / An Sinh庙 / Quỳnh Lâm寺 | `mixed_script_nearby_place` | Trộn chữ Latin tiếng Việt có dấu với chữ Hán trong mục Địa điểm gần đây. | 忠节寺 / 安生庙 / 琼林寺 |
| `de` | 🔵 LOW | `headings[7..9], blocks[16..18]` | Chùa Trung Tiết / Đền An Sinh / Chùa Quỳnh Lâm | Chùa Trung Tiết / Đền An Sinh / Chùa Quỳnh Lâm | `untranslated_nearby_place` | Các danh từ loại hình di tích (Chùa, Đền) trong Địa điểm gần đây chưa được dịch sang tiếng Đức. | Pagode Trung Tiết / Tempel An Sinh / Pagode Quỳnh Lâm |
| `es` | 🔵 LOW | `headings[7..9], blocks[16..18]` | Chùa Trung Tiết / Đền An Sinh / Chùa Quỳnh Lâm | Chùa Trung Tiết / Đền An Sinh / Chùa Quỳnh Lâm | `untranslated_nearby_place` | Các danh từ loại hình di tích (Chùa, Đền) trong Địa điểm gần đây chưa được dịch sang tiếng Tây Ban Nha. | Pagoda Trung Tiết / Templo An Sinh / Pagoda Quỳnh Lâm |
| `fr` | 🔵 LOW | `headings[7..9], blocks[16..18]` | Chùa Trung Tiết / Đền An Sinh / Chùa Quỳnh Lâm | Chùa Trung Tiết / Đền An Sinh / Chùa Quỳnh Lâm | `untranslated_nearby_place` | Các danh từ loại hình di tích (Chùa, Đền) trong Địa điểm gần đây chưa được dịch sang tiếng Pháp. | Pagode Trung Tiết / Temple An Sinh / Pagode Quỳnh Lâm |
