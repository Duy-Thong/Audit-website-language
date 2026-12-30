# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/son-la/linh-son-thuy-tu`

- **Route:** `/van-hoa/son-la/linh-son-thuy-tu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/son-la/linh-son-thuy-tu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__son-la__linh-son-thuy-tu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/son-la/linh-son-thuy-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/son-la/linh-son-thuy-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/son-la/linh-son-thuy-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/son-la/linh-son-thuy-tu | 🟡 MEDIUM | 4 | 0 | 4 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/son-la/linh-son-thuy-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/son-la/linh-son-thuy-tu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/son-la/linh-son-thuy-tu | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `headings[3], blocks[5], blocks[6], blocks[7]` | ngôi miếu | kleine Pagode / alte Pagode | `cultural_term` | Dịch sai thuật ngữ 'ngôi miếu' (thờ thần sông, thần núi) thành 'Pagode' (chùa Phật giáo). | kleiner Schrein / alter Schrein |
| `zh` | 🟡 MEDIUM | `blocks[10]` | Nghi lễ Gội đầu Lúng Ta | Lúng Ta洗头仪式 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu (Lúng Ta) với chữ Hán trong câu tiếng Trung. | “隆塔”洗头仪式 |
| `zh` | 🟡 MEDIUM | `blocks[5]` | Linh Sơn Thủy Từ nằm trên đồi Pú Nghịu, thuộc xã Quỳnh Nhai, tỉnh Sơn La, trong Khu du lịch văn hóa tâm linh Quỳnh Nhai | 灵山水祠坐落在山罗省琼崖社的Pú Nghịu山丘上，位于琼崖文化旅游心灵区内，置身于山罗水电站库区的空间之中。该祠祭祀河神、山神以及因建村守土之功而受社区尊崇的各种力量。灵山水祠的前身是十七世纪以前在芒谦村建立的一座小庙。 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: Nghịu山丘上，位于琼崖文化旅游心灵区内，置身于山罗水电站库区的空间之中。该祠祭祀河神、山神以及因建村守土之功而受社区尊崇的各种力量。灵山水祠的前身是十七世纪以前在芒谦村建立的一座小庙。 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `zh` | 🟡 MEDIUM | `blocks[6]` | Từ ngôi miếu bên dòng nước đến Linh Sơn Thủy Từ trên đồi Pú Nghịu | 从水边小庙到Pú Nghịu山丘上的灵山水祠 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: Nghịu山丘上的灵山水祠 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `zh` | 🟡 MEDIUM | `headings[3], blocks[5], blocks[6]` | đồi Pú Nghịu | Pú Nghịu山丘 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu (Pú Nghịu) với chữ Hán (山丘) trong câu tiếng Trung. | 布议乌山丘 |
