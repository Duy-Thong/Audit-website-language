# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ho-chi-minh/chua-hue-nghiem`

- **Route:** `/van-hoa/ho-chi-minh/chua-hue-nghiem`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ho-chi-minh/chua-hue-nghiem
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ho-chi-minh__chua-hue-nghiem.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/chua-hue-nghiem | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ho-chi-minh/chua-hue-nghiem | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ho-chi-minh/chua-hue-nghiem | 🟡 MEDIUM | 4 | 0 | 3 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ho-chi-minh/chua-hue-nghiem | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/chua-hue-nghiem | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ho-chi-minh/chua-hue-nghiem | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ho-chi-minh/chua-hue-nghiem | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `blocks[10]` | tượng Phật A Di Đà bằng gỗ giáng hương cao khoảng 8 m, nặng 16 tấn. | die Statue des Buddha Amitabha aus Adlerholz mit einer Höhe von etwa 8 m und einem Gewicht von 16 Tonnen. | `mistranslation` | 'gỗ giáng hương' (padauk/rosewood) is mistranslated as 'Adlerholz' (agarwood). | die Statue des Buddha Amitabha aus Padaukholz (Giáng-Hương-Holz) mit einer Höhe von etwa 8 m und einem Gewicht von 16 Tonnen. |
| `de` | 🟡 MEDIUM | `blocks[7]` | Trường Trung đẳng Phật học chuyên khoa | Schule für höhere buddhistische Fachstudien | `mistranslation` | 'Trung đẳng' (intermediate/secondary level) is mistranslated as 'höhere' (higher level). | Mittelschule für buddhistische Fachstudien |
| `en` | 🟡 MEDIUM | `blocks[10]` | tượng Phật A Di Đà bằng gỗ giáng hương cao khoảng 8 m, nặng 16 tấn. | the Amitabha Buddha statue made of agarwood, about 8 m tall and weighing 16 tons. | `mistranslation` | 'gỗ giáng hương' (padauk/rosewood, Pterocarpus macrocarpus) is mistranslated as 'agarwood' (trầm hương). | the Amitabha Buddha statue made of padauk wood (giáng hương), about 8 m tall and weighing 16 tons. |
| `en` | 🟡 MEDIUM | `blocks[7]` | Trường Trung đẳng Phật học chuyên khoa, Phật học viện Huệ Nghiêm và Viện Cao đẳng Phật học Huệ Nghiêm. | Truong Trung dang Phat hoc chuyen khoa, Phat hoc vien Hue Nghiem, and Vien Cao dang Phat hoc Hue Nghiem. | `untranslated_term` | The three Buddhist school/institute names are left untranslated in Vietnamese (without diacritics) instead of English. | Intermediate Specialized Buddhist School, Hue Nghiem Buddhist Institute, and Hue Nghiem Buddhist College. |
| `fr` | 🟡 MEDIUM | `blocks[7]` | Trường Trung đẳng Phật học chuyên khoa | École supérieure de bouddhisme spécialisée | `mistranslation` | 'Trung đẳng' (intermediate/secondary level) is mistranslated as 'supérieure' (higher/tertiary level). | École secondaire spécialisée d'études bouddhiques |
| `ja` | 🟡 MEDIUM | `blocks[10]` | tượng Phật A Di Đà bằng gỗ giáng hương cao khoảng 8 m, nặng 16 tấn. | 高さ約8メートル、重さ16トンの沈香木（ザンフオン）製阿弥陀仏像 | `mistranslation` | 'gỗ giáng hương' (padauk/rosewood) is mistranslated as '沈香木' (agarwood). | 高さ約8メートル、重さ16トンのカリン木（ザンフオン）製阿弥陀仏像 |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Việt Nam Quốc Tự | Việt Nam Quốc Tự | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Việt, Quốc, Tự) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Miếu Bà Thiên Hậu - Hội quán Tuệ Thành | Miếu Bà Thiên Hậu - Hội quán Tuệ Thành | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Miếu, Hậu, Hội, Tuệ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[10]` | tượng Phật A Di Đà bằng gỗ giáng hương cao khoảng 8 m, nặng 16 tấn. | 높이 약 8m, 무게 16톤의 침향목 아미타불상 | `mistranslation` | 'gỗ giáng hương' (padauk/rosewood) is mistranslated as '침향목' (agarwood). | 높이 약 8m, 무게 16톤의 장미목(잔흐엉 목재) 아미타불상 |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Việt Nam Quốc Tự | Việt Nam Quốc Tự | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Việt, Quốc, Tự) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Miếu Bà Thiên Hậu - Hội quán Tuệ Thành | Miếu Bà Thiên Hậu - Hội quán Tuệ Thành | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Miếu, Hậu, Hội, Tuệ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[10]` | tượng Phật A Di Đà bằng gỗ giáng hương cao khoảng 8 m, nặng 16 tấn. | 高约8米、重16吨的檀香木阿弥陀佛像。 | `mistranslation` | 'gỗ giáng hương' (padauk/rosewood, 花梨木) is mistranslated as '檀香木' (sandalwood). | 高约8米、重16吨的花梨木（降香木）阿弥陀佛像。 |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Việt Nam Quốc Tự | Việt Nam Quốc Tự | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Việt, Quốc, Tự) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Miếu Bà Thiên Hậu - Hội quán Tuệ Thành | Miếu Bà Thiên Hậu - Hội quán Tuệ Thành | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Miếu, Hậu, Hội, Tuệ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `ko` | 🔵 LOW | `title` | Chùa Huệ Nghiêm - Hồ Chí Minh \| Deep Culture | 후에응히엠 사원 - 호치민시 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
