# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dien-bien/nghia-trang-liet-si`

- **Route:** `/van-hoa/dien-bien/nghia-trang-liet-si`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dien-bien/nghia-trang-liet-si
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dien-bien__nghia-trang-liet-si.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/nghia-trang-liet-si | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dien-bien/nghia-trang-liet-si | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dien-bien/nghia-trang-liet-si | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dien-bien/nghia-trang-liet-si | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/nghia-trang-liet-si | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dien-bien/nghia-trang-liet-si | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dien-bien/nghia-trang-liet-si | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟡 MEDIUM | `headings[2], blocks[4]` | Nơi an nghỉ của những người con đã hy sinh tại Điện Biên Phủ | 디엔비엔푸에서 희생된 이들의 영면之地 | `mixed_script` | Lẫn chữ Hán '之地' trong câu tiếng Hàn. | 디엔비엔푸에서 희생된 이들의 영면지 |
| `de` | 🔵 LOW | `blocks[8]` | nhà quản trang mang dáng nhà sàn Thái | ein Verwaltungsgebäude im Stil eines thailändischen Pfahlhauses | `wrong_cultural_term` | Dịch nhầm dân tộc Thái (Việt Nam) thành 'thailändisch' (thuộc nước Thái Lan). | im Stil eines Pfahlhauses der Thái-Ethnie |
| `es` | 🔵 LOW | `blocks[8]` | nhà quản trang mang dáng nhà sàn Thái | una casa de administración con forma de casa sobre pilotes tailandesa | `wrong_cultural_term` | Dịch nhầm dân tộc Thái (Việt Nam) thành 'tailandesa' (thuộc nước Thái Lan). | casa sobre pilotes de la etnia thái |
| `ja` | 🔵 LOW | `title` | Nghĩa trang Liệt sĩ - Điện Biên \| Deep Culture | 烈士墓地 - ディエンビエン省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Nghĩa trang Liệt sĩ - Điện Biên \| Deep Culture | 열사 묘지 - 디엔비엔 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
