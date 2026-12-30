# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hue/truong-quoc-hoc-hue`

- **Route:** `/van-hoa/hue/truong-quoc-hoc-hue`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hue/truong-quoc-hoc-hue
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hue__truong-quoc-hoc-hue.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hue/truong-quoc-hoc-hue | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hue/truong-quoc-hoc-hue | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hue/truong-quoc-hoc-hue | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hue/truong-quoc-hoc-hue | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hue/truong-quoc-hoc-hue | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hue/truong-quoc-hoc-hue | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hue/truong-quoc-hoc-hue | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `blocks[6]` | với những khối nhà đỏ sẫm, cửa cao, hành lang dài | mit seinen dunkelroten Gebäudeblöcken, hohen Fenstern, langen Korridoren | `mistranslation` | Dịch sai "cửa cao" (cửa đi) thành "hohen Fenstern" (cửa sổ cao). | mit seinen dunkelroten Gebäudeblöcken, hohen Türen, langen Korridoren |
| `es` | 🟡 MEDIUM | `blocks[6]` | chủ yếu là những dãy nhà tranh được cải tạo từ doanh trại cũ. | principalmente casas de bambú reformadas de antiguos cuarteles. | `mistranslation` | Dịch sai "nhà tranh" (nhà lợp tranh) thành "casas de bambú" (nhà tre). | principalmente pabellones con techo de paja reformados de antiguos cuarteles. |
| `fr` | 🟡 MEDIUM | `blocks[6]` | với những khối nhà đỏ sẫm, cửa cao, hành lang dài | avec ses blocs de bâtiments rouge foncé, ses hautes fenêtres, ses longs couloirs | `mistranslation` | Dịch sai "cửa cao" (cửa đi) thành "hautes fenêtres" (cửa sổ cao). | avec ses blocs de bâtiments rouge foncé, ses hautes portes, ses longs couloirs |
| `ja` | 🟡 MEDIUM | `blocks[9]` | Năm 1990, nhân kỷ niệm 100 năm ngày sinh Chủ tịch Hồ Chí Minh, tượng Nguyễn Tất Thành được dựng tại vị trí trung tâm của | 1990年、ホー・チ・ミン主席生誕100周年を記念して、グエン・タット・タインの像が学校の中心に建立され、ここで学んだ特別な生徒を偲ぶ節目となりました。また同年、国学高等学校の敷地は、1990年3月26日付決定第298/VH-QĐにより、文 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: 1990年、ホー・チ・ミン主席生誕100周年を記念して、グエン・タット・タインの像が学校の中心に建立され、ここで学んだ特別な生徒を偲ぶ節目となりました。また同年、国学高等学校の敷地は、1990年3月26日付決定第298/VH-QĐにより、文化情報省によって国家歴史遺跡に認定されました。 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `ko` | 🟡 MEDIUM | `blocks[6]` | với những khối nhà đỏ sẫm, cửa cao, hành lang dài | 짙은 붉은색 건물, 높은 창, 긴 복도 | `mistranslation` | Dịch sai "cửa cao" (cửa đi cao) thành "높은 창" (cửa sổ cao). | 짙은 붉은색 건물, 높은 문, 긴 복도 |
| `ko` | 🟡 MEDIUM | `blocks[9]` | Năm 1990, nhân kỷ niệm 100 năm ngày sinh Chủ tịch Hồ Chí Minh, tượng Nguyễn Tất Thành được dựng tại vị trí trung tâm của | 1990년, 호찌민 주석 탄생 100주년을 기념하여 응우옌 떳타인 동상이 학교 중앙에 세워졌으며, 이곳에서 수학한 특별한 학생을 기억하는 이정표가 되었습니다. 같은 해에 국학원은 1990년 3월 26일 문화-정보부의 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: 제298/VH-QĐ호에 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `zh` | 🟡 MEDIUM | `blocks[9]` | Năm 1990, nhân kỷ niệm 100 năm ngày sinh Chủ tịch Hồ Chí Minh, tượng Nguyễn Tất Thành được dựng tại vị trí trung tâm của | 1990年，值胡志明主席诞辰100周年之际，阮必成雕像被竖立在学校的中心位置，成为纪念这位曾在此学习的特殊学生的标志。同年，国学场遗址根据1990年3月26日第298/VH-QĐ号决定被文化信息部认定为国家级历史遗迹。 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: 1990年，值胡志明主席诞辰100周年之际，阮必成雕像被竖立在学校的中心位置，成为纪念这位曾在此学习的特殊学生的标志。同年，国学场遗址根据1990年3月26日第298/VH-QĐ号决定被文化信息部认定为国家级历史遗迹。 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `fr` | 🔵 LOW | `blocks[5]` | đây là một trường Pháp – Việt quan trọng ở Trung Kỳ | il s'agissait d'une importante école franco-vietnamienne en Annam centrale | `grammar` | Sai giống tính từ: "Annam" là danh từ giống đực, phải dùng "central" thay vì "centrale" (tương tự ở blocks[8]). | en Annam central |
