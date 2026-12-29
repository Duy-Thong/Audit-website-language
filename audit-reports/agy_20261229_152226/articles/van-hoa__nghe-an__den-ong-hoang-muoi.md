# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/nghe-an/den-ong-hoang-muoi`

- **Route:** `/van-hoa/nghe-an/den-ong-hoang-muoi`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/nghe-an/den-ong-hoang-muoi
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__nghe-an__den-ong-hoang-muoi.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/den-ong-hoang-muoi | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/nghe-an/den-ong-hoang-muoi | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/nghe-an/den-ong-hoang-muoi | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/nghe-an/den-ong-hoang-muoi | 🟠 HIGH | 2 | 1 | 0 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/den-ong-hoang-muoi | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/nghe-an/den-ong-hoang-muoi | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/nghe-an/den-ong-hoang-muoi | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `headings[8]` | Đền thờ Vua Quang Trung | thờ Vua Quang Trung Temple | `untranslated_fragment` | Sót cụm tiếng Việt 'thờ Vua Quang Trung' chưa dịch trong tên địa điểm gần đây (cũng lặp lại ở blocks[17]). | King Quang Trung Temple |
| `ja` | 🟠 HIGH | `blocks[13]` | Phía sau khu vực đền là không gian núi Dũng Quyết và quần thể Phượng Hoàng Trung Đô | 廟の背後にはズンクエット山とフン王中都の建造物群があり | `proper_noun_error` | Dịch sai tên địa danh lịch sử 'Phượng Hoàng Trung Đô' thành 'フン王中都' (Vua Hùng Trung Đô). | 廟の背後にはズンクエット山とフェニックス中都（フオン・ホアン・チュン・ドー）の建造物群があり |
| `ja` | 🟠 HIGH | `headings[8]` | Đền thờ Vua Quang Trung | thờ Vua Quang Trung祠 | `untranslated_fragment` | Sót cụm tiếng Việt 'thờ Vua Quang Trung' chưa dịch ghép với chữ '祠' (cũng lặp lại ở blocks[17]). | クアン・チュン王廟 |
| `ko` | 🟠 HIGH | `headings[8]` | Đền thờ Vua Quang Trung | thờ Vua Quang Trung 사당 | `untranslated_fragment` | Sót cụm tiếng Việt 'thờ Vua Quang Trung' chưa dịch ghép với '사당' (cũng lặp lại ở blocks[17]). | 꽝쭝 왕 사당 |
| `zh` | 🟠 HIGH | `headings[8]` | Đền thờ Vua Quang Trung | thờ Vua Quang Trung庙 | `untranslated_fragment` | Sót cụm tiếng Việt 'thờ Vua Quang Trung' chưa dịch ghép với chữ '庙' (cũng lặp lại ở blocks[17]). | 光中皇帝祠 |
| `fr` | 🔵 LOW | `blocks[10]` | tam quan, tắc môn, đài trung thiên, lầu cô, lầu cậu | le tam quan, le tắc môn, l'đài trung thiên, le lầu cô, le lầu cậu | `grammar_error` | Dùng mạo từ lược âm 'l'' trước phụ âm 'đ' trong 'l'đài trung thiên'. | le đài trung thiên |
| `zh` | 🔵 LOW | `description` | Đền Ông Hoàng Mười là di tích lịch sử - văn hóa tiêu biểu của Nghệ An nằm bên dòng Lam Giang. | 黄十爷庙是乂安省典型的歷史文化遺跡，位於藍江之畔。 | `script_inconsistency` | Phần description dùng chữ Hán phồn thể trong khi toàn bộ bài viết tiếng Trung dùng chữ giản thể. | 黄十爷庙是乂安省典型的历史文化遗迹，位于蓝江之畔。 |
