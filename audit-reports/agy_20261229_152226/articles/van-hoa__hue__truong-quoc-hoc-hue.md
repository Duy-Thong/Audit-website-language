# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hue/truong-quoc-hoc-hue`

- **Route:** `/van-hoa/hue/truong-quoc-hoc-hue`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hue/truong-quoc-hoc-hue
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hue__truong-quoc-hoc-hue.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hue/truong-quoc-hoc-hue | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hue/truong-quoc-hoc-hue | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hue/truong-quoc-hoc-hue | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hue/truong-quoc-hoc-hue | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hue/truong-quoc-hoc-hue | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hue/truong-quoc-hoc-hue | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hue/truong-quoc-hoc-hue | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `headings[8]` | Nhà lưu niệm thời niên thiếu của Chủ tịch Hồ Chí Minh tại đường Mai Thúc Loan | マイルアン・トゥック・ロアン通りにあるホー・チ・ミン主席の少年時代の記念館 | `wrong_name` | Phiên âm sai tên đường "Mai Thúc Loan" thành "マイルアン・トゥック・ロアン" (thừa âm "ルアン"), tương tự ở blocks[21]. | マイ・トゥック・ロアン通りにあるホー・チ・ミン主席の少年時代の記念館 |
| `de` | 🟡 MEDIUM | `blocks[6]` | với những khối nhà đỏ sẫm, cửa cao, hành lang dài | mit seinen dunkelroten Gebäudeblöcken, hohen Fenstern, langen Korridoren | `mistranslation` | Dịch sai "cửa cao" (cửa đi) thành "hohen Fenstern" (cửa sổ cao). | mit seinen dunkelroten Gebäudeblöcken, hohen Türen, langen Korridoren |
| `es` | 🟡 MEDIUM | `blocks[6]` | chủ yếu là những dãy nhà tranh được cải tạo từ doanh trại cũ. | principalmente casas de bambú reformadas de antiguos cuarteles. | `mistranslation` | Dịch sai "nhà tranh" (nhà lợp tranh) thành "casas de bambú" (nhà tre). | principalmente pabellones con techo de paja reformados de antiguos cuarteles. |
| `fr` | 🟡 MEDIUM | `blocks[6]` | với những khối nhà đỏ sẫm, cửa cao, hành lang dài | avec ses blocs de bâtiments rouge foncé, ses hautes fenêtres, ses longs couloirs | `mistranslation` | Dịch sai "cửa cao" (cửa đi) thành "hautes fenêtres" (cửa sổ cao). | avec ses blocs de bâtiments rouge foncé, ses hautes portes, ses longs couloirs |
| `ko` | 🟡 MEDIUM | `blocks[6]` | với những khối nhà đỏ sẫm, cửa cao, hành lang dài | 짙은 붉은색 건물, 높은 창, 긴 복도 | `mistranslation` | Dịch sai "cửa cao" (cửa đi cao) thành "높은 창" (cửa sổ cao). | 짙은 붉은색 건물, 높은 문, 긴 복도 |
| `fr` | 🔵 LOW | `blocks[5]` | đây là một trường Pháp – Việt quan trọng ở Trung Kỳ | il s'agissait d'une importante école franco-vietnamienne en Annam centrale | `grammar` | Sai giống tính từ: "Annam" là danh từ giống đực, phải dùng "central" thay vì "centrale" (tương tự ở blocks[8]). | en Annam central |
