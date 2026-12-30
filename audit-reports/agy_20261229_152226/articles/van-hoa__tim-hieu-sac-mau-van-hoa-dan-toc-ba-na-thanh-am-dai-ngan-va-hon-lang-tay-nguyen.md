# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/tim-hieu-sac-mau-van-hoa-dan-toc-ba-na-thanh-am-dai-ngan-va-hon-lang-tay-nguyen`

- **Route:** `/van-hoa/tim-hieu-sac-mau-van-hoa-dan-toc-ba-na-thanh-am-dai-ngan-va-hon-lang-tay-nguyen`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/tim-hieu-sac-mau-van-hoa-dan-toc-ba-na-thanh-am-dai-ngan-va-hon-lang-tay-nguyen
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__tim-hieu-sac-mau-van-hoa-dan-toc-ba-na-thanh-am-dai-ngan-va-hon-lang-tay-nguyen.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/tim-hieu-sac-mau-van-hoa-dan-toc-ba-na-thanh-am-dai-ngan-va-hon-lang-tay-nguyen | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/tim-hieu-sac-mau-van-hoa-dan-toc-ba-na-thanh-am-dai-ngan-va-hon-lang-tay-nguyen | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/tim-hieu-sac-mau-van-hoa-dan-toc-ba-na-thanh-am-dai-ngan-va-hon-lang-tay-nguyen | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/tim-hieu-sac-mau-van-hoa-dan-toc-ba-na-thanh-am-dai-ngan-va-hon-lang-tay-nguyen | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/tim-hieu-sac-mau-van-hoa-dan-toc-ba-na-thanh-am-dai-ngan-va-hon-lang-tay-nguyen | 🟠 HIGH | 2 | 1 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/tim-hieu-sac-mau-van-hoa-dan-toc-ba-na-thanh-am-dai-ngan-va-hon-lang-tay-nguyen | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/tim-hieu-sac-mau-van-hoa-dan-toc-ba-na-thanh-am-dai-ngan-va-hon-lang-tay-nguyen | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `fr` | 🟠 HIGH | `blocks[42]` | Gà được tẩm ướp gia vị, kẹp bằng tre và nướng trên lửa | Le poulet est mariné avec des épices, maintenu par des pinceaux en bambou et grillé sur le feu | `mistranslation` | 'kẹp bằng tre' bị dịch nhầm thành 'pinceaux en bambou' (cọ vẽ bằng tre) thay vì 'pinces en bambou' hoặc 'brochettes en bambou'. | Sửa 'pinceaux en bambou' thành 'pinces en bambou' hoặc 'baguettes en bambou'. |
| `ja` | 🟠 HIGH | `blocks[48]` | Nghề đan lát tre, nứa, mây. | 竹、タケノコ、藤の編み細工。 | `mistranslation` | 'nứa' (một loài tre thân nhỏ dùng đan lát) bị dịch nhầm thành 'タケノコ' (măng tre). | Sửa 'タケノコ' thành 'ヌア（竹の一種）' hoặc '細い竹'. |
| `ko` | 🟠 HIGH | `blocks[26], blocks[48]` | làm từ tre, nứa và các vật liệu tự nhiên / Nghề đan lát tre, nứa, mây. | 대나무와 죽순, 천연 재료로 만든 / 대나무, 죽순, 등나무 세공. | `mistranslation` | 'nứa' (loài tre thân mỏng dùng làm nhạc cụ và đan lát) bị dịch nhầm thành '죽순' (măng tre) ở cả hai vị trí. | Sửa '죽순' thành '느아(대나무의 일종)' hoặc '가는 대나무'. |
| `zh` | 🟠 HIGH | `blocks[48]` | Nghề đan lát tre, nứa, mây. | 竹、竹笋、藤编织业。 | `mistranslation` | 'nứa' bị dịch nhầm thành '竹笋' (măng tre). | Sửa '竹笋' thành '细竹' hoặc '薄竹'. |
| `zh` | 🟠 HIGH | `blocks[54]` | Từ mái nhà rông vươn cao giữa làng đến tiếng cồng chiêng vang vọng trong lễ hội | 从村中高耸的 communal house 到节庆中回荡的锣钲声 | `mixed_language` | Sót cụm từ tiếng Anh 'communal house' chưa dịch trong câu tiếng Trung (các đoạn trên đều dịch là '公房'). | Sửa 'communal house' thành '公房'. |
| `de` | 🟡 MEDIUM | `blocks[42]` | lá mì nấu cà đắng | Maniokblätter, gekocht mit Bitterkürbis | `mistranslation` | 'cà đắng' (bitter eggplant) bị dịch nhầm thành 'Bitterkürbis' (mướp đắng/khổ qua). | Sửa 'Bitterkürbis' thành 'Bitterauberginen' (hoặc 'Cà đắng'). |
| `en` | 🟡 MEDIUM | `blocks[5]` | Tiếng nói của đồng bào thuộc nhóm ngôn ngữ Môn – Khơ Me, ngữ hệ Nam Á. | Their language belongs to the Môn – Khơ Me language group, Nam Á language family. | `untranslated_term` | Thuật ngữ ngôn ngữ học 'Môn – Khơ Me' và 'Nam Á' bị giữ nguyên tiếng Việt thay vì tiếng Anh chuẩn. | Sửa thành 'Mon-Khmer language group, Austroasiatic language family'. |
| `en, ja, ko, zh, fr, de, es` | 🟡 MEDIUM | `title, h1, headings[0], blocks[2]` | Tìm hiểu sắc màu văn hóa dân tộc Ba Na – Thanh âm đại ngàn và hồn làng Tây Nguyên | Tìm hiểu sắc màu văn hóa dân tộc Ba Na – Thanh âm đại ngàn và hồn làng Tây Nguyên | `untranslated_title` | Toàn bộ thân bài đã dịch nhưng tiêu đề (title, h1, headings[0], blocks[2]) vẫn giữ nguyên tiếng Việt ở cả 7 ngôn ngữ. | Dịch tiêu đề bài viết sang 7 ngôn ngữ tương ứng. |
| `ja` | 🟡 MEDIUM | `blocks[42]` | thường ăn kèm muối lá é. Bên cạnh đó, cá suối nướng, lá mì nấu cà đắng | 通常はエゴマの葉の塩を添えて食べる。そのほか、焼き川魚やキャッサバの葉と苦瓜の煮物も | `mistranslation` | 'cà đắng' (bitter eggplant) bị dịch nhầm thành '苦瓜' (mướp đắng/khổ qua); 'lá é' bị dịch thành 'エゴマの葉' (lá tía tô/vừng). | Dịch 'cà đắng' là '苦ナス' (hoặc giữ phiên âm kèm giải thích) và 'lá é' là 'レモンバジル（ラ・エ）'. |
| `ko` | 🟡 MEDIUM | `blocks[42]` | lá mì nấu cà đắng | 여주와 함께 끓인 잎나물 | `mistranslation` | 'cà đắng' (quả cà đắng) bị dịch nhầm thành '여주' (mướp đắng/khổ qua), còn 'lá mì' (lá sắn) dịch chung thành '잎나물'. | Sửa thành '쓴 가지(cà đắng)와 함께 끓인 카사바 잎'. |
| `fr` | 🔵 LOW | `blocks[28]` | được Bộ Văn hóa, Thể thao và Du lịch đưa vào Danh mục di sản văn hóa phi vật thể quốc gia. | a été inscrite par le ministère de la Culture, des Sports et du Tourisme au Inventaire du patrimoine culturel immatériel | `grammar_error` | Sai ngữ pháp tiếng Pháp: 'au Inventaire' (không viết rút gọn trước nguyên âm 'I'). | Sửa 'au Inventaire' thành 'à l'Inventaire'. |
