# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thom-lung-vit-quay-xu-lang-mon-ngon-gay-thuong-nho`

- **Route:** `/van-hoa/thom-lung-vit-quay-xu-lang-mon-ngon-gay-thuong-nho`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thom-lung-vit-quay-xu-lang-mon-ngon-gay-thuong-nho
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thom-lung-vit-quay-xu-lang-mon-ngon-gay-thuong-nho.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thom-lung-vit-quay-xu-lang-mon-ngon-gay-thuong-nho | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thom-lung-vit-quay-xu-lang-mon-ngon-gay-thuong-nho | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thom-lung-vit-quay-xu-lang-mon-ngon-gay-thuong-nho | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thom-lung-vit-quay-xu-lang-mon-ngon-gay-thuong-nho | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thom-lung-vit-quay-xu-lang-mon-ngon-gay-thuong-nho | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thom-lung-vit-quay-xu-lang-mon-ngon-gay-thuong-nho | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thom-lung-vit-quay-xu-lang-mon-ngon-gay-thuong-nho | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `title, h1, headings[0], blocks[2]` | Thơm lừng vịt quay xứ Lạng - món ngon gây thương nhớ | 랍 지방의 향긋한 오리구이 - 그리움을 자아내는 별미 | `wrong_place_name` | 'xứ Lạng' bị dịch sai thành '랍 지방' (Rab/Lap) thay vì '랑 지방' hoặc '랑선 지방' (trong thân bài vẫn dùng '랑(Lạng) 지방'). | Sửa '랍 지방' thành '랑 지방' hoặc '랑선'. |
| `zh` | 🟡 MEDIUM | `blocks[13]` | Trong đời sống người dân xứ Lạng, vịt quay lá mắc mật không chỉ là món ngon đãi khách mỗi dịp lễ, Tết, sum vầy mà còn là | 在谅山人的生活中，大叶山柰烤鸭不仅是节日、春节、团聚时招待客人的美味，更是代代相传的文化之美。从选鸭、采叶到腌制秘诀、控火，一切都凝聚在匠人的巧手与经验中。如今，这道菜已从家庭饭桌走得更远，成为留住游客的特色美食。2021年，谅山大叶山柰烤 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: 在谅山人的生活中，大叶山柰烤鸭不仅是节日、春节、团聚时招待客人的美味，更是代代相传的文化之美。从选鸭、采叶到腌制秘诀、控火，一切都凝聚在匠人的巧手与经验中。如今，这道菜已从家庭饭桌走得更远，成为留住游客的特色美食。2021年，谅山大叶山柰烤鸭荣获越南100大特色菜称号；此前2020年，Hồng | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `zh` | 🟡 MEDIUM | `blocks[8]` | Nằm ở vùng núi biên giới phía Đông Bắc, Lạng Sơn là nơi cộng cư lâu đời của người Tày, Nùng cùng nhiều dân tộc anh em. Đ | 位于东北边境山区，谅山是岱依族、侬族及众多兄弟民族长期共居之地。这里得自然恩赐，有石山、山谷和葱郁森林，出产一种香气独特的调料——大叶山柰，又称mác mật或móc mật。大叶山柰的叶和果早已成为谅山人厨房里的熟悉原料，出现在烤鸭、烤猪 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: mật或móc, mật。大叶山柰的叶和果早已成为谅山人厨房里的熟悉原料，出现在烤鸭、烤猪或传统酸笋辣椒等菜肴中。无人确切知道大叶山柰烤鸭何时出现，只知这道菜已传承多代。据谅山省文化遗产协会主席黄文包先生介绍，这道菜有数百年历史，带有越中文化交融的印记。经过当地人民的巧手与创意，烤鸭技艺结合本土大叶山柰风味，造就了一道充满谅山特色的菜肴——独特余味... | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
