# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-thap/khu-tuong-niem-nguyen-sinh-sac`

- **Route:** `/van-hoa/dong-thap/khu-tuong-niem-nguyen-sinh-sac`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-thap/khu-tuong-niem-nguyen-sinh-sac
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-thap__khu-tuong-niem-nguyen-sinh-sac.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/khu-tuong-niem-nguyen-sinh-sac | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-thap/khu-tuong-niem-nguyen-sinh-sac | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-thap/khu-tuong-niem-nguyen-sinh-sac | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-thap/khu-tuong-niem-nguyen-sinh-sac | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/khu-tuong-niem-nguyen-sinh-sac | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-thap/khu-tuong-niem-nguyen-sinh-sac | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-thap/khu-tuong-niem-nguyen-sinh-sac | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `ja` | 🟡 MEDIUM | `blocks[10]` | xay lúa, giã gạo, nghề rèn hay đờn ca tài tử. | 籾摺り、餅つき、鍛冶、あるいは素人音楽演奏などの活動が見られます。 | `mistranslation` | 'giã gạo' (pounding/husking rice) is mistranslated as '餅つき' (mochi pounding, making rice cakes). **→ Gợi ý:** Replace '餅つき' with '精米' or '米つき'. |
| `ja` | 🟡 MEDIUM | `blocks[11]` | Khu di tích Nguyễn Sinh Sắc hiện là một trong những “địa chỉ đỏ” tiêu biểu của Đồng Tháp. | グエン・シン・サック遺跡は、現在ドンタップを代表する「赤い地址」の一つとなっています。 | `mistranslation` | '地址' is a Chinese word/calque for 'địa chỉ', unnatural in Japanese; 'địa chỉ đỏ' means a revolutionary/patriotic landmark. **→ Gợi ý:** Replace '「赤い地址」' with '「革命ゆかりの地」' or '「歴史的聖地」'. |
| `de` | 🔵 LOW | `blocks[5]` | được xếp hạng Di tích quốc gia đặc biệt | als nationales Sondendenkmal eingestuft | `typo` | Spelling error in German compound noun: 'Sondendenkmal' instead of 'Sonderdenkmal'. **→ Gợi ý:** Change 'Sondendenkmal' to 'Sonderdenkmal'. |
| `fr` | 🔵 LOW | `headings[12]` | Chùa Bửu Lâm - Chùa Tổ | Pagode Bửu Lâm - Pagode Tổ | `untranslated_term` | 'Tổ' in 'Chùa Tổ' (Ancestral Pagoda) is left untranslated in French. **→ Gợi ý:** Translate as 'Pagode Bửu Lâm - Pagode des Patriarches' or 'Pagode ancestrale'. |
