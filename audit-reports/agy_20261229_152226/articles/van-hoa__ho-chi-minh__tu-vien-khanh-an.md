# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ho-chi-minh/tu-vien-khanh-an`

- **Route:** `/van-hoa/ho-chi-minh/tu-vien-khanh-an`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ho-chi-minh/tu-vien-khanh-an
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ho-chi-minh__tu-vien-khanh-an.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/tu-vien-khanh-an | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ho-chi-minh/tu-vien-khanh-an | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ho-chi-minh/tu-vien-khanh-an | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ho-chi-minh/tu-vien-khanh-an | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/tu-vien-khanh-an | 🔵 LOW | 2 | 0 | 0 | 2 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ho-chi-minh/tu-vien-khanh-an | 🔵 LOW | 2 | 0 | 0 | 2 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ho-chi-minh/tu-vien-khanh-an | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[5]` | tọa lạc tại 1055/3D Võ Thị Thừa, phường An Phú Đông, thành phố Hồ Chí Minh | 호치민시 안푸동坊 보티트어 1055/3D에 자리 잡고 있으며 | `mixed_script` | Trộn chữ Hán '坊' vào giữa câu tiếng Hàn ('안푸동坊'). | 호치민시 안푸동 보티트어 1055/3D에 자리 잡고 있으며 |
| `zh` | 🟡 MEDIUM | `blocks[7]` | chùa nằm giữa khu vực đồng ruộng, ao hồ và hai làng An Lộc Đông, Hanh Phú | 寺庙位于稻田、湖泊之间，地处安禄东和Hanh Phú两个村落 | `leftover_vietnamese` | Tên làng 'Hanh Phú' bị bỏ sót bằng chữ Latin giữa câu tiếng Trung, không đồng nhất với '安禄东'. | 寺庙位于稻田、湖泊之间，地处安禄东和亨富（Hanh Phú）两个村落 |
| `de` | 🔵 LOW | `blocks[10]` | Chánh điện sử dụng nhiều vật liệu gỗ | Der Chánh điện verwendet zahlreiche Holzmaterialien | `leftover_vietnamese` | Sót danh từ chung tiếng Việt 'Chánh điện' giữa câu tiếng Đức. | Die Haupthalle verwendet zahlreiche Holzmaterialien |
| `de` | 🔵 LOW | `blocks[8]` | gồm nhiều không gian như Phật đường Tỉnh Thức, Pháp đường Chánh Niệm, Tăng đường, Khách đường, Lầu Ngắm Phật và Vườn Quan Âm. | dem Dharma-Saal Chánh Niệm, dem Tăng đường, dem Khách đường, dem Lầu Ngắm Phật und dem Vườn Quan Âm. | `leftover_vietnamese` | Giữ nguyên nhiều danh từ chung tiếng Việt (Tăng đường, Khách đường, Lầu Ngắm Phật, Vườn Quan Âm) trong câu tiếng Đức. | dem Dharma-Saal Chánh Niệm, der Mönchshalle, der Gästehalle, dem Buddha-Pavillon und dem Quan-Âm-Garten. |
| `fr` | 🔵 LOW | `blocks[10]` | Chánh điện sử dụng nhiều vật liệu gỗ | Le Chánh điện utilise de nombreux matériaux en bois | `leftover_vietnamese` | Sót danh từ chung tiếng Việt 'Chánh điện' giữa câu tiếng Pháp. | Le sanctuaire principal utilise de nombreux matériaux en bois |
| `fr` | 🔵 LOW | `blocks[8]` | gồm nhiều không gian như Phật đường Tỉnh Thức, Pháp đường Chánh Niệm, Tăng đường, Khách đường, Lầu Ngắm Phật và Vườn Quan Âm. | la salle de dharma Chánh Niệm, le Tăng đường, le Khách đường, la Lầu Ngắm Phật et le Vườn Quan Âm. | `leftover_vietnamese` | Giữ nguyên nhiều danh từ chung tiếng Việt (Tăng đường, Khách đường, Lầu Ngắm Phật, Vườn Quan Âm) trong câu tiếng Pháp. | la salle de dharma Chánh Niệm, le dortoir des moines, la salle des hôtes, le pavillon du Bouddha et le jardin de Quan Âm. |
