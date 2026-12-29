# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/nghe-an/chua-lam-son`

- **Route:** `/van-hoa/nghe-an/chua-lam-son`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/nghe-an/chua-lam-son
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__nghe-an__chua-lam-son.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/chua-lam-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/nghe-an/chua-lam-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/nghe-an/chua-lam-son | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/nghe-an/chua-lam-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/chua-lam-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/nghe-an/chua-lam-son | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/nghe-an/chua-lam-son | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[14]` | tượng Bồ Đề Đạt Ma bằng gỗ nu nghiến nguyên khối. | 특히 너구리목 괴목으로 만든 보리달마상이 돋보입니다. | `mistranslation` | 'gỗ nu nghiến' bị dịch sai hoàn toàn thành '너구리목' (gỗ con lửng/chó gấu trúc). | Sửa '너구리목 괴목' thành '응이엔(nghiến) 나무 혹목(느티/단목류)'. |
| `de` | 🟡 MEDIUM | `blocks[11]` | Các hạng mục chính sử dụng chủ yếu gỗ lim và gỗ sến nhập khẩu từ châu Phi | Die Hauptbauwerke verwenden überwiegend Limettenholz und aus Afrika importiertes Sến-Holz | `mistranslation` | 'gỗ lim' (ironwood) bị dịch sai thành 'Limettenholz' (gỗ cây chanh/đoạn). | Sửa 'Limettenholz' thành 'Lim-Holz (Eisenholz)'. |
| `ko` | 🟡 MEDIUM | `headings[12]` | Đền thờ Hồng Hưng Dật | 호흥주옌 사당 | `proper_noun` | Phiên âm sai tên nhân vật lịch sử Hồ Hưng Dật ('Dật' thành '주옌' giống Duyên). | Sửa '호흥주옌 사당' thành '호흥쟛 사당' hoặc '호흥일 사당'. |
