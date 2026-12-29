# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lam-dong/cung-nam-phuong-hoang-hau`

- **Route:** `/van-hoa/lam-dong/cung-nam-phuong-hoang-hau`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lam-dong/cung-nam-phuong-hoang-hau
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lam-dong__cung-nam-phuong-hoang-hau.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lam-dong/cung-nam-phuong-hoang-hau | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lam-dong/cung-nam-phuong-hoang-hau | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lam-dong/cung-nam-phuong-hoang-hau | 🔵 LOW | 1 | 0 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lam-dong/cung-nam-phuong-hoang-hau | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lam-dong/cung-nam-phuong-hoang-hau | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lam-dong/cung-nam-phuong-hoang-hau | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lam-dong/cung-nam-phuong-hoang-hau | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `blocks[7]` | cầu thang gỗ, cửa vòm, ô kính màu | wie die Holztreppe, die Bogenfenster, die farbigen Glasscheiben | `mistranslation` | 'Cửa vòm' (cửa đi hình vòm) bị dịch thành 'Bogenfenster' (cửa sổ hình vòm). | wie die Holztreppe, die Bogentüren, die farbigen Glasscheiben |
| `fr` | 🟡 MEDIUM | `description` | Ẩn mình giữa đồi thông xanh mát, Cung Nam Phương Hoàng hậu lưu giữ... | Nichée au milieu des collines de pins verdoyantes, le Palais de l'Impératrice Nam Phương conserve... | `grammar_error` | Sai giống tính từ: 'le Palais' là giống đực nhưng phân từ 'Nichée' lại chia giống cái. | Niché au milieu des collines de pins verdoyantes, le Palais de l'Impératrice Nam Phương conserve... |
| `ko` | 🔵 LOW | `blocks[5]` | con gái ông là Nguyễn Hữu Thị Lan kết hôn với vua Bảo Đại | 그의 딸 응우옌 흐우 티 란가 바오 다이 황제와 결혼하여 | `grammar_error` | Sai tiểu từ chủ ngữ tiếng Hàn: '란' kết thúc bằng phụ âm nên phải dùng '이' (란이), không phải '가' (란가). | 그의 딸 응우옌 흐우 티 란이 바오 다이 황제와 결혼하여 |
