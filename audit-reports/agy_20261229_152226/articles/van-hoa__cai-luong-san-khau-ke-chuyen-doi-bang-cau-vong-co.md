# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/cai-luong-san-khau-ke-chuyen-doi-bang-cau-vong-co`

- **Route:** `/van-hoa/cai-luong-san-khau-ke-chuyen-doi-bang-cau-vong-co`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/cai-luong-san-khau-ke-chuyen-doi-bang-cau-vong-co
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__cai-luong-san-khau-ke-chuyen-doi-bang-cau-vong-co.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/cai-luong-san-khau-ke-chuyen-doi-bang-cau-vong-co | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/cai-luong-san-khau-ke-chuyen-doi-bang-cau-vong-co | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/cai-luong-san-khau-ke-chuyen-doi-bang-cau-vong-co | 🟡 MEDIUM | 5 | 0 | 4 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/cai-luong-san-khau-ke-chuyen-doi-bang-cau-vong-co | 🟡 MEDIUM | 7 | 0 | 7 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/cai-luong-san-khau-ke-chuyen-doi-bang-cau-vong-co | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/cai-luong-san-khau-ke-chuyen-doi-bang-cau-vong-co | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/cai-luong-san-khau-ke-chuyen-doi-bang-cau-vong-co | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `blocks/headings` | blocks/headings | blocks 24/25, headings 4/4 | `unreported_len_mismatch` | Lệch số lượng phần tử mảng: blocks 24/25, headings 4/4 | Kiểm tra và đồng bộ số phần tử mảng blocks/headings với bản tiếng Việt. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Cây đàn guitar phím lõm | 그 노래를 받쳐 주는 것은 đờn kìm, đờn tranh, 그리고 돌기타 소리다. 이 악기는 본래 서양에서 왔다. 남부의 연주자는 프렛 사이의 나무 부분을 파내어 손가락이 더 깊게 누를 수 있도록 했다. 그 덕분 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (đờn, đờn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[6]` | Gánh cải lương Huỳnh Kỳ. | 깨량은 하루아침에 탄생하지 않았다. 무대도, 벨벳 막도 없던 시절, 남부 사람들은 이미 평상에 둘러앉아 연주자와 가수가 함께하는 뜨억까 따이뜨(đờn ca tài tử) 모임에 익숙해 있었다. | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (따이뜨(đờn, tử) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `headings[1]` | Cải lương thuở ban đầu | 개량(깨량) 초창기 | `unnatural_phrasing` | Dịch 'Cải lương' thành '개량' (cải tiến). | 까이르엉(Cải lương) 초창기 |
| `ko` | 🟡 MEDIUM | `headings[2]` | Câu vọng cổ và nỗi lòng của nhân vật | 꼬 봉 꼬와 인물의 마음 | `unnatural_phrasing` | Phiên âm sai từ 'câu' thành '꼬'. | 봉꼬 가락과 인물의 마음 |
| `zh` | 🟡 MEDIUM | `blocks[13]` | Đèn sân khấu dịu xuống, tiếng đờn dạo lên, người xem biết sắp đến câu vọng cổ. Trong cải lương, lời thoại đưa câu chuyện | 望古调源自《夜鼓怀郎》，由Cao Văn Lầu于1919年在Bạc Liêu创作，今属Cà Mau省。据《Kiên Giang报》报道，他因与妻子分离而作，借妻子深夜听闻鼓声思念丈夫之口吻。 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Văn, Lầu于1919年在Bạc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Vọng cổ bắt nguồn từ Dạ cổ hoài lang, bản nhạc Cao Văn Lầu sáng tác năm 1919 tại Bạc Liêu, nay thuộc tỉnh Cà Mau. Theo B | 该曲最初有20句，每句两拍。经过多代艺术家，唱句延长至32拍，足以让演唱者吟咏、婉转。在《文化艺术杂志》上，作者Đỗ Quốc Dũng表示望古调被称为改良剧的“王者之歌”。 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (该曲最初有20句，每句两拍。经过多代艺术家，唱句延长至32拍，足以让演唱者吟咏、婉转。在《文化艺术杂志》上，作者Đỗ, Quốc, Dũng表示望古调被称为改良剧的“王者之歌”。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Nâng đỡ giọng ca ấy có tiếng đờn kìm, đờn tranh và cây guitar phím lõm. Cây đàn vốn đến từ phương Tây. Người nhạc công N | 提到改良剧，许多人记得编剧Trần Hữu Trang的《苏映月》，约诞生于20世纪30年代中期。该剧讲述了Nguyệt和Minh在封建礼教下未成的爱情。多年后，Nguyệt才与自己的儿子重逢。一个家庭的故事，却让许多观众从中看到自己的影子 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (提到改良剧，许多人记得编剧Trần, Hữu, Trang的《苏映月》，约诞生于20世纪30年代中期。该剧讲述了Nguyệt和Minh在封建礼教下未成的爱情。多年后，Nguyệt才与自己的儿子重逢。一个家庭的故事，却让许多观众从中看到自己的影子。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[18]` | Nhắc đến cải lương, nhiều người nhớ Tô Ánh Nguyệt của soạn giả Trần Hữu Trang, ra đời khoảng giữa thập niên 1930. Vở kể | Trần Hữu Trang剧院灯火通明的改良剧之夜 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Trần, Hữu) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[19]` | Những đêm cải lương sáng đèn ở Nhà hát Trần Hữu Trang | 艺术家、讲师Hải Long与学生交流改良剧舞台表演活动。 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (艺术家、讲师Hải) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[20]` | Nghệ sĩ, giảng viên Hải Long trao đổi với học trò về hoạt động biểu diễn sân khấu cải lương. | 当今一个典型的改良剧演出场所是位于胡志明市的Trần Hữu Trang改良剧院。 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (当今一个典型的改良剧演出场所是位于胡志明市的Trần, Hữu) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[7]` | Cải lương không ra đời trong một ngày. Trước khi có sân khấu, có màn nhung, người Nam Bộ đã quen với những buổi đờn ca t | 改良剧正式诞生于何时？在《五十年迷唱》回忆录中，被音乐研究院引述，学者Vương Hồng Sển选择了1918年11月16日。那是《嘉隆逃国》在西贡大戏院演出的日子。 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (改良剧正式诞生于何时？在《五十年迷唱》回忆录中，被音乐研究院引述，学者Vương, Hồng, Sển选择了1918年11月16日。那是《嘉隆逃国》在西贡大戏院演出的日子。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `ko` | 🔵 LOW | `title` | Cải lương: Sân khấu kể chuyện đời bằng câu vọng cổ - Toàn quốc \| Deep Culture | Cải lương: Sân khấu kể chuyện đời bằng câu vọng cổ - 전국 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
