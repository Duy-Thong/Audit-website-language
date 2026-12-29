# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-thap/phap-bao-tu-theravada`

- **Route:** `/van-hoa/dong-thap/phap-bao-tu-theravada`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-thap/phap-bao-tu-theravada
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-thap__phap-bao-tu-theravada.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/phap-bao-tu-theravada | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-thap/phap-bao-tu-theravada | 🟡 MEDIUM | 9 | 0 | 8 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-thap/phap-bao-tu-theravada | 🟡 MEDIUM | 8 | 0 | 7 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-thap/phap-bao-tu-theravada | 🟡 MEDIUM | 7 | 0 | 7 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/phap-bao-tu-theravada | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-thap/phap-bao-tu-theravada | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-thap/phap-bao-tu-theravada | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `blocks[14]` | Chùa Phật Ân | Phật Ân Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Phật Ân' \| Thực tế='Phật Ân Pagoda' \| Chuẩn H1='Phat An Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `en` | 🟡 MEDIUM | `blocks[16]` | Nhà thờ Đức Mẹ Vô Nhiễm Nguyên Tội | Đức Mẹ Vô Nhiễm Nguyên Tội Cathedral | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Nhà thờ Đức Mẹ Vô Nhiễm Nguyên Tội' \| Thực tế='Đức Mẹ Vô Nhiễm Nguyên Tội Cathedral' \| Chuẩn H1='Immaculate Conception Cathedral' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[11]` | đón đoàn lãnh đạo tôn giáo và chư tăng Sri Lanka | スリランカの宗教指導者と僧侶の代表团を迎え | `mixed_script` | Simplified Chinese character '团' used in Japanese instead of standard Japanese kanji '団' (代表団). | Change '代表团' to '代表団'. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Chùa Phật Ân | Phật Ân寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phật) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Chùa Phật Ân | Phật Ân寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Phật Ân' \| Thực tế='Phật Ân寺' \| Chuẩn H1='仏恩寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Chùa Vĩnh Tràng | Vĩnh Tràng寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Vĩnh) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Chùa Vĩnh Tràng | Vĩnh Tràng寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Vĩnh Tràng' \| Thực tế='Vĩnh Tràng寺' \| Chuẩn H1='ヴィンチャン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Nhà thờ Đức Mẹ Vô Nhiễm Nguyên Tội | Đức Mẹ Vô Nhiễm Nguyên Tội大聖堂 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đức, Mẹ, Nhiễm, Tội大聖堂) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Nhà thờ Đức Mẹ Vô Nhiễm Nguyên Tội | Đức Mẹ Vô Nhiễm Nguyên Tội大聖堂 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Nhà thờ Đức Mẹ Vô Nhiễm Nguyên Tội' \| Thực tế='Đức Mẹ Vô Nhiễm Nguyên Tội大聖堂' \| Chuẩn H1='無原罪の聖母司教座聖堂' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[5]` | tọa lạc tại 44/448 đường Lý Thường Kiệt | リートゥオンドゥオンキエット通り44/448に位置し | `wrong_name` | 'Lý Thường Kiệt' is garbled as 'リートゥオンドゥオンキエット' (inserted 'ドゥオン' = đường into the person's name). | Change to 'リー・トゥオン・キエット通り44/448'. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Chùa Phật Ân | Phật Ân 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Phật Ân' \| Thực tế='Phật Ân 사찰' \| Chuẩn H1='팟안 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Chùa Vĩnh Tràng | Vĩnh Tràng 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Vĩnh) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Chùa Vĩnh Tràng | Vĩnh Tràng 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Vĩnh Tràng' \| Thực tế='Vĩnh Tràng 사찰' \| Chuẩn H1='빈짱 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Nhà thờ Đức Mẹ Vô Nhiễm Nguyên Tội | Đức Mẹ Vô Nhiễm Nguyên Tội 대성당 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đức, Mẹ, Nhiễm, Tội) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Nhà thờ Đức Mẹ Vô Nhiễm Nguyên Tội | Đức Mẹ Vô Nhiễm Nguyên Tội 대성당 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Nhà thờ Đức Mẹ Vô Nhiễm Nguyên Tội' \| Thực tế='Đức Mẹ Vô Nhiễm Nguyên Tội 대성당' \| Chuẩn H1='원죄 없이 잉태되신 성모 마리아 성당' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | phường Đạo Thạnh, tỉnh Đồng Tháp | 동탑성 다오타인坊 리트엉끼엣 거리 44/448번지 | `mixed_script` | Hanja character '坊' is mixed directly into Korean Hangul text. | Replace '다오타인坊' with '다오타인 동' or '다오타인 프엉'. |
| `ko` | 🟡 MEDIUM | `description` | (truncated vi) ...cùng chánh điện tôn nghiêm thờ xá lợi Phật... | 청정한 공간과 함께 사리불을 모신 엄숙한 대웅전 | `mistranslation` | 'xá lợi Phật' (Buddha relics / 仏舎利 / 佛舍利) is mistranslated as '사리불' (Śāriputra, a disciple). | Replace '사리불을' with '부처님 진신사리를' or '부처 사리를'. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Chùa Phật Ân | Phật Ân寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phật) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Chùa Phật Ân | Phật Ân寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Phật Ân' \| Thực tế='Phật Ân寺' \| Chuẩn H1='佛恩寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Chùa Vĩnh Tràng | Vĩnh Tràng寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Vĩnh) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Chùa Vĩnh Tràng | Vĩnh Tràng寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Vĩnh Tràng' \| Thực tế='Vĩnh Tràng寺' \| Chuẩn H1='永长寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Nhà thờ Đức Mẹ Vô Nhiễm Nguyên Tội | Đức Mẹ Vô Nhiễm Nguyên Tội大教堂 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đức, Mẹ, Nhiễm, Tội大教堂) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Nhà thờ Đức Mẹ Vô Nhiễm Nguyên Tội | Đức Mẹ Vô Nhiễm Nguyên Tội大教堂 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Nhà thờ Đức Mẹ Vô Nhiễm Nguyên Tội' \| Thực tế='Đức Mẹ Vô Nhiễm Nguyên Tội大教堂' \| Chuẩn H1='无原罪圣母主教座堂' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[18]` | Khu Di tích Chiến thắng Ấp Bắc | Ấp Bắc胜利遗址区 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Ấp, Bắc胜利遗址区) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `de` | 🔵 LOW | `blocks[10]` | các bộ Tam tạng bằng tiếng Thái Lan, Campuchia và tiếng Anh | Sammlungen des Tripitaka in thailändischer, khmerer und englischer Sprache | `grammar` | 'khmerer' is not a valid German adjective. | Change to 'in thailändischer, kambodschanischer und englischer Sprache' or 'in Thai, Khmer und Englisch'. |
| `ja` | 🔵 LOW | `title` | Pháp Bảo Tự - Theravāda - Đồng Tháp \| Deep Culture | パープバオ寺 - テーラワーダ - ドンタップ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Pháp Bảo Tự - Theravāda - Đồng Tháp \| Deep Culture | 법보사 - 상좌부 불교 - 동탑 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
