# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dien-bien/doi-him-lam`

- **Route:** `/van-hoa/dien-bien/doi-him-lam`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dien-bien/doi-him-lam
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dien-bien__doi-him-lam.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/doi-him-lam | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dien-bien/doi-him-lam | 🔵 LOW | 2 | 0 | 0 | 2 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dien-bien/doi-him-lam | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dien-bien/doi-him-lam | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/doi-him-lam | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dien-bien/doi-him-lam | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dien-bien/doi-him-lam | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟡 MEDIUM | `blocks[11]` | hệ thống công sự | 공사 시스템 | `mistranslation` | 'công sự' (công trình phòng thủ quân sự) bị dịch máy móc theo âm Hán thành '공사' (công trình xây dựng dân dụng). | 방어 시설 체계 |
| `de` | 🔵 LOW | `blocks[7]` | một lực lượng Lê Dương tinh nhuệ | eine elite Fremdenlegionseinheit | `grammar_error` | 'elite' là danh từ, không dùng trực tiếp như tính từ đứng trước danh từ giống cái trong tiếng Đức. | eine Eliteeinheit der Fremdenlegion |
| `ja` | 🔵 LOW | `blocks[5], blocks[7]` | Mường Thanh | ムオンティン | `wrong_place_name` | Phiên âm sai địa danh 'Mường Thanh' thành 'ムオンティン' (Muong Tinh), không nhất quán với 'ムオンタン' ở các bài khác. | ムオンタン (hoặc ムオンタイン) |
| `ja` | 🔵 LOW | `title` | Đồi Him Lam - Điện Biên \| Deep Culture | ヒムラムの丘 - ディエンビエン省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Đồi Him Lam - Điện Biên \| Deep Culture | 힘람 언덕 - 디엔비엔 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
