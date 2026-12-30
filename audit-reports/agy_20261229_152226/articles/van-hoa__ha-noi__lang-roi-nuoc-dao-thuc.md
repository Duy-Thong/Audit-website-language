# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/lang-roi-nuoc-dao-thuc`

- **Route:** `/van-hoa/ha-noi/lang-roi-nuoc-dao-thuc`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/lang-roi-nuoc-dao-thuc
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__lang-roi-nuoc-dao-thuc.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/lang-roi-nuoc-dao-thuc | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/lang-roi-nuoc-dao-thuc | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/lang-roi-nuoc-dao-thuc | 🔵 LOW | 1 | 0 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/lang-roi-nuoc-dao-thuc | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/lang-roi-nuoc-dao-thuc | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-noi/lang-roi-nuoc-dao-thuc | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-noi/lang-roi-nuoc-dao-thuc | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `blocks[5], blocks[6]` | biểu diễn trên thủy đình dựng giữa hồ | auf einem in der Mitte eines Teiches errichteten thủy đình aufgeführt | `untranslated_term` | Sót từ tiếng Việt 'thủy đình' giữa câu tiếng Đức không giải thích. | auf einem in der Mitte eines Teiches errichteten Wasserpavillon (thủy đình) aufgeführt |
| `es` | 🟡 MEDIUM | `blocks[5], blocks[6]` | biểu diễn trên thủy đình dựng giữa hồ | se representa en un thủy đình construido en medio del lago | `untranslated_term` | Sót từ tiếng Việt 'thủy đình' giữa câu tiếng Tây Ban Nha không giải thích. | se representa en un pabellón sobre el agua (thủy đình) construido en medio del lago |
| `fr` | 🟡 MEDIUM | `blocks[5], blocks[6]` | biểu diễn trên thủy đình dựng giữa hồ | représenté sur un thủy đình érigé au milieu d'un étang | `untranslated_term` | Sót từ tiếng Việt 'thủy đình' giữa câu tiếng Pháp không giải thích. | représenté sur un pavillon sur l'eau (thủy đình) érigé au milieu d'un étang |
| `ko` | 🔵 LOW | `title` | Làng rối nước Đào Thục - Hà Nội \| Deep Culture | 다오툭 수상인형극 마을 - 하노이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
