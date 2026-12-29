# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/chua-thay`

- **Route:** `/van-hoa/ha-noi/chua-thay`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/chua-thay
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__chua-thay.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/chua-thay | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/chua-thay | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/chua-thay | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/chua-thay | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/chua-thay | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-noi/chua-thay | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-noi/chua-thay | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `headings[5], blocks[14]` | Làng lụa Vạn Phúc | lụa Vạn Phúc Village | `untranslated_word` | Sót từ tiếng Việt "lụa" chưa dịch trong cụm tiếng Anh. **→ Gợi ý:** Van Phuc Silk Village |
| `ja` | 🟡 MEDIUM | `headings[5], blocks[14]` | Làng lụa Vạn Phúc | lụa Vạn Phúc村 | `untranslated_word` | Sót từ tiếng Việt "lụa" chưa dịch trong cụm tiếng Nhật. **→ Gợi ý:** ヴァンフック絹織物村 |
| `ko` | 🟡 MEDIUM | `blocks[4]` | thuộc xã Sài Sơn, thành phố Hà Nội. | 하노이시 사이 사온社의 사이 산 기슭에 자리하고 있습니다. | `mixed_script` | Trộn chữ Hán "社" vào tiếng Hàn và phiên âm sai "Sài Sơn" thành "사이 사온". **→ Gợi ý:** 하노이시 사이선 사(xã)의 사이선 산 기슭에 자리하고 있습니다. |
| `ko` | 🟡 MEDIUM | `headings[5], blocks[14]` | Làng lụa Vạn Phúc | lụa Vạn Phúc 마을 | `untranslated_word` | Sót từ tiếng Việt "lụa" chưa dịch trong cụm tiếng Hàn. **→ Gợi ý:** 반푹 비단 마을 |
| `ko` | 🟡 MEDIUM | `title, h1, headings[0], blocks[2], blocks[4..8]` | Chùa Thầy | 사이 사원 | `mistranslated_proper_noun` | Dịch/gọi sai tên "Chùa Thầy" thành "사이 사원" (nhầm với núi Sài Sơn). **→ Gợi ý:** 터이 사원 (Chùa Thầy) |
| `zh` | 🟡 MEDIUM | `headings[5], blocks[14]` | Làng lụa Vạn Phúc | lụa Vạn Phúc村 | `untranslated_word` | Sót từ tiếng Việt "lụa" chưa dịch trong cụm tiếng Trung. **→ Gợi ý:** 万福丝绸村 |
| `de` | 🔵 LOW | `blocks[8]` | Di tích quốc gia đặc biệt năm 2014. | als nationales Sonderdendenkmal eingestuft. | `typo` | Lỗi đánh máy lặp âm tiết trong từ tiếng Đức "Sonderdendenkmal". **→ Gợi ý:** als nationales Sonderdenkmal eingestuft. |
| `es` | 🔵 LOW | `blocks[6]` | không gian văn hóa đặc sắc của vùng xứ Đoài. | creando un espacio cultural único de la región de Xo Doai. | `typo` | Viết sai chính tả địa danh "Xứ Đoài" thành "Xo Doai". **→ Gợi ý:** creando un espacio cultural único de la región de Xứ Đoài. |
