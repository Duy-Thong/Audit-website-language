# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/an-giang/chua-phat-quang`

- **Route:** `/van-hoa/an-giang/chua-phat-quang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/chua-phat-quang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__an-giang__chua-phat-quang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/an-giang/chua-phat-quang | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/an-giang/chua-phat-quang | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/an-giang/chua-phat-quang | 🔵 LOW | 1 | 0 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/an-giang/chua-phat-quang | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/chua-phat-quang | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/an-giang/chua-phat-quang | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/an-giang/chua-phat-quang | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `fr` | 🟡 MEDIUM | `blocks[8]` | Nghệ thuật kiến trúc mái đao cong và không gian thiền cảnh | L'art architectural des toits à cornes et l'espace de méditation | `mistranslated` | Dịch nhầm 'mái đao cong' thành 'mái có sừng' (toits à cornes). | L'art architectural des toits aux avant-toits recourbés |
| `zh` | 🟡 MEDIUM | `blocks[10]` | hệ thống cột lớn sơn màu trầm ấm | 以涂有温暖深色的大型柱柱系统 | `unnatural_phrasing` | Lỗi lặp chữ '柱柱' trong tiếng Trung. | 大型立柱系统 |
| `de` | 🔵 LOW | `blocks[10]` | cùng những bức hoành phi, câu đối trang nghiêm | dahinter sind feierliche Querbänder und Spruchpaare angebracht | `cultural_term_error` | Dịch 'hoành phi' thành 'Querbänder' (dải băng ngang). | Horizontaltafeln und Spruchpaare |
| `ja` | 🔵 LOW | `title` | Chùa Phật Quang - An Giang \| Deep Culture | 仏光寺 - アンザン省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Phật Quang - An Giang \| Deep Culture | 팟꽝 사원 - 안장 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `zh` | 🔵 LOW | `blocks[5]` | gửi gắm niềm tin tâm linh của người dân Nam Bộ | 这里不仅是南圻人民寄托精神信仰之地 | `cultural_term_error` | Dùng từ cổ thời Pháp thuộc '南圻' thay cho '南部'. | 越南南部人民 |
