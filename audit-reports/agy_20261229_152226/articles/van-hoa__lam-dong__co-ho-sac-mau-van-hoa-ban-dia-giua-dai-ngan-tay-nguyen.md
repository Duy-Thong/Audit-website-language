# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lam-dong/co-ho-sac-mau-van-hoa-ban-dia-giua-dai-ngan-tay-nguyen`

- **Route:** `/van-hoa/lam-dong/co-ho-sac-mau-van-hoa-ban-dia-giua-dai-ngan-tay-nguyen`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lam-dong/co-ho-sac-mau-van-hoa-ban-dia-giua-dai-ngan-tay-nguyen
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lam-dong__co-ho-sac-mau-van-hoa-ban-dia-giua-dai-ngan-tay-nguyen.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lam-dong/co-ho-sac-mau-van-hoa-ban-dia-giua-dai-ngan-tay-nguyen | 🟡 MEDIUM | 5 | 0 | 4 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lam-dong/co-ho-sac-mau-van-hoa-ban-dia-giua-dai-ngan-tay-nguyen | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lam-dong/co-ho-sac-mau-van-hoa-ban-dia-giua-dai-ngan-tay-nguyen | 🟠 HIGH | 4 | 4 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lam-dong/co-ho-sac-mau-van-hoa-ban-dia-giua-dai-ngan-tay-nguyen | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lam-dong/co-ho-sac-mau-van-hoa-ban-dia-giua-dai-ngan-tay-nguyen | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lam-dong/co-ho-sac-mau-van-hoa-ban-dia-giua-dai-ngan-tay-nguyen | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lam-dong/co-ho-sac-mau-van-hoa-ban-dia-giua-dai-ngan-tay-nguyen | 🔵 LOW | 3 | 0 | 0 | 3 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[21]` | nơi thường bày trí cồng chiêng và ché rượu cần | 흔히 째고와 술단지를 두는 곳 | `mistranslation` | Thiếu hẳn 'cồng chiêng' và dịch sai/vô nghĩa thành '째고' (chỉ có 술단지 là hũ rượu). | 흔히 징과 꽹과리, 술단지를 두는 곳 |
| `ko` | 🟠 HIGH | `blocks[25]` | Đàn ông thường đóng khố có hoa văn chạy dọc thân vải | 남성은 보통 천의 세로 방향으로 무늬가 흐르는 홑치마 형태의 옷을 입고 | `cultural_mistranslation` | 'Đóng khố' (khố của nam giới) bị dịch sai thành '홑치마 형태의 옷' (áo dạng váy đơn). | 남성은 보통 천의 세로 방향으로 무늬가 흐르는 샅바(허리천)를 두르고 |
| `ko` | 🟠 HIGH | `blocks[26]` | Nghề dệt thổ cẩm không chỉ mang giá trị sử dụng mà còn góp phần lưu giữ bản sắc văn hóa cộng đồng, thể hiện quan niệm th | 토캄 직조는 실용적 가치를 지닐 뿐만 아니라 공동체의 문화적 정체성을 보존하는 데 기여하며, 개인의 미적 관념을 드러낸다. 무늬는 대개 자연, 초목, 짐승, 일상생활에서 익숙한 물건에서 영감을 얻는다. 능숙한 손끝에 | `en_phrase_in_ko` | Lẫn cụm tiếng Anh trong thân bài tiếng Hàn: khan bay | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `ko` | 🟠 HIGH | `blocks[41]` | cùng gìn giữ Không gian văn hóa cồng chiêng Tây Nguyên | 떠이응우옌 공동문화 공간을 함께 지켜온 | `cultural_mistranslation` | 'Không gian văn hóa cồng chiêng' bị dịch nhầm 'cồng chiêng' thành '공동' (không gian văn hóa chung/cộng đồng). | 떠이응우옌 징·꽹과리 문화 공간을 함께 지켜온 |
| `de` | 🟡 MEDIUM | `blocks[21]` | ché rượu cần | Krug mit Rượu Cần | `untranslated_word` | Sót từ tiếng Việt 'Rượu Cần' chưa dịch/giải thích trong câu tiếng Đức (lặp lại ở blocks[26], [31]). | Krug mit Reiswein (Rượu Cần) |
| `de` | 🟡 MEDIUM | `blocks[26]` | Nghề dệt thổ cẩm... tấm thổ cẩm | Das Weben von Thổ-cẩm-Stoffen... auf jedem Thổ-cẩm-Stoff | `untranslated_word` | Sót từ tiếng Việt 'Thổ-cẩm' chưa dịch trong câu tiếng Đức (dù headings[6] đã dịch là 'Brokat'; lặp lại ở blocks[27]). | Das Weben von Brokatstoffen |
| `de` | 🟡 MEDIUM | `blocks[30]` | cà đắng nấu da trâu | Bitterkürbis mit Büffelhaut | `mistranslation` | 'Cà đắng' (loại cà đắng Tây Nguyên) bị dịch nhầm thành 'Bitterkürbis' (bí/mướp đắng). | Bittere Auberginen mit Büffelhaut |
| `en` | 🟡 MEDIUM | `blocks[21]` | bày trí cồng chiêng và ché rượu cần | where gongs and jars of rượu cần are usually displayed | `untranslated_word` | Sót cụm từ tiếng Việt 'rượu cần' chưa dịch trong câu tiếng Anh (lặp lại ở blocks[26], [31]). | where gongs and jars of rice-straw wine (rượu cần) are usually displayed |
| `en` | 🟡 MEDIUM | `blocks[26]` | lá đùng đình, chuỗi cườm hay ché rượu cần | the đùng đình leaf, bead strings, or the rượu cần jar | `untranslated_word` | Sót từ tiếng Việt 'đùng đình' và 'rượu cần' giữa câu tiếng Anh. | the fishtail palm leaf (đùng đình), bead strings, or the jar of rice-straw wine |
| `en` | 🟡 MEDIUM | `blocks[41]` | cùng gìn giữ Không gian văn hóa cồng chiêng Tây Nguyên | together safeguard the Không gian văn hóa cồng chiêng Tây Nguyên | `untranslated_word` | Tên di sản UNESCO 'Không gian văn hóa cồng chiêng Tây Nguyên' bị để nguyên tiếng Việt giữa câu tiếng Anh. | together safeguard the Space of Gong Culture in the Central Highlands |
| `en` | 🟡 MEDIUM | `headings[9]` | Âm vang cồng chiêng và kho tàng dân ca | The resonance of gongs and cymbals and the treasure trove of folk songs | `cultural_mistranslation` | 'Cồng chiêng' là hai loại chiêng (có núm và không núm), không phải 'cymbals' (chũm chọe); lỗi lặp lại ở blocks[34], [35]. | The resonance of gongs and the treasure trove of folk songs |
| `fr` | 🟡 MEDIUM | `blocks[26]` | Nghề dệt thổ cẩm... trên từng tấm thổ cẩm... thổ cẩm được dệt thành | Le tissage du thổ cẩm... sur chaque pièce de thổ cẩm... le thổ cẩm est tissé | `untranslated_word` | Sót từ tiếng Việt 'thổ cẩm' chưa dịch giữa các câu tiếng Pháp (dù headings[6] đã dịch là 'brocart'; lặp lại ở blocks[27]). | Le tissage du brocart / sur chaque pièce de brocart |
| `en` | 🔵 LOW | `blocks[19]` | được dựng chủ yếu bằng gỗ, tre và lồ ô | built mainly of wood, bamboo and lồ ô | `untranslated_word` | Sót từ tiếng Việt 'lồ ô' chưa dịch/giải thích trong câu tiếng Anh. | built mainly of wood, bamboo, and lồ ô (giant bamboo) |
| `es` | 🔵 LOW | `blocks[19]` | gỗ, tre và lồ ô | madera, bambú y lồ ô | `untranslated_word` | Sót từ tiếng Việt 'lồ ô' chưa dịch/giải thích trong câu tiếng Tây Ban Nha. | madera, bambú y bambú lồ ô |
| `es` | 🔵 LOW | `blocks[26]` | lá đùng đình | la hoja de đùng đình | `untranslated_word` | Sót từ tiếng Việt 'đùng đình' chưa dịch/giải thích trong câu tiếng Tây Ban Nha. | la hoja de palma cola de pez (đùng đình) |
| `es` | 🔵 LOW | `blocks[37]` | trong tiếng cồng chiêng rộn ràng | al son de los animados gongs y tambores | `extra_meaning` | Thêm thừa 'y tambores' (và trống) không có trong bản gốc tiếng Việt. | al son de los animados gongs |
| `fr` | 🔵 LOW | `blocks[37]` | trong tiếng cồng chiêng rộn ràng | au son des gongs et des tambours | `extra_meaning` | Thêm thừa 'et des tambours' (và tiếng trống) không có trong bản gốc tiếng Việt. | au son joyeux des gongs |
