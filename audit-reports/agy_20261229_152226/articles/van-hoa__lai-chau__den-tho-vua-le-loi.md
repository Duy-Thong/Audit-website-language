# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lai-chau/den-tho-vua-le-loi`

- **Route:** `/van-hoa/lai-chau/den-tho-vua-le-loi`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lai-chau/den-tho-vua-le-loi
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lai-chau__den-tho-vua-le-loi.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lai-chau/den-tho-vua-le-loi | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lai-chau/den-tho-vua-le-loi | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lai-chau/den-tho-vua-le-loi | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lai-chau/den-tho-vua-le-loi | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lai-chau/den-tho-vua-le-loi | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lai-chau/den-tho-vua-le-loi | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lai-chau/den-tho-vua-le-loi | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks[10]` | sắc xanh và hoa ban càng tô điểm | schmücken Grün und Ban-Blüten (Flammenblüten) | `mistranslation` | Chú thích sai 'hoa ban' (Bauhinia) là 'Flammenblüten' (hoa phượng). | schmücken Grün und Ban-Blüten (Bauhinien) |
| `fr` | 🟠 HIGH | `blocks[10]` | sắc xanh và hoa ban càng tô điểm | la verdure et les fleurs de ban (flamboyant) embellissent | `mistranslation` | Chú thích sai 'hoa ban' (Bauhinia) là 'flamboyant' (hoa phượng). | la verdure et les fleurs de ban (bauhinia) embellissent |
| `en` | 🟡 MEDIUM | `blocks[10]` | với mái ngói, đầu đao cong | with tiled roofs, curved đao | `leftover_vietnamese` | Từ 'đao' (corner eaves) bị sót lại bằng tiếng Việt trong câu tiếng Anh. | with tiled roofs, curved corner eaves |
| `en` | 🟡 MEDIUM | `headings[8], blocks[15]` | Bảo tàng tỉnh Lai Châu | tỉnh Lai Châu Museum | `leftover_vietnamese` | Từ 'tỉnh' bị sót lại bằng tiếng Việt trong tên tiếng Anh. | Lai Chau Provincial Museum |
| `ja` | 🟡 MEDIUM | `headings[8], blocks[15]` | Bảo tàng tỉnh Lai Châu | tỉnh Lai Châu博物館 | `leftover_vietnamese` | Cụm 'tỉnh Lai Châu' bị sót lại bằng tiếng Việt trong tên tiếng Nhật. | ライチャウ省博物館 |
| `ko` | 🟡 MEDIUM | `headings[8], blocks[15]` | Bảo tàng tỉnh Lai Châu | tỉnh Lai Châu 박물관 | `leftover_vietnamese` | Cụm 'tỉnh Lai Châu' bị sót lại bằng tiếng Việt trong tên tiếng Hàn. | 라이쩌우성 박물관 |
| `zh` | 🟡 MEDIUM | `headings[8], blocks[15]` | Bảo tàng tỉnh Lai Châu | tỉnh Lai Châu博物馆 | `leftover_vietnamese` | Cụm 'tỉnh Lai Châu' bị sót lại bằng tiếng Việt trong tên tiếng Trung. | 莱州省博物馆 |
| `ko` | 🔵 LOW | `description, blocks[5], blocks[8]` | phường Đoàn Kết ... xã Lê Lợi | 도안껫坊 ... 레러이社 | `mixed_script` | Trộn chữ Hán '坊', '社' vào văn bản tiếng Hàn. | 도안껫동 ... 레러이사 |
