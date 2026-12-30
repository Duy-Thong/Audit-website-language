# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/den-kim-lien`

- **Route:** `/van-hoa/ha-noi/den-kim-lien`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/den-kim-lien
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__den-kim-lien.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/den-kim-lien | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/den-kim-lien | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/den-kim-lien | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/den-kim-lien | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/den-kim-lien | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-noi/den-kim-lien | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-noi/den-kim-lien | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟡 MEDIUM | `blocks[6]` | Hệ thống cửa võng, hoành phi, câu đối, ngai thờ và đồ thờ cổ | 운문, 편액, 주련, 신좌, 고대 제기 등은 | `mistranslation` | 'cửa võng' (kiến trúc gỗ chạm khắc treo trước bàn thờ) bị dịch nhầm thành '운문' (họa tiết mây). | 끄어봉(장식 문틀), 편액, 주련, 신좌, 고대 제기 등은 |
| `de` | 🔵 LOW | `blocks[9]` | được xếp hạng Di tích quốc gia đặc biệt | als nationales Sondendenkmal eingestuft wurde. | `typo` | Lỗi chính tả tiếng Đức 'Sondendenkmal' (thiếu chữ 'r'). | als nationales Sonderdenkmal eingestuft wurde. |
| `ko` | 🔵 LOW | `title` | Đền Kim Liên - Hà Nội \| Deep Culture | 낌리엔 사당 - 하노이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
