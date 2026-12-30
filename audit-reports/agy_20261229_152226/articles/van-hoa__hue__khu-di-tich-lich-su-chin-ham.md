# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hue/khu-di-tich-lich-su-chin-ham`

- **Route:** `/van-hoa/hue/khu-di-tich-lich-su-chin-ham`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hue/khu-di-tich-lich-su-chin-ham
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hue__khu-di-tich-lich-su-chin-ham.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hue/khu-di-tich-lich-su-chin-ham | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hue/khu-di-tich-lich-su-chin-ham | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hue/khu-di-tich-lich-su-chin-ham | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hue/khu-di-tich-lich-su-chin-ham | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hue/khu-di-tich-lich-su-chin-ham | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hue/khu-di-tich-lich-su-chin-ham | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hue/khu-di-tich-lich-su-chin-ham | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks[5]` | Sau cuộc đảo chính Pháp của Nhật ngày 9/3/1945 | Nach dem französischen Staatsstreich durch Japan am 9. März 1945 | `mistranslation` | Dịch 'französischen Staatsstreich durch Japan' làm sai nghĩa chủ thể thực hiện đảo chính (Nhật đảo chính Pháp). | Nach dem japanischen Staatsstreich gegen die Franzosen am 9. März 1945 |
| `es` | 🟠 HIGH | `blocks[5]` | Sau cuộc đảo chính Pháp của Nhật ngày 9/3/1945 | Tras el golpe francés de Japón el 9 de marzo de 1945 | `mistranslation` | Dịch 'golpe francés de Japón' làm sai nghĩa lịch sử (Nhật đảo chính Pháp). | Tras el golpe japonés contra los franceses el 9 de marzo de 1945 |
| `fr` | 🟠 HIGH | `blocks[5]` | Sau cuộc đảo chính Pháp của Nhật ngày 9/3/1945 | Après le coup d'État français par le Japon le 9 mars 1945 | `mistranslation` | Dịch máy 'coup d'État français par le Japon' gây hiểu nhầm là đảo chính của Pháp, đúng là đảo chính của Nhật lật đổ Pháp. | Après le coup de force japonais contre les Français le 9 mars 1945 |
| `ja` | 🟡 MEDIUM | `blocks[11]` | Ngày 16/12/1993, Chín Hầm cùng ngôi nhà của Ngô Đình Cẩn ở khu vực lân cận được xếp hạng Di tích lịch sử văn hóa cấp quố | 1993年12月16日、チン・ハムと近隣のゴ・ディン・カンの家は、決定番号2015/VH-QĐにより、「チン・ハム区域とゴ・ディン・カン邸宅の罪悪記念歴史遺跡」という名称で国家レベルの歴史文化遺跡に指定されました。この指定は、歴史的証拠を保 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: 1993年12月16日、チン・ハムと近隣のゴ・ディン・カンの家は、決定番号2015/VH-QĐにより、「チン・ハム区域とゴ・ディン・カン邸宅の罪悪記念歴史遺跡」という名称で国家レベルの歴史文化遺跡に指定されました。この指定は、歴史的証拠を保存し、20世紀の国の激動について後世を教育する上でのこの場所の意義を確認するものです。 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `ko` | 🟡 MEDIUM | `blocks[11]` | Ngày 16/12/1993, Chín Hầm cùng ngôi nhà của Ngô Đình Cẩn ở khu vực lân cận được xếp hạng Di tích lịch sử văn hóa cấp quố | 1993년 12월 16일, 찐함과 인근 지역에 있는 응오딘깐의 집은 결정 제2015/VH-QĐ에 따라 ‘찐함 지역과 응오딘깐의 집의 악행 기념 역사 유적’이라는 이름으로 국가급 역사문화 유적으로 지정되었습니다. 이 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: 제2015/VH-QĐ에 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `ko` | 🟡 MEDIUM | `blocks[4]` | phường An Cựu, thành phố Huế | 후에시 안끄우坊 | `mixed_script` | Trộn chữ Hán '坊' vào giữa câu tiếng Hàn (Hangul). | 후에시 안끄우방 |
| `zh` | 🟡 MEDIUM | `blocks[11]` | Ngày 16/12/1993, Chín Hầm cùng ngôi nhà của Ngô Đình Cẩn ở khu vực lân cận được xếp hạng Di tích lịch sử văn hóa cấp quố | 1993年12月16日，九窖及附近吴廷瑾的住宅根据第2015/VH-QĐ号决定被列为国家级历史文化遗迹，名称为“九窖区域及吴廷瑾住宅罪恶纪念历史遗迹”。这一评级确认了该地点在保存历史证据和教育后代了解二十世纪国家动荡方面的意义。 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: 1993年12月16日，九窖及附近吴廷瑾的住宅根据第2015/VH-QĐ号决定被列为国家级历史文化遗迹，名称为“九窖区域及吴廷瑾住宅罪恶纪念历史遗迹”。这一评级确认了该地点在保存历史证据和教育后代了解二十世纪国家动荡方面的意义。 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
