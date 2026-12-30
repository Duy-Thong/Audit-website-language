# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/gia-lai/chua-long-phuoc`

- **Route:** `/van-hoa/gia-lai/chua-long-phuoc`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/gia-lai/chua-long-phuoc
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__gia-lai__chua-long-phuoc.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/chua-long-phuoc | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/gia-lai/chua-long-phuoc | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/gia-lai/chua-long-phuoc | 🟠 HIGH | 4 | 1 | 2 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/gia-lai/chua-long-phuoc | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/chua-long-phuoc | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/gia-lai/chua-long-phuoc | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/gia-lai/chua-long-phuoc | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[12]` | một điểm dừng chân để tìm hiểu thêm về sự giao thoa | 교차를 더 알아볼 수 있는 들러리입니다. | `mistranslation` | Dịch nhầm "điểm dừng chân" (nơi ghé thăm) thành "들러리" (người làm nền / phù dâu, phù rể). | 교차를 더 알아볼 수 있는 방문지입니다. |
| `ko` | 🟡 MEDIUM | `blocks[8]` | Gắn với quá trình gìn giữ võ học tại đây là Hòa thượng Thích Hạnh Hòa cùng các thế hệ kế thừa. Chùa cũng được nhắc đến v | 이곳에서 무학을 지켜온 과정에는 틱하인호아 스님과 그를 이은 여러 세대가 함께했습니다. 사원은 또한 Lục tướng tằng vương phổ minh binh thư chiêu pháp 와 Tây Sơn bí k | `en_phrase_in_ko` | Lẫn cụm chữ Latin/tiếng Anh (minh binh) trong văn bản tiếng Hàn. | Kiểm tra và dịch sang tiếng Hàn nếu không phải tên riêng cần giữ. |
| `ko` | 🟡 MEDIUM | `blocks[8]` | Gắn với quá trình gìn giữ võ học tại đây là Hòa thượng Thích Hạnh Hòa cùng các thế hệ kế thừa. Chùa cũng được nhắc đến v | 이곳에서 무학을 지켜온 과정에는 틱하인호아 스님과 그를 이은 여러 세대가 함께했습니다. 사원은 또한 Lục tướng tằng vương phổ minh binh thư chiêu pháp 와 Tây Sơn bí k | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Lục, tướng, tằng, vương, phổ, thư, Sơn, tướng, mộ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ja` | 🔵 LOW | `title` | Chùa Long Phước - Gia Lai \| Deep Culture | ロンフオック寺 - ザライ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Long Phước - Gia Lai \| Deep Culture | 롱프억 사원 - 자라이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
