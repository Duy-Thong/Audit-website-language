# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/lang-cuu`

- **Route:** `/van-hoa/ha-noi/lang-cuu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/lang-cuu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__lang-cuu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/lang-cuu | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/lang-cuu | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/lang-cuu | 🟡 MEDIUM | 4 | 0 | 3 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/lang-cuu | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/lang-cuu | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-noi/lang-cuu | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-noi/lang-cuu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `blocks[12]` | Làng Ước Lễ | Ước Lễ Village | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Làng Ước Lễ' \| Thực tế='Ước Lễ Village' \| Chuẩn H1='Uoc Le Village' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `en` | 🟡 MEDIUM | `headings[4], blocks[10]` | Làng khảm trai Chuyên Mỹ | khảm trai Chuyên Mỹ Village | `untranslated_fragment` | Cụm từ tiếng Việt 'khảm trai' (tên nghề thủ công, không phải tên riêng) bị sót nguyên văn trong tên tiếng Anh. | Chuyên Mỹ Mother-of-Pearl Inlay Village |
| `es` | 🟡 MEDIUM | `blocks[5]` | hệ thống biệt thự, nhà ở và từ đường | su sistema de villas, casas y casas comunales | `cultural_term_mistranslation` | 'từ đường' (nhà thờ họ/gia tộc) bị dịch nhầm thành 'casas comunales' (đình làng), gây trùng lặp và nhầm lẫn với 'đình làng' ở câu sau. | su sistema de villas, casas y templos ancestrales |
| `ja` | 🟡 MEDIUM | `blocks[12]` | Làng Ước Lễ | Ước Lễ村 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Lễ村) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[12]` | Làng Ước Lễ | Ước Lễ村 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Làng Ước Lễ' \| Thực tế='Ước Lễ村' \| Chuẩn H1='ウオックレー村' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `headings[4], blocks[10]` | Làng khảm trai Chuyên Mỹ | khảm trai Chuyên Mỹ村 | `untranslated_fragment` | Cụm từ tiếng Việt 'khảm trai' bị sót nguyên văn trước tên địa danh và chữ Hán '村'. | チュエン・ミー螺鈿細工村 |
| `ko` | 🟡 MEDIUM | `blocks[12]` | Làng Ước Lễ | Ước Lễ 마을 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Ước, Lễ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[12]` | Làng Ước Lễ | Ước Lễ 마을 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Làng Ước Lễ' \| Thực tế='Ước Lễ 마을' \| Chuẩn H1='억레 마을' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `headings[4], blocks[10]` | Làng khảm trai Chuyên Mỹ | khảm trai Chuyên Mỹ 마을 | `untranslated_fragment` | Cụm từ tiếng Việt 'khảm trai' bị sót nguyên văn trong tiêu đề tiếng Hàn. | 추옌미 자개 공예 마을 |
| `zh` | 🟡 MEDIUM | `blocks[12]` | Làng Ước Lễ | Ước Lễ村 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Lễ村) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[12]` | Làng Ước Lễ | Ước Lễ村 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Làng Ước Lễ' \| Thực tế='Ước Lễ村' \| Chuẩn H1='约礼村' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `headings[4], blocks[10]` | Làng khảm trai Chuyên Mỹ | khảm trai Chuyên Mỹ村 | `untranslated_fragment` | Cụm từ tiếng Việt 'khảm trai' bị sót nguyên văn trước tên địa danh và chữ Hán '村'. | 专美螺钿镶嵌村 |
| `fr` | 🔵 LOW | `blocks[6]` | một lớp cư dân có điều kiện kinh tế khá giả | une classe de habitants relativement aisés | `grammar_error` | Lỗi ngữ pháp tiếng Pháp: 'habitants' bắt đầu bằng 'h' câm nên phải lược âm thành 'd'habitants', không dùng 'de habitants'. | une classe d'habitants relativement aisés |
| `ko` | 🔵 LOW | `title` | Làng Cựu - Hà Nội \| Deep Culture | 랑끄우 마을 - 하노이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
