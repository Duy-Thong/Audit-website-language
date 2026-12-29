# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hung-yen/den-thien-hau`

- **Route:** `/van-hoa/hung-yen/den-thien-hau`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hung-yen/den-thien-hau
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hung-yen__den-thien-hau.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hung-yen/den-thien-hau | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hung-yen/den-thien-hau | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hung-yen/den-thien-hau | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hung-yen/den-thien-hau | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hung-yen/den-thien-hau | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hung-yen/den-thien-hau | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hung-yen/den-thien-hau | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `description` | phụng thờ Bà Lâm Tức Mặc (Thần Biển). | 바람직묵(림묵낭, 해신)을 모시고 있습니다. | `wrong_name` | Tên 'Bà Lâm Tức Mặc' bị dịch/phiên âm lỗi thành '바람직묵' ('바람' nghĩa là gió). | Sửa thành '임묵낭(림묵낭, 해신)' hoặc '임즉묵 여사(해신)'. |
| `ko` | 🟡 MEDIUM | `blocks[7]` | Trước cửa đền là đôi nghê đá hoa cương cổ kính | 사원 앞에는 고대 화강암 석조 네오가 삼관문 양쪽을 지키고 서 있으며 | `mistranslation` | 'nghê đá' bị phiên âm sai thành '네오' (Neo). | Dịch là '석조 응에(전설의 사자상)' hoặc '화강암 사자상'. |
| `es` | 🔵 LOW | `description` | phụng thờ Bà Lâm Tức Mặc (Thần Biển). | dedicado a Ba Lam Tuc Mac (la Diosa del Mar). | `untranslated_term` | Danh xưng 'Bà' bị để nguyên thành 'Ba' trước tên riêng trong câu tiếng Tây Ban Nha. | Dịch thành 'la Dama Lam Tuc Mac' hoặc 'la Señora Lam Tuc Mac'. |
