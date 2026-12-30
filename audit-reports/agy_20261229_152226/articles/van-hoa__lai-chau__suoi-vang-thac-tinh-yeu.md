# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lai-chau/suoi-vang-thac-tinh-yeu`

- **Route:** `/van-hoa/lai-chau/suoi-vang-thac-tinh-yeu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lai-chau/suoi-vang-thac-tinh-yeu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lai-chau__suoi-vang-thac-tinh-yeu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lai-chau/suoi-vang-thac-tinh-yeu | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lai-chau/suoi-vang-thac-tinh-yeu | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lai-chau/suoi-vang-thac-tinh-yeu | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lai-chau/suoi-vang-thac-tinh-yeu | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lai-chau/suoi-vang-thac-tinh-yeu | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lai-chau/suoi-vang-thac-tinh-yeu | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lai-chau/suoi-vang-thac-tinh-yeu | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[5]` | thuộc phường Sa Pa, tỉnh Lào Cai | 라이쩌우성 사파시에 속한 | `wrong_name` | Dịch sai tên tỉnh 'tỉnh Lào Cai' thành '라이쩌우성' (tỉnh Lai Châu). | 라오까이성 사파방에 속한 |
| `zh` | 🟡 MEDIUM | `blocks[12]` | Giữa cung đường Sa Pa – Ô Quy Hồ, Suối Vàng – Thác Tình Yêu mang đến một trải nghiệm khác với những điểm tham quan đô th | 在沙巴 – Ô Quy Hồ路段之间，金溪 – 爱情瀑布提供了与城市景点不同的体验：缓慢步行，聆听林间水声，感受黄连的原始之美。 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: Hồ路段之间，金溪 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `zh` | 🟡 MEDIUM | `blocks[5]` | Suối Vàng – Thác Tình Yêu nằm tại khu vực Trạm Tôn – Núi Xẻ, thuộc phường Sa Pa, tỉnh Lào Cai, trong phạm vi quản lý của | 金溪 – 爱情瀑布位于老街省沙巴坊的Trạm Tôn – Núi Xẻ区域，属于黄连国家公园管理范围。该旅游景点距沙巴中心约14公里，沿4D国道往莱州方向，距Ô Quy Hồ山口顶端约3公里。这是一条著名的生态游览路线，带领游客沿着金溪穿过 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: 爱情瀑布位于老街省沙巴坊的Trạm, Xẻ区域，属于黄连国家公园管理范围。该旅游景点距沙巴中心约14公里，沿4D国道往莱州方向，距Ô, Hồ山口顶端约3公里。这是一条著名的生态游览路线，带领游客沿着金溪穿过原始森林，抵达爱情瀑布脚下。 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `zh` | 🟡 MEDIUM | `blocks[7]` | Hành trình bắt đầu từ khu vực Trạm Tôn với cung đường đi bộ xuyên rừng. Hai bên là cây cổ thụ, thảm thực vật xanh tốt, v | 旅程从Trạm Tôn区域开始，沿着穿越森林的步行路线。两侧是古树、茂密的植被、岩壁和小桥。沿途，金溪穿过岩石，在宁静的山林空间中发出独特的潺潺水声。溪流发源于番西邦高山区，流经黄连国家公园的森林生态系统。 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: 旅程从Trạm | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
