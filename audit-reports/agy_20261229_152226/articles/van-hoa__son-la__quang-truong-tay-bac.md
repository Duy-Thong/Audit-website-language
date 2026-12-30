# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/son-la/quang-truong-tay-bac`

- **Route:** `/van-hoa/son-la/quang-truong-tay-bac`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/son-la/quang-truong-tay-bac
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__son-la__quang-truong-tay-bac.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/son-la/quang-truong-tay-bac | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/son-la/quang-truong-tay-bac | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/son-la/quang-truong-tay-bac | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/son-la/quang-truong-tay-bac | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/son-la/quang-truong-tay-bac | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/son-la/quang-truong-tay-bac | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/son-la/quang-truong-tay-bac | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `headings[3], blocks[6], blocks[8]` | hoa ban | Bananenblüte | `cultural_term` | Dịch sai 'hoa ban' (loài hoa biểu tượng vùng Tây Bắc) thành 'Bananenblüte' (hoa chuối). | Ban-Blüte |
| `fr` | 🟡 MEDIUM | `headings[3], blocks[6], blocks[8]` | hoa ban | fleur de banian | `cultural_term` | Dịch sai 'hoa ban' (loài hoa biểu tượng vùng Tây Bắc) thành 'fleur de banian' (hoa cây đa). | fleur de ban |
| `ja` | 🟡 MEDIUM | `headings[7], blocks[14]` | Bảo tàng Sơn La | Sơn La博物館 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với chữ Hán Nhật (博物館). | ソンラ博物館 |
| `ko` | 🟡 MEDIUM | `headings[7], blocks[14]` | Bảo tàng Sơn La | Sơn La 박물관 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với chữ Hàn (박물관). | 선라 박물관 |
| `zh` | 🟡 MEDIUM | `blocks[5]` | phường Chiềng Cơi | Chiềng Cơi坊 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu (Chiềng Cơi) với chữ Hán (坊) trong câu tiếng Trung. | 呈柯坊 |
| `zh` | 🟡 MEDIUM | `headings[7], blocks[14]` | Bảo tàng Sơn La | Sơn La博物馆 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với chữ Hán (博物馆). | 山罗博物馆 |
