# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lam-dong/nha-tho-giao-xu-thien-lam`

- **Route:** `/van-hoa/lam-dong/nha-tho-giao-xu-thien-lam`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lam-dong/nha-tho-giao-xu-thien-lam
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lam-dong__nha-tho-giao-xu-thien-lam.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lam-dong/nha-tho-giao-xu-thien-lam | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lam-dong/nha-tho-giao-xu-thien-lam | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lam-dong/nha-tho-giao-xu-thien-lam | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lam-dong/nha-tho-giao-xu-thien-lam | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lam-dong/nha-tho-giao-xu-thien-lam | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lam-dong/nha-tho-giao-xu-thien-lam | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lam-dong/nha-tho-giao-xu-thien-lam | 🟠 HIGH | 2 | 2 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟠 HIGH | `blocks[22]` | Dinh I Bảo Đại | Casa comunal I Bảo Đại | `mistranslation` | Nhầm 'Dinh' (dinh thự) thành 'Đình' (Casa comunal). | Sửa thành 'Palacio I Bảo Đại'. |
| `es` | 🟠 HIGH | `headings[11]` | Dinh I Bảo Đại | Casa comunal I Bảo Đại | `mistranslation` | Nhầm 'Dinh' (dinh thự) thành 'Đình' (Casa comunal). | Sửa thành 'Palacio I Bảo Đại'. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | Ban đầu, cộng đoàn mang tên giáo họ Thánh Tâm, trực thuộc Giáo xứ Thánh Mẫu, sau đó chuyển về Giáo xứ Đa Thiện. | 처음에는 공동체가 타인땀 성심 공동체라는 이름으로 탄린 성모 본당에 속해 있었고, 이후 달티엔 본당으로 옮겨졌습니다. | `wrong_name` | Dịch thừa chữ '탄린' vào tên Giáo xứ Thánh Mẫu (성모 본당) và phiên âm sai 'Đa Thiện' thành '달티엔' (thừa âm 'ㄹ'). | Sửa '탄린 성모 본당' thành '성모 본당' và '달티엔' thành '다티엔'. |
