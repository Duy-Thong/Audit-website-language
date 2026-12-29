# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/nghe-an/den-tho-vua-quang-trung`

- **Route:** `/van-hoa/nghe-an/den-tho-vua-quang-trung`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/nghe-an/den-tho-vua-quang-trung
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__nghe-an__den-tho-vua-quang-trung.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/den-tho-vua-quang-trung | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/nghe-an/den-tho-vua-quang-trung | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/nghe-an/den-tho-vua-quang-trung | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/nghe-an/den-tho-vua-quang-trung | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/den-tho-vua-quang-trung | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/nghe-an/den-tho-vua-quang-trung | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/nghe-an/den-tho-vua-quang-trung | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `description` | tọa lạc trên đỉnh núi Dũng Quyết | 중응우옛산 정상에 자리한 | `proper_noun_error` | Phiên âm sai tên địa danh 'núi Dũng Quyết' thành '중응우옛산' (Dũng Nguyệt) xuyên suốt cả bài. | 중꾸옛산 정상에 자리한 |
| `ko` | 🟡 MEDIUM | `blocks[8]` | Đền được xây dựng với mục đích tưởng niệm và tôn vinh vị anh hùng áo vải của dân tộc. | 사당은 민족의 옷깃을 여민 영웅을 추모하고 기리기 위한 목적으로 건립되었습니다. | `mistranslation` | Dịch sai thành ngữ 'anh hùng áo vải' (anh hùng bình dân/áo vải) thành '옷깃을 여민 영웅' (anh hùng chỉnh đốn cổ áo). | 사당은 민족의 포의 영웅을 추모하고 기리기 위한 목적으로 건립되었습니다. |
