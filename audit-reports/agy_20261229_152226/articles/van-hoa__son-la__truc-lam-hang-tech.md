# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/son-la/truc-lam-hang-tech`

- **Route:** `/van-hoa/son-la/truc-lam-hang-tech`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/son-la/truc-lam-hang-tech
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__son-la__truc-lam-hang-tech.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/son-la/truc-lam-hang-tech | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/son-la/truc-lam-hang-tech | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/son-la/truc-lam-hang-tech | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/son-la/truc-lam-hang-tech | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/son-la/truc-lam-hang-tech | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/son-la/truc-lam-hang-tech | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/son-la/truc-lam-hang-tech | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `headings[9], blocks[16]` | Đền thờ Vua Lê Thái Tông | thờ Vua Lê Thái Tông Temple | `leftover_vietnamese` | Sót từ tiếng Việt 'thờ' ở đầu tên địa điểm tiếng Anh. | Temple of King Lê Thái Tông |
| `ja` | 🟠 HIGH | `headings[9], blocks[16]` | Đền thờ Vua Lê Thái Tông | thờ Vua Lê Thái Tông祠 | `leftover_vietnamese` | Sót cụm tiếng Việt 'thờ Vua Lê Thái Tông' ghép với chữ Hán Nhật (祠). | 黎太宗王廟 |
| `ko` | 🟠 HIGH | `headings[9], blocks[16]` | Đền thờ Vua Lê Thái Tông | thờ Vua Lê Thái Tông 사당 | `leftover_vietnamese` | Sót cụm tiếng Việt 'thờ Vua Lê Thái Tông' ghép với chữ Hàn (사당). | 레 타이 똥 왕 사당 |
| `zh` | 🟠 HIGH | `headings[9], blocks[16]` | Đền thờ Vua Lê Thái Tông | thờ Vua Lê Thái Tông庙 | `leftover_vietnamese` | Sót cụm tiếng Việt 'thờ Vua Lê Thái Tông' ghép với chữ Hán (庙). | 黎太宗皇帝祠 |
| `ja` | 🟡 MEDIUM | `headings[8], blocks[15]` | Bảo tàng Sơn La | Sơn La博物館 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với chữ Hán Nhật (博物館). | ソンラ博物館 |
| `ko` | 🟡 MEDIUM | `headings[8], blocks[15]` | Bảo tàng Sơn La | Sơn La 박물관 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với chữ Hàn (박물관). | 선라 박물관 |
| `zh` | 🟡 MEDIUM | `blocks[5]` | phường Tô Hiệu | 苏辉坊 | `proper_name` | Dịch sai tên riêng phường Tô Hiệu thành '苏辉坊' (Tô Huy) thay vì '苏孝坊'. | 苏孝坊 |
| `zh` | 🟡 MEDIUM | `headings[8], blocks[15]` | Bảo tàng Sơn La | Sơn La博物馆 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với chữ Hán (博物馆). | 山罗博物馆 |
