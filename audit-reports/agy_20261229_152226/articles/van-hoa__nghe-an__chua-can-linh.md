# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/nghe-an/chua-can-linh`

- **Route:** `/van-hoa/nghe-an/chua-can-linh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/nghe-an/chua-can-linh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__nghe-an__chua-can-linh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/chua-can-linh | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/nghe-an/chua-can-linh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/nghe-an/chua-can-linh | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/nghe-an/chua-can-linh | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/chua-can-linh | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/nghe-an/chua-can-linh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/nghe-an/chua-can-linh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[5]` | tọa lạc tại phường Thành Vinh, tỉnh Nghệ An | 응에안성 타인빈坊에 위치해 있습니다. | `mixed_script` | Lẫn chữ Hán '坊' trực tiếp vào giữa câu tiếng Hàn. | 응에안성 타인빈동(방)에 위치해 있습니다. |
| `en` | 🟡 MEDIUM | `blocks[15]` | trong thời kỳ Xô viết Nghệ Tĩnh | during the Xô viết Nghệ Tĩnh period | `untranslated_fragment` | Cụm từ 'Xô viết Nghệ Tĩnh' bị sót nguyên tiếng Việt chưa dịch sang tiếng Anh. | during the Nghe Tinh Soviets period |
| `ko` | 🟡 MEDIUM | `blocks[5], blocks[8]` | dân gian quen gọi là Chùa Sư Nữ | 민간에서 흔히 스님니 사원(Chùa Sư Nữ)으로 불리며 | `mistranslation` | 'Chùa Sư Nữ' bị dịch sai/lủng củng thành '스님니 사원' thay vì '비구니 사원'. | 비구니 사원(Chùa Sư Nữ) |
| `en` | 🔵 LOW | `blocks[15]` | khu vực trận địa pháo | a artillery battlefield area | `grammar` | Sai mạo từ 'a' trước nguyên âm 'artillery'. | an artillery position area |
