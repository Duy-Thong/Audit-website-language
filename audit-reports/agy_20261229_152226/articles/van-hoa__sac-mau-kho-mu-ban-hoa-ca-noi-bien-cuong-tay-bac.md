# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/sac-mau-kho-mu-ban-hoa-ca-noi-bien-cuong-tay-bac`

- **Route:** `/van-hoa/sac-mau-kho-mu-ban-hoa-ca-noi-bien-cuong-tay-bac`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/sac-mau-kho-mu-ban-hoa-ca-noi-bien-cuong-tay-bac
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__sac-mau-kho-mu-ban-hoa-ca-noi-bien-cuong-tay-bac.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/sac-mau-kho-mu-ban-hoa-ca-noi-bien-cuong-tay-bac | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/sac-mau-kho-mu-ban-hoa-ca-noi-bien-cuong-tay-bac | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/sac-mau-kho-mu-ban-hoa-ca-noi-bien-cuong-tay-bac | 🟠 HIGH | 3 | 3 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/sac-mau-kho-mu-ban-hoa-ca-noi-bien-cuong-tay-bac | 🟠 HIGH | 2 | 1 | 0 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/sac-mau-kho-mu-ban-hoa-ca-noi-bien-cuong-tay-bac | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/sac-mau-kho-mu-ban-hoa-ca-noi-bien-cuong-tay-bac | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/sac-mau-kho-mu-ban-hoa-ca-noi-bien-cuong-tay-bac | 🟠 HIGH | 3 | 2 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `blocks` | Sinh sống lâu đời ở vùng núi Tây Bắc và Bắc Trung Bộ, người Khơ Mú có đời sống văn hóa gắn liền với nương rẫy... | (missing vi.blocks[4]; en.blocks has 34 items vs 35 in vi) | `array_mismatch` | Missing the intro paragraph (vi.blocks[4]); en.blocks[4] jumps directly to the first section heading. | Translate and insert vi.blocks[4] at en.blocks[4]. |
| `es` | 🟠 HIGH | `blocks` | Sinh sống lâu đời ở vùng núi Tây Bắc và Bắc Trung Bộ, người Khơ Mú có đời sống văn hóa gắn liền với nương rẫy... | (missing vi.blocks[4]; es.blocks has 34 items vs 35 in vi) | `array_mismatch` | Missing the intro paragraph (vi.blocks[4]); es.blocks[4] jumps directly to the first section heading. | Translate and insert vi.blocks[4] at es.blocks[4]. |
| `es` | 🟠 HIGH | `blocks[19]` | Trang phục truyền thống của người Khơ Mú có nhiều nét tương đồng với người Thái | El traje tradicional de los Khơ Mú comparte muchos rasgos con el de los tailandeses | `cultural_term` | 'người Thái' (the Thái ethnic group of Vietnam) is mistranslated as 'los tailandeses' (people of Thailand). | El traje tradicional de los Khơ Mú comparte muchos rasgos con el del pueblo thái |
| `fr` | 🟠 HIGH | `blocks` | Sinh sống lâu đời ở vùng núi Tây Bắc và Bắc Trung Bộ, người Khơ Mú có đời sống văn hóa gắn liền với nương rẫy... | (missing vi.blocks[4]; fr.blocks has 34 items vs 35 in vi) | `array_mismatch` | Missing the intro paragraph (vi.blocks[4]); fr.blocks[4] jumps directly to the first section heading. | Translate and insert vi.blocks[4] at fr.blocks[4]. |
| `ja` | 🟠 HIGH | `blocks` | Sinh sống lâu đời ở vùng núi Tây Bắc và Bắc Trung Bộ, người Khơ Mú có đời sống văn hóa gắn liền với nương rẫy... | (missing vi.blocks[4]; ja.blocks has 34 items vs 35 in vi) | `array_mismatch` | Missing the intro paragraph (vi.blocks[4]); ja.blocks[4] jumps directly to the first section heading. | Translate and insert vi.blocks[4] at ja.blocks[4]. |
| `ko` | 🟠 HIGH | `blocks` | Sinh sống lâu đời ở vùng núi Tây Bắc và Bắc Trung Bộ, người Khơ Mú có đời sống văn hóa gắn liền với nương rẫy... | (missing vi.blocks[4]; ko.blocks has 34 items vs 35 in vi) | `array_mismatch` | Missing the intro paragraph (vi.blocks[4]); ko.blocks[4] jumps directly to the first section heading. | Translate and insert vi.blocks[4] at ko.blocks[4]. |
| `ko` | 🟠 HIGH | `blocks[27]` | dàn nhạc cụ phong phú gồm sáo, khèn bè, đàn môi, ống tre, cồng và chiêng. | 피리, 캔베, 입춤, 대나무 통, 징과 꽹과리로 구성된 풍부한 악기 편성이다. | `mistranslation` | 'đàn môi' (jaw harp) is mistranslated as '입춤' (mouth dance). | 피리, 캔베, 구금(단모이), 대나무 통, 징과 꽹과리로 구성된 풍부한 악기 편성이다. |
| `ko` | 🟠 HIGH | `blocks[5]` | Người Khơ Mú còn có tên tự gọi là Kmụ hoặc Kưm Mụ | 크머(Khơ Mú)족은 스스로를 끄무(Kmụ) 또는 끄음 무(Kưm Mụ) 라고 부르며 | `cultural_term` | 'Khơ Mú' (Khmu ethnic group) is mistranslated as '크머' (Khmer) across description and blocks[5..24]. | 크무(Khơ Mú)족은 스스로를 끄무(Kmụ) 또는 끄음 무(Kưm Mụ)라고 부르며 |
| `zh` | 🟠 HIGH | `blocks` | Sinh sống lâu đời ở vùng núi Tây Bắc và Bắc Trung Bộ, người Khơ Mú có đời sống văn hóa gắn liền với nương rẫy... | (missing vi.blocks[4]; zh.blocks has 34 items vs 35 in vi) | `array_mismatch` | Missing the intro paragraph (vi.blocks[4]); zh.blocks[4] jumps directly to the first section heading. | Translate and insert vi.blocks[4] at zh.blocks[4]. |
| `es` | 🟡 MEDIUM | `blocks[25]` | Hòa nhịp cùng múa hát trong dịp lễ, Tết, cưới hỏi hay mừn | Al compás de las danzas y los cantos en las festividades, el Tết, las bodas o las celebraciones de | `incomplete_translation` | Sentence ends abruptly at 'de' due to the truncated Vietnamese source. | Complete with 'casa nueva.' or remove the incomplete trailing clause. |
| `fr` | 🟡 MEDIUM | `blocks[25]` | Hòa nhịp cùng múa hát trong dịp lễ, Tết, cưới hỏi hay mừn | Accompagnant les danses et les chants lors des fêtes, du Tết, des mariages ou des mừn | `untranslated_fragment` | Leftover truncated Vietnamese word 'mừn' at the end of the French sentence. | Remove the truncated fragment or complete it as 'pendaisons de crémaillère' (matching blocks[27]). |
| `zh` | 🔵 LOW | `blocks[25]` | múa ống tre, ống nứa ( Tẹ ôm đing ), ... và múa sạp ( Tẹ khiêps ). | 如竹筒舞、竹竿舞（ Tẹ ôm đing ）、... 和竹竿舞（ Tẹ khiêps ）。 | `mistranslation` | Both 'múa ống tre, ống nứa' and 'múa sạp' are translated as '竹竿舞', and the ending sentence from blocks[27] is duplicated. | Distinguish '竹筒舞（Tẹ ôm đing）' and '竹竿舞（Tẹ khiêps）', and remove the duplicated ending sentence. |
