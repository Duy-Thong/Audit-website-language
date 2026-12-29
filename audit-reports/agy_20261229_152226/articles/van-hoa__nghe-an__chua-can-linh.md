# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/nghe-an/chua-can-linh`

- **Route:** `/van-hoa/nghe-an/chua-can-linh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/nghe-an/chua-can-linh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__nghe-an__chua-can-linh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/chua-can-linh | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/nghe-an/chua-can-linh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/nghe-an/chua-can-linh | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/nghe-an/chua-can-linh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/chua-can-linh | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/nghe-an/chua-can-linh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/nghe-an/chua-can-linh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[5]` | tọa lạc tại phường Thành Vinh, tỉnh Nghệ An | 응에안성 타인빈坊에 위치해 있습니다. | `mixed_script` | Lẫn chữ Hán '坊' trực tiếp vào giữa câu tiếng Hàn. | 응에안성 타인빈동(방)에 위치해 있습니다. |
| `en` | 🟡 MEDIUM | `blocks[15]` | trong thời kỳ Xô viết Nghệ Tĩnh | during the Xô viết Nghệ Tĩnh period | `untranslated_fragment` | Cụm từ 'Xô viết Nghệ Tĩnh' bị sót nguyên tiếng Việt chưa dịch sang tiếng Anh. | during the Nghe Tinh Soviets period |
| `ja` | 🟡 MEDIUM | `headings[8..10], blocks[18..20]` | Bảo tàng Nghệ An, Đền Hồng Sơn, Chùa Diệc | Nghệ An博物館, Hồng Sơn祠, Diệc寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán/Nhật ở các địa danh gần đây. | ゲアン博物館, ホンソン祠, ディエック寺 |
| `ko` | 🟡 MEDIUM | `blocks[5], blocks[8]` | dân gian quen gọi là Chùa Sư Nữ | 민간에서 흔히 스님니 사원(Chùa Sư Nữ)으로 불리며 | `mistranslation` | 'Chùa Sư Nữ' bị dịch sai/lủng củng thành '스님니 사원' thay vì '비구니 사원'. | 비구니 사원(Chùa Sư Nữ) |
| `ko` | 🟡 MEDIUM | `headings[8..10], blocks[18..20]` | Bảo tàng Nghệ An, Đền Hồng Sơn, Chùa Diệc | Nghệ An 박물관, Hồng Sơn 사당, Diệc 사찰 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hangul ở các địa danh gần đây. | 응에안 박물관, 홍선 사당, 디엑 사찰 |
| `zh` | 🟡 MEDIUM | `headings[8..10], blocks[18..20]` | Bảo tàng Nghệ An, Đền Hồng Sơn, Chùa Diệc | Nghệ An博物馆, Hồng Sơn庙, Diệc寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán ở các địa danh gần đây. | 乂安博物馆, 鸿山庙, 掖寺 |
| `en` | 🔵 LOW | `blocks[15]` | khu vực trận địa pháo | a artillery battlefield area | `grammar` | Sai mạo từ 'a' trước nguyên âm 'artillery'. | an artillery position area |
