# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/son-la/truc-lam-hung-quoc`

- **Route:** `/van-hoa/son-la/truc-lam-hung-quoc`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/son-la/truc-lam-hung-quoc
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__son-la__truc-lam-hung-quoc.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/son-la/truc-lam-hung-quoc | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/son-la/truc-lam-hung-quoc | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/son-la/truc-lam-hung-quoc | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/son-la/truc-lam-hung-quoc | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/son-la/truc-lam-hung-quoc | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/son-la/truc-lam-hung-quoc | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/son-la/truc-lam-hung-quoc | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `headings[3], blocks[6], blocks[8]` | hệ thống thờ tự | Kultursystem | `mistranslation` | Dịch 'hệ thống thờ tự' thành 'Kultursystem' (hệ thống văn hóa) thay vì hệ thống thờ tự/tế tự ('Kultsystem' hoặc 'Verehrungssystem'). | Kultsystem / Verehrungssystem |
| `ja` | 🟡 MEDIUM | `headings[8], blocks[16]` | Bảo tàng Sơn La | Sơn La博物館 | `mixed_script` | Tên địa điểm trong mục Địa điểm gần đây trộn chữ Latinh có dấu tiếng Việt (Sơn La) với chữ Hán/Nhật (博物館). | ソンラ博物館 |
| `ko` | 🟡 MEDIUM | `headings[8], blocks[16]` | Bảo tàng Sơn La | Sơn La 박물관 | `mixed_script` | Tên địa điểm trong mục Địa điểm gần đây trộn chữ Latinh có dấu tiếng Việt (Sơn La) với chữ Hàn (박물관). | 선라 박물관 |
| `zh` | 🟡 MEDIUM | `headings[8], blocks[16]` | Bảo tàng Sơn La | Sơn La博物馆 | `mixed_script` | Tên địa điểm trong mục Địa điểm gần đây trộn chữ Latinh có dấu tiếng Việt (Sơn La) với chữ Hán (博物馆). | 山罗博物馆 |
| `zh` | 🔵 LOW | `headings[13], blocks[21]` | Tượng đài Lào - Việt (Lao Kho) | 老挝-越南纪念碑 | `omission` | Thiếu phần chú thích địa danh (Lao Kho) ở cuối tên địa điểm gần đây so với bản gốc. | 老挝-越南纪念碑（劳科） |
