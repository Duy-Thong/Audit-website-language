# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ho-chi-minh/nha-tho-vinh-hoi`

- **Route:** `/van-hoa/ho-chi-minh/nha-tho-vinh-hoi`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ho-chi-minh/nha-tho-vinh-hoi
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ho-chi-minh__nha-tho-vinh-hoi.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/nha-tho-vinh-hoi | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ho-chi-minh/nha-tho-vinh-hoi | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ho-chi-minh/nha-tho-vinh-hoi | 🔵 LOW | 1 | 0 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ho-chi-minh/nha-tho-vinh-hoi | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/nha-tho-vinh-hoi | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ho-chi-minh/nha-tho-vinh-hoi | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ho-chi-minh/nha-tho-vinh-hoi | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟡 MEDIUM | `blocks[7]` | Sau một giai đoạn phải nhập sinh hoạt với họ Xóm Chiếu do điều kiện khó khăn | 在因条件困难而一度须并入椿栎堂区参与活动之后 | `wrong_proper_name` | Địa danh 'Xóm Chiếu' bị dịch sai thành '椿栎' (Xuân Lịch/Chūn Lì), không tương ứng với tên gốc. | 在因条件困难而一度须并入Xóm Chiếu堂区参与活动之后 |
| `en` | 🔵 LOW | `headings[7], blocks[14]` | Bảo tàng Mỹ thuật Thành phố Hồ Chí Minh | Mỹ thuật Thành phố Hồ Chí Minh Museum | `partial_translation` | Chỉ dịch 'Bảo tàng' sang 'Museum', phần 'Mỹ thuật Thành phố Hồ Chí Minh' bị giữ nguyên tiếng Việt. | Ho Chi Minh City Museum of Fine Arts |
| `ja` | 🔵 LOW | `headings[7], blocks[14]` | Bảo tàng Mỹ thuật Thành phố Hồ Chí Minh | Mỹ thuật Thành phố Hồ Chí Minh博物館 | `partial_translation` | Chỉ dịch 'Bảo tàng' sang '博物館', phần 'Mỹ thuật Thành phố Hồ Chí Minh' bị giữ nguyên tiếng Việt. | ホーチミン市美術館 |
| `ko` | 🔵 LOW | `headings[7], blocks[14]` | Bảo tàng Mỹ thuật Thành phố Hồ Chí Minh | Mỹ thuật Thành phố Hồ Chí Minh 박물관 | `partial_translation` | Chỉ dịch 'Bảo tàng' sang '박물관', phần 'Mỹ thuật Thành phố Hồ Chí Minh' bị giữ nguyên tiếng Việt. | 호찌민시 미술관 |
| `zh` | 🔵 LOW | `headings[7], blocks[14]` | Bảo tàng Mỹ thuật Thành phố Hồ Chí Minh | Mỹ thuật Thành phố Hồ Chí Minh博物馆 | `partial_translation` | Chỉ dịch 'Bảo tàng' sang '博物馆', phần 'Mỹ thuật Thành phố Hồ Chí Minh' bị giữ nguyên tiếng Việt. | 胡志明市美术博物馆 |
