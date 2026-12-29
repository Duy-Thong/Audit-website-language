# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lam-dong/chua-tu-quang`

- **Route:** `/van-hoa/lam-dong/chua-tu-quang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lam-dong/chua-tu-quang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lam-dong__chua-tu-quang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lam-dong/chua-tu-quang | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lam-dong/chua-tu-quang | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lam-dong/chua-tu-quang | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lam-dong/chua-tu-quang | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lam-dong/chua-tu-quang | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lam-dong/chua-tu-quang | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lam-dong/chua-tu-quang | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `fr` | 🟡 MEDIUM | `blocks[4]` | Chùa Từ Quang là một cơ sở sinh hoạt Phật giáo... ngôi chùa mang nét bình dị | le pagode Từ Quang est un établissement... le pagode conserve la simplicité | `grammar_error` | Sai giống ngữ pháp của danh từ 'pagode' (dùng 'le pagode' thay vì 'la pagode'; lỗi lặp lại ở blocks[4..8]). | la pagode Từ Quang / de la pagode / à la pagode |
| `fr` | 🟡 MEDIUM | `description` | Chùa Từ Quang là không gian sinh hoạt tín ngưỡng Phật giáo tại Đà Lạt. | le pagode Từ Quang est un espace de pratique de la foi bouddhique à Đà Lạt. | `grammar_error` | Danh từ 'pagode' trong tiếng Pháp là giống cái (la pagode), nhưng toàn bộ mô tả và thân bài đều dùng giống đực (le/du/au pagode). | la pagode Từ Quang (dùng giống cái la / de la / à la trong toàn bài) |
| `ja` | 🟡 MEDIUM | `headings[10]` | Trường Cao đẳng Đà Lạt | ダラット大学 | `wrong_place_name` | Trường Cao đẳng Đà Lạt bị dịch thành 'Đại học Đà Lạt'. | ダラット短期大学 / ダラット高等専門学校 |
| `ko` | 🟡 MEDIUM | `headings[10]` | Trường Cao đẳng Đà Lạt | 달랏 대학 | `wrong_place_name` | Trường Cao đẳng Đà Lạt bị dịch thành '달랏 대학' (Đại học Đà Lạt). | 달랏 전문대학 |
