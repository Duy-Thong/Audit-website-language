# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/phu-tho/den-tho-quoc-to-lac-long-quan`

- **Route:** `/van-hoa/phu-tho/den-tho-quoc-to-lac-long-quan`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/phu-tho/den-tho-quoc-to-lac-long-quan
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__phu-tho__den-tho-quoc-to-lac-long-quan.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/den-tho-quoc-to-lac-long-quan | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/phu-tho/den-tho-quoc-to-lac-long-quan | 🟡 MEDIUM | 4 | 0 | 3 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/phu-tho/den-tho-quoc-to-lac-long-quan | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/phu-tho/den-tho-quoc-to-lac-long-quan | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/den-tho-quoc-to-lac-long-quan | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/phu-tho/den-tho-quoc-to-lac-long-quan | 🔵 LOW | 2 | 0 | 0 | 2 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/phu-tho/den-tho-quoc-to-lac-long-quan | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `blocks[7]` | mình khoác long bào | draped in a long robe | `cultural_term_mistranslation` | 'long bào' nghĩa là áo bào thêu rồng (dragon robe), không phải áo dài ('long robe'). | draped in a dragon robe |
| `fr` | 🟡 MEDIUM | `blocks[7]` | mình khoác long bào | le corps revêtu d'un long manteau | `cultural_term_mistranslation` | Dịch nhầm 'long bào' (áo rồng) thành 'long manteau' (áo khoác dài). | le corps revêtu d'une robe impériale (long bào) |
| `fr` | 🟡 MEDIUM | `blocks[8]` | tiêu binh rước Quốc kỳ và cờ Hội | portant le drapeau national et le drapeau de l'Association | `mistranslation` | 'cờ Hội' là cờ lễ hội, bị dịch nhầm thành 'drapeau de l'Association' (cờ của Hiệp hội). | le drapeau national et le drapeau du festival |
| `ja` | 🟡 MEDIUM | `blocks[5]` | Ngôi đền được xây dựng nhằm tưởng niệm và phụng thờ Đức Quốc Tổ Lạc Long Quân, nhân vật giữ vị trí đặc biệt trong hệ thố | この廟は、ベトナム人の共同体の起源に関する伝説体系において特別な位置を占める国祖ラク・ロン・クアンを記念し祀るために建てられた。何世代にもわたり語り継がれてきた神話によれば、ラク・ロン・クアンはÂu Cơと結ばれ、百の卵の袋を生み、それが孵 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: Cơと結ばれ、百の卵の袋を生み、それが孵って百人の子となった。五十人は父に従って海へ下り、五十人は母に従って山へ上った。「龍の子孫、仙の子孫」という物語は、同じ根源を持つという意識とベトナム人の共同体の結束精神に関する深い文化的象徴となっている。 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `ja` | 🟡 MEDIUM | `blocks[7]` | Hậu cung là không gian thờ tự quan trọng nhất của công trình. Tại đây đặt tượng Đức Quốc Tổ Lạc Long Quân bằng đồng nguy | 後宮はこの建造物の最も重要な祭祀空間である。ここには、高さ1.98メートル、重さ約1.5トンの一体鋳造の銅製国祖ラク・ロン・クアン像が、玉座に座した姿勢で安置されている。像は伝統的な様式で造形され、頭には鳥の羽の冠を戴き、身には龍袍をまとい | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: địa」の大額によって際立ち、祭祀殿の厳粛な趣を形作っている。 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `ja` | 🟡 MEDIUM | `blocks[9]` | Cùng với Đền thờ Tổ Mẫu Âu Cơ trên núi Vặn và hệ thống đền thờ các Vua Hùng trên núi Nghĩa Lĩnh, Đền thờ Quốc Tổ Lạc Lon | ヴァン山の祖母Âu Cơ廟およびギア・リンの山のフン王諸廟の体系とともに、国祖ラク・ロン・クアン廟は、フン王祠歴史遺跡群における根源を記念する空間を完成させるのに寄与している。「龍の子孫、仙の子孫」の伝説、伝統的な祭祀建築、および毎年の記念 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: Cơ廟およびギア・リンの山のフン王諸廟の体系とともに、国祖ラク・ロン・クアン廟は、フン王祠歴史遺跡群における根源を記念する空間を完成させるのに寄与している。「龍の子孫、仙の子孫」の伝説、伝統的な祭祀建築、および毎年の記念儀礼の組み合わせにより、この廟は始祖の地への旅路における重要な地点となり、祖先への感謝の道徳的価値と共同体意識が現代の文化的生活の... | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `ko` | 🟡 MEDIUM | `blocks[4], blocks[9]` | của vùng Đất Tổ / hành trình về Đất Tổ | 땅의 조상 지역의 / 땅의 조상 지역을 찾는 | `mistranslation` | Dịch ngược trật tự thành 'tổ tiên của đất' (땅의 조상) thay vì 'vùng đất Tổ' (조상의 땅 / 시조의 땅). | 조상의 땅(시조의 땅) |
| `ko` | 🟡 MEDIUM | `blocks[8]` | đoàn hành lễ gồm tiêu binh rước Quốc kỳ và cờ Hội | 국기와 회기를 봉송하는 시범병 | `cultural_term_mistranslation` | 'tiêu binh' (lính danh dự/tiêu binh) bị dịch nhầm thành '시범병' (lính làm mẫu/biểu diễn). | 의장병 (또는 표병) |
| `de` | 🔵 LOW | `blocks[6]` | phương đình | das quadratische Pavillon | `grammar_error` | Sai giống danh từ tiếng Đức: 'Pavillon' là giống đực (der/den Pavillon), không phải giống trung (das). | den quadratischen Pavillon |
| `de` | 🔵 LOW | `blocks[7]` | chân đi dép cỏ | Grasandalen an den Füßen | `typo` | Thiếu một chữ 's' trong từ ghép tiếng Đức 'Grassandalen'. | Grassandalen an den Füßen |
| `ja` | 🔵 LOW | `blocks[7]` | bức đại tự “Xích quang mãn địa” | 「Xích quang mãn địa」の大額 | `untranslated_fragment` | Bức đại tự Hán tự để nguyên chữ Quốc ngữ có dấu trong văn bản tiếng Nhật thay vì Kanji. | 「赤光満地」の大額 |
