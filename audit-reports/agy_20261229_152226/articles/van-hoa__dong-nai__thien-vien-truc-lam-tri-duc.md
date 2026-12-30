# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-nai/thien-vien-truc-lam-tri-duc`

- **Route:** `/van-hoa/dong-nai/thien-vien-truc-lam-tri-duc`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-nai/thien-vien-truc-lam-tri-duc
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-nai__thien-vien-truc-lam-tri-duc.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/thien-vien-truc-lam-tri-duc | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-nai/thien-vien-truc-lam-tri-duc | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-nai/thien-vien-truc-lam-tri-duc | 🔵 LOW | 1 | 0 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-nai/thien-vien-truc-lam-tri-duc | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/thien-vien-truc-lam-tri-duc | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-nai/thien-vien-truc-lam-tri-duc | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-nai/thien-vien-truc-lam-tri-duc | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `fr` | 🟠 HIGH | `blocks[7]` | được khởi công xây dựng vào ngày 2/5/2009 | Le Thiền viện Trúc Lâm Trí Đức a été inauguré le 2 mai 2009 | `mistranslation` | Dịch sai nghĩa 'khởi công xây dựng' thành 'a été inauguré' (được khánh thành), mâu thuẫn với thông tin khánh thành vào tháng 1/2011 ở cuối cùng đoạn văn. | La construction du Thiền viện Trúc Lâm Trí Đức a débuté le 2 mai 2009 |
| `de` | 🔵 LOW | `blocks[7]` | được khởi công xây dựng vào ngày 2/5/2009 | wurde am 2.5.2009 auf einer Fläche von etwa 10,5 Hektar Baubeginn begonnen. | `grammar` | Lỗi ngữ pháp tiếng Đức: lặp cấu trúc 'wurde ... Baubeginn begonnen'. | Mit dem Bau der Einrichtung wurde am 2.5.2009 auf einer Fläche von etwa 10,5 Hektar begonnen. |
| `ja` | 🔵 LOW | `title` | Thiền viện Trúc Lâm Trí Đức - Đồng Nai \| Deep Culture | チュック・ラム・チ・ドゥック禅院 - ドンナイ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Thiền viện Trúc Lâm Trí Đức - Đồng Nai \| Deep Culture | 죽림 지덕 선원 - 동나이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
