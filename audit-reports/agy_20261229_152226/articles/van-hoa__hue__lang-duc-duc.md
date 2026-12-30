# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hue/lang-duc-duc`

- **Route:** `/van-hoa/hue/lang-duc-duc`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hue/lang-duc-duc
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hue__lang-duc-duc.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hue/lang-duc-duc | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hue/lang-duc-duc | 🟡 MEDIUM | 4 | 0 | 3 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hue/lang-duc-duc | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hue/lang-duc-duc | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hue/lang-duc-duc | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hue/lang-duc-duc | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hue/lang-duc-duc | 🟡 MEDIUM | 2 | 0 | 1 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟡 MEDIUM | `blocks[6], blocks[10], blocks[12]` | xây điện Long Ân... khu tẩm điện... | construir el điện Long Ân... el área del tẩm điện... | `leftover_vietnamese` | Sót danh từ chung tiếng Việt 'điện' và 'tẩm điện' trong câu tiếng Tây Ban Nha. | el palacio Long Ân / el área de los santuarios |
| `ja` | 🟡 MEDIUM | `blocks[4]` | Nằm tại số 8 đường Duy Tân, phường An Cựu, thành phố Huế, Lăng Dục Đức – An Lăng là một công trình có lịch sử đặc biệt t | 「フエ市An Cựu坊Duy Tân通り8番地に位置する育徳帝陵 – 安陵は、阮朝の陵墓システムの中で特別な歴史を持つ建造物です。孝陵の壮大さや応陵の精巧さを持たない安陵は、簡素な建築と、育徳帝、成泰帝、維新帝という三世代の皇帝にまつわる物 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: Cựu坊Duy | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `ja` | 🟡 MEDIUM | `blocks[8]` | Quần thể An Lăng được tổ chức thành hai khu vực chính: khu lăng mộ và khu tẩm điện, nằm cách nhau khoảng hơn 50 m và đều | 安陵の複合体は、陵墓区域と寝殿区域の二つの主要な区域に分かれており、互いに約50メートル以上離れ、いずれも城壁に囲まれています。古い地籍によれば、全体の面積は約56,144平方メートルで、大小約20の建造物があります。陵は北西を向き、前面に | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: 安陵の複合体は、陵墓区域と寝殿区域の二つの主要な区域に分かれており、互いに約50メートル以上離れ、いずれも城壁に囲まれています。古い地籍によれば、全体の面積は約56,144平方メートルで、大小約20の建造物があります。陵は北西を向き、前面にPhước, Quảの丘を案山とし、後方にTam, Thai山を後案とし、前面のMụ, Niệmの小川が景観構... | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `ja` | 🟡 MEDIUM | `blocks[9]` | Khu lăng mộ có diện tích khoảng 3.445 m². Qua cổng tam quan là sân Bái Đình – một không gian khá giản dị, không có hệ th | 陵墓区域の面積は約3,445平方メートルです。三関門を通ると拝庭があり、他の多くの阮朝皇帝陵にあるような石造の文官、武官、霊獣の像はない、かなり簡素な空間です。その奥にはHuỳnh Ốcがあり、方形亭の形式を持つ小さな建造物で、黄色瑠璃瓦の | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: Ốcがあり、方形亭の形式を持つ小さな建造物で、黄色瑠璃瓦の屋根を持ち、陵の中心区域を示しています。規模と装飾の節制により、安陵は皇帝が在位中に建てた他の山陵とは大きく異なる静謐な趣を持っています。 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `de` | 🔵 LOW | `blocks[4]` | Dục Đức, Thành Thái và Duy Tân. Khám Phá Huế | Dục Đức, Thành Thái und Duy Tân. Khám Phá Huế | `leftover_vietnamese` | Cụm từ tiếng Việt 'Khám Phá Huế' ở cuối đoạn bị sót chưa dịch. | Huế entdecken (hoặc bỏ cụm từ thừa) |
| `en` | 🔵 LOW | `blocks[4]` | Dục Đức, Thành Thái và Duy Tân. Khám Phá Huế | Dục Đức, Thành Thái, and Duy Tân. Khám Phá Huế | `leftover_vietnamese` | Cụm từ tiếng Việt 'Khám Phá Huế' ở cuối đoạn bị sót chưa dịch. | Explore Hue (hoặc bỏ cụm từ thừa) |
| `es` | 🔵 LOW | `blocks[4]` | Dục Đức, Thành Thái và Duy Tân. Khám Phá Huế | Dục Đức, Thành Thái y Duy Tân. Khám Phá Huế | `leftover_vietnamese` | Cụm từ tiếng Việt 'Khám Phá Huế' ở cuối đoạn bị sót chưa dịch. | Explorar Huế (hoặc bỏ cụm từ thừa) |
| `fr` | 🔵 LOW | `blocks[4]` | Dục Đức, Thành Thái và Duy Tân. Khám Phá Huế | Dục Đức, Thành Thái et Duy Tân. Khám Phá Huế | `leftover_vietnamese` | Cụm từ tiếng Việt 'Khám Phá Huế' ở cuối đoạn bị sót chưa dịch. | Découvrir Hué (hoặc bỏ cụm từ thừa) |
| `ja` | 🔵 LOW | `blocks[4]` | Dục Đức, Thành Thái và Duy Tân. Khám Phá Huế | 育徳帝、成泰帝、維新帝という三世代の皇帝にまつわる物語で印象的です。Khám Phá Huế | `leftover_vietnamese` | Cụm từ tiếng Việt 'Khám Phá Huế' ở cuối đoạn bị sót chưa dịch. | フエを探検 (hoặc bỏ cụm từ thừa) |
