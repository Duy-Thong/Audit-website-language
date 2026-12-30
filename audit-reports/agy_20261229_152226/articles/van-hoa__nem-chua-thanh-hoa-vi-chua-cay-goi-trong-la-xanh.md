# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/nem-chua-thanh-hoa-vi-chua-cay-goi-trong-la-xanh`

- **Route:** `/van-hoa/nem-chua-thanh-hoa-vi-chua-cay-goi-trong-la-xanh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/nem-chua-thanh-hoa-vi-chua-cay-goi-trong-la-xanh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__nem-chua-thanh-hoa-vi-chua-cay-goi-trong-la-xanh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/nem-chua-thanh-hoa-vi-chua-cay-goi-trong-la-xanh | 🔵 LOW | 2 | 0 | 0 | 2 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/nem-chua-thanh-hoa-vi-chua-cay-goi-trong-la-xanh | 🟠 HIGH | 5 | 1 | 4 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/nem-chua-thanh-hoa-vi-chua-cay-goi-trong-la-xanh | 🟠 HIGH | 2 | 1 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/nem-chua-thanh-hoa-vi-chua-cay-goi-trong-la-xanh | 🟡 MEDIUM | 4 | 0 | 2 | 2 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/nem-chua-thanh-hoa-vi-chua-cay-goi-trong-la-xanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/nem-chua-thanh-hoa-vi-chua-cay-goi-trong-la-xanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/nem-chua-thanh-hoa-vi-chua-cay-goi-trong-la-xanh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[14]` | lá đinh lăng hoặc lá ổi | タマギボウシの葉またはグアバの葉 | `mistranslation` | 'lá đinh lăng' (Polyscias fruticosa) bị dịch sai thành 'タマギボウシの葉' (cây ngọc trâm / Hosta plantaginea, loài hoàn toàn khác; lặp lại ở blocks[19]). | Sửa thành 'ポリシャスの葉' hoặc 'ディンラン（ナンヨウウコギ）の葉'. |
| `ko` | 🟠 HIGH | `blocks[20]` | bó nem chua... Nghề làm nem... phường Hạc Thành | 껌추아 한 묶음... 껌 제조업... Hạc Thành 프엉 | `mistranslation` | 'nem chua'/'nem' ở blocks[20..22] bị dịch sai thành '껌추아'/'껌' (nghe như cơm/kem, sai hẳn '냄 쭈아'/'냄' ở phần trên) và để sót Latin 'Hạc Thành', 'Hương Rừng', 'Hậu Len'. | Sửa '껌추아'/'껌' thành '냄 쭈아'/'냄' và phiên âm thống nhất '하억타인' như blocks[5],[10]. |
| `ja` | 🟡 MEDIUM | `blocks[20]` | bó nem chua... Nghề làm nem... tại phường Hạc Thành... vào dịp Tết | nem chuaの束... nem作り... Hạc Thành坊... Tếtや夏 | `untranslated_term` | Từ blocks[20] đến [22] đột ngột để nguyên chữ Latin tiếng Việt ('nem chua', 'nem', 'Hạc Thành', 'Tết') thay vì katakana như blocks[0..19]. | Thống nhất dùng katakana 'ネムチュア', 'ネム', 'ハックタイン坊', 'テト' như phần trên. |
| `ja` | 🟡 MEDIUM | `blocks[20]` | Với người con xa quê, bó nem chua mang về sau mỗi chuyến thăm nhà còn là món quà chứa đựng tình quê. Nghề làm nem cũng t | 故郷を離れた人にとって、帰省のたびに持ち帰るnem chuaの束は、郷土愛を込めた贈り物でもある。nem作りは、原材料の供給者から加工職人、小売商人まで、多くの労働者に生計をもたらしている。デジタルプラットフォームでの流通拡大により、Hạc | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: chuaの束は、郷土愛を込めた贈り物でもある。nem作りは、原材料の供給者から加工職人、小売商人まで、多くの労働者に生計をもたらしている。デジタルプラットフォームでの流通拡大により、Hạc, Thành坊のある施設は、特にTếtや夏の時期に1日あたり5,000～20,000個の生産量を達成したことがある。 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `ja` | 🟡 MEDIUM | `blocks[21]` | Nhiều cơ sở hiện đầu tư máy định lượng, máy hút chân không, tem truy xuất nguồn gốc và tham gia Chương trình Mỗi xã một | 多くの施設が現在、定量機、真空パック機、トレーサビリティラベルを導入し、一村一品プログラム（OCOP）に参加している。代表例として、nem chua Hương Rừngは2024年にOCOP3つ星を獲得し、nem chua Hậu Len | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: Hương, Rừngは2024年にOCOP3つ星を獲得し、nem, Hậu | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `ja` | 🟡 MEDIUM | `blocks[9]` | Nghề nem lan tỏa khắp xứ | ネムの職業が地全域に広がる | `grammar_typo` | '地全域' thiếu chữ, không tự nhiên trong tiếng Nhật. | Sửa thành 'ネム作りの技が地域全域に広がる'. |
| `zh` | 🟡 MEDIUM | `blocks[19]` | bó nem chua... Nghề làm nem... Hương Rừng... Hậu Len | 扎装nem chua... 制nem业... Hương Rừng nem chua... Hậu Len nem chua | `mixed_script` | Ở blocks[19..21], 'nem chua' và 'nem' bị để nguyên Latin tiếng Việt trộn trong câu tiếng Trung thay vì '酸肉' như blocks[0..18]. | Thay 'nem chua'/'nem' bằng '酸肉'/'制肉'. |
| `zh` | 🟡 MEDIUM | `blocks[20]` | Với người con xa quê, bó nem chua mang về sau mỗi chuyến thăm nhà còn là món quà chứa đựng tình quê. Nghề làm nem cũng t | 目前许多作坊投资了定量机、真空机、溯源标签，并参加了“一乡一品”（OCOP）计划。典型的是，Hương Rừng nem chua于2024年获得OCOP三星，Hậu Len nem chua于2026年获得OCOP三星认证。一些作坊还将产 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: 目前许多作坊投资了定量机、真空机、溯源标签，并参加了“一乡一品”计划。典型的是，Hương, chua于2024年获得OCOP三星，Hậu | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `en` | 🔵 LOW | `blocks[14]` | thêm tỏi, ớt và lá đinh lăng hoặc lá ổi | with garlic, chili, and đinh lăng leaves or guava leaves added | `untranslated_term` | Từ 'đinh lăng' để nguyên tiếng Việt không giải thích (lặp lại ở blocks[19]). | Dịch hoặc chú thích 'đinh lăng (Polyscias fruticosa) leaves'. |
| `en` | 🔵 LOW | `blocks[7]` | có đủ địa hình miền núi, đồng bằng và ven biển | with enough mountainous, plain, and coastal terrain | `mistranslation` | Dịch từng chữ 'có đủ' thành 'with enough' gây tối nghĩa; ý đúng là 'có đầy đủ các dạng địa hình'. | Sửa thành 'featuring mountainous, plain, and coastal terrain'. |
| `ko` | 🔵 LOW | `blocks[19]` | biến tấu thành nem nướng, nem rán, nem trộn xoài | 냄 느엉, 냄 잔, 망고에 무친 냄 등으로 변주된다 | `untranslated_term` | 'nem nướng', 'nem rán' chỉ phiên âm Hangul mà không dịch nghĩa (nướng/rán). | Sửa thành '구운 냄(냄 느엉), 튀긴 냄(냄 잔)'. |
| `zh` | 🔵 LOW | `blocks` | vi.blocks[4] lặp lại tiêu đề phụ 'Nem chua Thanh Hóa – Vị chua cay gói trong lá xanh' | blocks has 22 items vs 23 in vi (omitted duplicate subtitle vi.blocks[4]) | `array_mismatch` | zh bỏ qua tiêu đề phụ lặp ở vi.blocks[4] nên chỉ có 22 phần tử so với 23 của vi. | Kiểm tra lại cấu trúc hiển thị nếu cần khớp 23 phần tử. |
| `zh` | 🔵 LOW | `headings` | headings[0] & headings[1] lặp tiêu đề bài viết | headings has 5 items vs 6 in vi (merged duplicate title headings[0]/[1]) | `array_mismatch` | zh gộp tiêu đề lặp vi.headings[0] và vi.headings[1] thành 1 phần tử nên còn 5 mục so với 6 của vi. | Giữ nguyên hoặc bổ sung nếu cần khớp cấu trúc 6 phần tử. |
