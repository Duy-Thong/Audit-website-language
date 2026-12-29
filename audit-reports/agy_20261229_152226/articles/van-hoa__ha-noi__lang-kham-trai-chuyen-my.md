# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/lang-kham-trai-chuyen-my`

- **Route:** `/van-hoa/ha-noi/lang-kham-trai-chuyen-my`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/lang-kham-trai-chuyen-my
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__lang-kham-trai-chuyen-my.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/lang-kham-trai-chuyen-my | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/lang-kham-trai-chuyen-my | 🟡 MEDIUM | 5 | 0 | 5 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/lang-kham-trai-chuyen-my | 🟡 MEDIUM | 7 | 0 | 6 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/lang-kham-trai-chuyen-my | 🟡 MEDIUM | 5 | 0 | 5 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/lang-kham-trai-chuyen-my | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-noi/lang-kham-trai-chuyen-my | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-noi/lang-kham-trai-chuyen-my | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `blocks[10]` | Làng Cựu | Cựu Village | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Làng Cựu' \| Thực tế='Cựu Village' \| Chuẩn H1='Lang Cuu Village' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `en` | 🟡 MEDIUM | `blocks[11]` | Làng Ước Lễ | Ước Lễ Village | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Làng Ước Lễ' \| Thực tế='Ước Lễ Village' \| Chuẩn H1='Uoc Le Village' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `en` | 🟡 MEDIUM | `headings[7], blocks[13]` | Làng lụa Vạn Phúc | lụa Vạn Phúc Village | `untranslated_fragment` | Từ tiếng Việt 'lụa' (silk, không phải tên riêng) bị sót nguyên văn trong tên tiếng Anh. | Van Phuc Silk Village |
| `ja` | 🟡 MEDIUM | `blocks[10]` | Làng Cựu | Cựu村 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cựu村) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[10]` | Làng Cựu | Cựu村 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Làng Cựu' \| Thực tế='Cựu村' \| Chuẩn H1='ラン・クウ村' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[11]` | Làng Ước Lễ | Ước Lễ村 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Lễ村) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[11]` | Làng Ước Lễ | Ước Lễ村 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Làng Ước Lễ' \| Thực tế='Ước Lễ村' \| Chuẩn H1='ウオックレー村' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `headings[7], blocks[13]` | Làng lụa Vạn Phúc | lụa Vạn Phúc村 | `untranslated_fragment` | Từ tiếng Việt 'lụa' bị sót nguyên văn trước tên địa danh và chữ Hán '村'. | ヴァンフック絹織物村 |
| `ko` | 🟡 MEDIUM | `blocks[10]` | Làng Cựu | Cựu 마을 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cựu) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[10]` | Làng Cựu | Cựu 마을 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Làng Cựu' \| Thực tế='Cựu 마을' \| Chuẩn H1='랑끄우 마을' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[11]` | Làng Ước Lễ | Ước Lễ 마을 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Ước, Lễ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[11]` | Làng Ước Lễ | Ước Lễ 마을 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Làng Ước Lễ' \| Thực tế='Ước Lễ 마을' \| Chuẩn H1='억레 마을' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | Sản phẩm khảm trai Chuyên Mỹ được chế tác từ các vật liệu tự nhiên như vỏ trai, vỏ ốc kết hợp với gỗ quý thông qua quy t | 추옌미 자개 제품은 자개 껍데기, 조개껍데기 등 천연 재료와 귀한 목재를 결합하여 문양 설계, 재단 및 조립, 상감, 연마, 광택의 수공정 과정을 거쳐 제작됩니다. 마을의 장인들은 탁자, 의자, 장롱, 평상, 편액, | `hanzi_in_ko` | Lẫn chữ Hán (四季靈) trong văn bản tiếng Hàn. | Chuyển chữ Hán (四季靈) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `headings[7], blocks[13]` | Làng lụa Vạn Phúc | lụa Vạn Phúc 마을 | `untranslated_fragment` | Từ tiếng Việt 'lụa' bị sót nguyên văn trong tiêu đề tiếng Hàn. | 반푹 비단 마을 |
| `zh` | 🟡 MEDIUM | `blocks[10]` | Làng Cựu | Cựu村 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cựu村) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[10]` | Làng Cựu | Cựu村 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Làng Cựu' \| Thực tế='Cựu村' \| Chuẩn H1='旧村' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[11]` | Làng Ước Lễ | Ước Lễ村 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Lễ村) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[11]` | Làng Ước Lễ | Ước Lễ村 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Làng Ước Lễ' \| Thực tế='Ước Lễ村' \| Chuẩn H1='约礼村' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `headings[7], blocks[13]` | Làng lụa Vạn Phúc | lụa Vạn Phúc村 | `untranslated_fragment` | Từ tiếng Việt 'lụa' bị sót nguyên văn trước tên địa danh và chữ Hán '村'. | 万福丝绸村 |
| `ko` | 🔵 LOW | `title` | Làng khảm trai Chuyên Mỹ - Hà Nội \| Deep Culture | 추옌미 자개 공예 마을 - 하노이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
