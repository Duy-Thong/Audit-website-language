# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/quang-ninh/den-duc-ong-tran-quoc-nghien`

- **Route:** `/van-hoa/quang-ninh/den-duc-ong-tran-quoc-nghien`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/quang-ninh/den-duc-ong-tran-quoc-nghien
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__quang-ninh__den-duc-ong-tran-quoc-nghien.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/quang-ninh/den-duc-ong-tran-quoc-nghien | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/quang-ninh/den-duc-ong-tran-quoc-nghien | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/quang-ninh/den-duc-ong-tran-quoc-nghien | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/quang-ninh/den-duc-ong-tran-quoc-nghien | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/quang-ninh/den-duc-ong-tran-quoc-nghien | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/quang-ninh/den-duc-ong-tran-quoc-nghien | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/quang-ninh/den-duc-ong-tran-quoc-nghien | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `headings[14], blocks[23]` | Đình Yên Giang | 安兴亭 | `wrong_name` | Dịch sai địa danh 'Yên Giang' thành '安兴' (Yên Hưng). | 安江亭 |
| `es` | 🟡 MEDIUM | `blocks[9]` | ba gian bái đường và một gian hậu cung | tres salas bái đường y una sala hậu cung | `untranslated_text` | Sót từ tiếng Việt có dấu 'bái đường' và 'hậu cung' giữa câu tiếng Tây Ban Nha mà không có giải thích. | tres naves del salón ceremonial (bái đường) y una nave del santuario trasero (hậu cung) |
| `ja` | 🟡 MEDIUM | `headings[7..9], blocks[16..18]` | Chùa Bảo Hải Linh Thông / Nhà thờ Giáo xứ Hòn Gai / Bảo Tàng Quảng Ninh | Bảo Hải Linh Thông寺 / Giáo xứ Hòn Gai大聖堂 / Quảng Ninh博物館 | `mixed_script` | Sót tên tiếng Việt có dấu ghép với chữ Hán trong mục Địa điểm gần đây. | バオハイリントン寺 / ホンガイ教区教会 / クアンニン博物館 |
| `ko` | 🟡 MEDIUM | `blocks[5]` | phường Hồng Gai | 홍가이坊 | `mixed_script` | Trộn chữ Hán '坊' vào câu tiếng Hàn. | 홍가이방 (또는 홍가이동) |
| `ko` | 🟡 MEDIUM | `headings[7..9], blocks[16..18]` | Chùa Bảo Hải Linh Thông / Nhà thờ Giáo xứ Hòn Gai / Bảo Tàng Quảng Ninh | Bảo Hải Linh Thông 사찰 / Giáo xứ Hòn Gai 대성당 / Quảng Ninh 박물관 | `mixed_script` | Sót tên tiếng Việt có dấu trong mục Địa điểm gần đây. | 바오하이린통 사찰 / 혼가이 본당 성당 / 꽝닌 박물관 |
| `zh` | 🟡 MEDIUM | `headings[7..11], blocks[16..20]` | Chùa Bảo Hải Linh Thông / Nhà thờ Giáo xứ Hòn Gai / Bảo Tàng Quảng Ninh / Chùa Chanh | Bảo Hải Linh Thông寺 / Giáo xứ Hòn Gai大教堂 / Quảng Ninh博物馆 / Chanh寺 | `mixed_script` | Sót tên tiếng Việt có dấu và chữ Latin ghép với chữ Hán trong mục Địa điểm gần đây. | 宝海灵通寺 / 鸿基教区教堂 / 广宁博物馆 / 柠檬寺 |
