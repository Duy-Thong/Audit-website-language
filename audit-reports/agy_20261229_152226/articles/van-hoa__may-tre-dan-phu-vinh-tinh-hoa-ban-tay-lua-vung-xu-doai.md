# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/may-tre-dan-phu-vinh-tinh-hoa-ban-tay-lua-vung-xu-doai`

- **Route:** `/van-hoa/may-tre-dan-phu-vinh-tinh-hoa-ban-tay-lua-vung-xu-doai`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/may-tre-dan-phu-vinh-tinh-hoa-ban-tay-lua-vung-xu-doai
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__may-tre-dan-phu-vinh-tinh-hoa-ban-tay-lua-vung-xu-doai.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/may-tre-dan-phu-vinh-tinh-hoa-ban-tay-lua-vung-xu-doai | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/may-tre-dan-phu-vinh-tinh-hoa-ban-tay-lua-vung-xu-doai | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/may-tre-dan-phu-vinh-tinh-hoa-ban-tay-lua-vung-xu-doai | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/may-tre-dan-phu-vinh-tinh-hoa-ban-tay-lua-vung-xu-doai | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/may-tre-dan-phu-vinh-tinh-hoa-ban-tay-lua-vung-xu-doai | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/may-tre-dan-phu-vinh-tinh-hoa-ban-tay-lua-vung-xu-doai | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/may-tre-dan-phu-vinh-tinh-hoa-ban-tay-lua-vung-xu-doai | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `blocks[13]` | nhuộm màu từ lá cây sòi, phủ lớp sơn thực vật an toàn | dyed with colors from oak leaves and coated with a safe plant-based lacquer | `MISTRANSLATION` | cây sòi (Chinese tallow tree) is mistranslated as oak (confusing sòi with sồi). | Replace oak leaves with tallow tree leaves. |
| `en` | 🟡 MEDIUM | `blocks[8]` | những vật dụng sinh hoạt bình dị phục vụ đời sống nông nghiệp như rổ, rá, làn, rế, dần, sàng | simple household items for agricultural life such as baskets, winnowing trays, hampers, pot scrubbers, sieves... | `MISTRANSLATION` | rế (woven pot trivet/stand) is mistranslated as pot scrubbers. | Replace pot scrubbers with pot trivets. |
| `ja` | 🟡 MEDIUM | `blocks[13]` | nhuộm màu từ lá cây sòi, phủ lớp sơn thực vật an toàn | シイの木の葉から採った染料で染色され、安全な植物性塗料でコーティングされます | `MISTRANSLATION` | cây sòi (Chinese tallow tree) is mistranslated as シイの木 (chinquapin, confusing sòi with sồi). | Replace シイの木の葉 with ナンキンハゼの葉. |
| `ja` | 🟡 MEDIUM | `blocks[8]` | những vật dụng sinh hoạt bình dị phục vụ đời sống nông nghiệp như rổ, rá, làn, rế, dần, sàng | 農業生活に役立つ籠、ざる、かご、せいろ、ふるい、篩などの素朴な日用品 | `MISTRANSLATION` | rế (woven pot trivet) is mistranslated as せいろ (bamboo steamer). | Replace せいろ with 鍋敷き. |
| `ko` | 🟡 MEDIUM | `blocks[8]` | những vật dụng sinh hoạt bình dị phục vụ đời sống nông nghiệp như rổ, rá, làn, rế, dần, sàng | 소박한 생활용품인 바구니, 채반, 광주리, 밥상 덮개, 키, 체 | `MISTRANSLATION` | rế (woven pot trivet) is mistranslated as 밥상 덮개 (table cover). | Replace 밥상 덮개 with 냄비 받침. |
| `zh` | 🟡 MEDIUM | `blocks[13]` | nhuộm màu từ lá cây sòi, phủ lớp sơn thực vật an toàn | 或用栎树叶染色，再涂覆安全的植物漆 | `MISTRANSLATION` | cây sòi (Chinese tallow tree) is mistranslated as 栎树 (oak, confusing sòi with sồi). | Replace 栎树叶 with 乌桕叶. |
| `zh` | 🟡 MEDIUM | `blocks[8]` | những vật dụng sinh hoạt bình dị phục vụ đời sống nông nghiệp như rổ, rá, làn, rế, dần, sàng | 制作筐、箩、篮、笊篱、簸箕、筛子等日常器具 | `MISTRANSLATION` | rế (woven pot trivet) is mistranslated as 笊篱 (strainer/skimmer). | Replace 笊篱 with 锅垫. |
| `zh` | 🟡 MEDIUM | `title, h1, headings[0], blocks[2]` | Mây tre đan Phú Vinh - tinh hoa bàn tay lụa vùng xứ Đoài | 富荣竹藤编织——Đoài地区丝绸之手的精华 | `LEFTOVER_VIETNAMESE` | Leftover Vietnamese 'Đoài' in Chinese title/heading (elsewhere translated as 兑地). | Replace Đoài地区 with 兑地. |
