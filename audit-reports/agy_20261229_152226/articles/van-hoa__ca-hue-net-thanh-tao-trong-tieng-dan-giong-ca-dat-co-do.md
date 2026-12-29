# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ca-hue-net-thanh-tao-trong-tieng-dan-giong-ca-dat-co-do`

- **Route:** `/van-hoa/ca-hue-net-thanh-tao-trong-tieng-dan-giong-ca-dat-co-do`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ca-hue-net-thanh-tao-trong-tieng-dan-giong-ca-dat-co-do
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ca-hue-net-thanh-tao-trong-tieng-dan-giong-ca-dat-co-do.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ca-hue-net-thanh-tao-trong-tieng-dan-giong-ca-dat-co-do | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ca-hue-net-thanh-tao-trong-tieng-dan-giong-ca-dat-co-do | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ca-hue-net-thanh-tao-trong-tieng-dan-giong-ca-dat-co-do | 🟡 MEDIUM | 12 | 0 | 11 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ca-hue-net-thanh-tao-trong-tieng-dan-giong-ca-dat-co-do | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ca-hue-net-thanh-tao-trong-tieng-dan-giong-ca-dat-co-do | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ca-hue-net-thanh-tao-trong-tieng-dan-giong-ca-dat-co-do | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ca-hue-net-thanh-tao-trong-tieng-dan-giong-ca-dat-co-do | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `blocks[16]` | Nếu xưa kia, tiếng đàn lời ca thường vang lên trong những không gian thính phòng ấm cúng | erklangen Saitenspiel und Gesang einst in den behaglichen Räumen der Kammermusik | `unnatural_phrasing` | Thiếu liên từ đầu câu ('Wenn/Während'). | Während Saitenspiel und Gesang einst in den behaglichen Räumen... |
| `ko` | 🟡 MEDIUM | `blocks[10]` | Sự hòa quyện giữa tiếng đàn và giọng ca | 문화유산국에 따르면, 전통적인 Ca Huế 공연에는 보통 8~10명의 연주자가 참여하며, 그중 5~6명이 악사입니다. 악단은 đàn nguyệt, đàn nhị, đàn tỳ bà, đàn tranh으로 구성된 사중 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (đàn, nguyệt, đàn, nhị, đàn, đàn, đàn, đàn, bầu를, lục, ngự라고) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[12]` | Ca sĩ đang trình bày làn điệu Ca Huế, bên cạnh là nhạc công hòa tấu đàn. (Nguồn Internet) | 각 악기는 고유한 음색을 지닙니다. đàn tranh의 울림은 đàn nguyệt의 깊고 따뜻한 소리와 어우러지고, đàn nhị의 유려한 소리는 노래를 받쳐줍니다. 악사들과 가수의 협연은 풍부한 색채의 선율을 만들 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (đàn, đàn, nguyệt의, đàn, nhị의) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[13]` | Mỗi nhạc cụ mang một âm sắc riêng. Tiếng đàn tranh ngân nga hòa cùng âm thanh trầm ấm của đàn nguyệt, trong khi tiếng đà | 많은 관객 앞에서 하는 공연과 달리, 전통적인 실내 Ca Huế는 보통 작은 공간에서 열립니다. 청중은 연주와 노래를 들으며 이야기를 나누고 평할 수 있습니다. 연주자와 청중 사이의 이러한 교류가 바로 Ca Huế | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Huế는) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Tiếng ca Huế giữa nhịp sống hôm nay | 2015년 6월 8일, Ca Huế는 국가 무형문화유산 목록에 등재되어 여러 세대에 걸쳐 쌓아온 역사적, 예술적 가치를 인정받았습니다. | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Huế는) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Ngày 8/6/2015, ca Huế được đưa vào Danh mục di sản văn hóa phi vật thể quốc gia, ghi nhận những giá trị lịch sử và nghệ | 예전에는 연주와 노래가 아늑한 실내 공간에서 울려 퍼졌다면, 오늘날 Ca Huế는 Hương 강에서의 공연을 통해 대중에게 더욱 친근해졌습니다. 잔잔한 물결과 밤의 고도 풍경 속에서 연주와 노래는 청중을 Huế 지역 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Huế는, Hương) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Nhạc công đang chơi nhạc cụ trong nghệ thuật Ca Huế. (Nguồn Internet) | Ca Huế는 또한 학교에서도 점차 자리를 잡아가고 있습니다. 전수 교육과 음악 체험 활동을 통해 젊은 세대는 각 가락과 발음, 꾸밈음을 접하며 옛 Huế 사람들의 노래 감상 풍류를 더 잘 이해하게 됩니다. | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Huế는) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[20]` | Nghệ nhân Ca Huế hướng dẫn học viên trẻ luyện giọng. (Nguồn Internet) | 시간의 변화를 겪으면서 Ca Huế는 한때의 감상 공간을 벗어나 더 많은 세대의 청중에게 다가갔습니다. 연주가 울려 퍼지는 장소는 달라졌을지라도, 선율의 우아함과 노랫말의 정교함은 고도 지역의 기억 한 부분처럼 여전 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Huế는) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[2]` | Ca Huế: Nét thanh tao trong tiếng đàn, giọng ca đất cố đô | Ca Huế: Nét thanh tao trong tiếng đàn, giọng ca đất cố đô | `en_phrase_in_ko` | Lẫn cụm chữ Latin/tiếng Anh (thanh tao trong) trong văn bản tiếng Hàn. | Kiểm tra và dịch sang tiếng Hàn nếu không phải tên riêng cần giữ. |
| `ko` | 🟡 MEDIUM | `blocks[6]` | Ban nhạc Ca Huế đầu thế kỷ XX. (Nguồn Internet) | 문화유산국에 따르면, Ca Huế는 왕과 왕족의 궁정에서 연주되던 궁정 가창에서 비롯되었습니다. 여러 연구에 따르면 이 예술 형식은 17세기부터 18세기 중반 사이에 형성되었을 가능성이 있습니다. | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Huế는) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[7]` | Theo Cục Di sản văn hóa, ca Huế bắt nguồn từ lối hát cửa quyền trong cung vua, phủ chúa. Các nghiên cứu cho rằng loại hì | 19세기 Tự Đức 왕 치하에서 Ca Huế는 많은 문인, 유학자, 가수, 연주자들이 창작과 공연에 참여하면서 번성기를 맞이했습니다. Long ngâm, Ngũ đối thượng, Ngũ đối hạ 등 궁정 음 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tự, Đức, Huế는, Ngũ, đối, thượng, Ngũ, đối, Mười, ngự) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[8]` | Sang thế kỷ XIX, dưới thời vua Tự Đức, ca Huế bước vào giai đoạn phát triển hưng thịnh với sự tham gia sáng tác và biểu | 시간이 흐르면서 Ca Huế는 점차 궁정 공간을 벗어나 지역 민속 음악의 색채를 받아들였습니다. 연주와 노래를 즐기는 모임은 음악과 문학을 사랑하는 사람들의 취미가 되었고, 본래의 우아함을 유지하면서도 친근한 예술 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Huế는) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🔵 LOW | `blocks[11]` | Ca sĩ đang trình bày làn điệu Ca Huế | Ca Huế 가락을 연주하는 가수와 함께 | `unnatural_phrasing` | Dùng động từ '연주하는' (chơi nhạc cụ) cho ca sĩ hát. | Ca Huế 가락을 부르는 가수와 함께 |
