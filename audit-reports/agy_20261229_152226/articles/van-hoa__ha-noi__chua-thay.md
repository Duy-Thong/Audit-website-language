# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/chua-thay`

- **Route:** `/van-hoa/ha-noi/chua-thay`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/chua-thay
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__chua-thay.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/chua-thay | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/chua-thay | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/chua-thay | 🟡 MEDIUM | 4 | 0 | 3 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/chua-thay | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/chua-thay | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-noi/chua-thay | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-noi/chua-thay | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟡 MEDIUM | `blocks[4]` | thuộc xã Sài Sơn, thành phố Hà Nội. | 하노이시 사이 사온社의 사이 산 기슭에 자리하고 있습니다. | `mixed_script` | Trộn chữ Hán "社" vào tiếng Hàn và phiên âm sai "Sài Sơn" thành "사이 사온". | 하노이시 사이선 사(xã)의 사이선 산 기슭에 자리하고 있습니다. |
| `ko` | 🟡 MEDIUM | `blocks[4]` | Chùa Thầy (tên chữ Thiên Phúc Tự) là một trong những ngôi chùa cổ và danh lam thắng cảnh tiêu biểu của Hà Nội, tọa lạc d | 사이 사원(한자명 티엔 푹 사원)은 하노이의 대표적인 고대 사원이자 명승지 중 하나로, 하노이시 사이 사온社의 사이 산 기슭에 자리하고 있습니다. 이 사원은 리 왕조 시대의 저명한 승려인 선사(禪師) 뜨 다오 한(1 | `hanzi_in_ko` | Lẫn chữ Hán (師社禪) trong văn bản tiếng Hàn. | Chuyển chữ Hán (師社禪) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `title, h1, headings[0], blocks[2], blocks[4..8]` | Chùa Thầy | 사이 사원 | `mistranslated_proper_noun` | Dịch/gọi sai tên "Chùa Thầy" thành "사이 사원" (nhầm với núi Sài Sơn). | 터이 사원 (Chùa Thầy) |
| `de` | 🔵 LOW | `blocks[8]` | Di tích quốc gia đặc biệt năm 2014. | als nationales Sonderdendenkmal eingestuft. | `typo` | Lỗi đánh máy lặp âm tiết trong từ tiếng Đức "Sonderdendenkmal". | als nationales Sonderdenkmal eingestuft. |
| `es` | 🔵 LOW | `blocks[6]` | không gian văn hóa đặc sắc của vùng xứ Đoài. | creando un espacio cultural único de la región de Xo Doai. | `typo` | Viết sai chính tả địa danh "Xứ Đoài" thành "Xo Doai". | creando un espacio cultural único de la región de Xứ Đoài. |
| `ko` | 🔵 LOW | `title` | Chùa Thầy - Hà Nội \| Deep Culture | 사이 사원 - 하노이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
