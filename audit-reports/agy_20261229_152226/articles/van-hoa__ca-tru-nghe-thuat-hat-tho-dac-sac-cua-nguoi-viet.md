# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ca-tru-nghe-thuat-hat-tho-dac-sac-cua-nguoi-viet`

- **Route:** `/van-hoa/ca-tru-nghe-thuat-hat-tho-dac-sac-cua-nguoi-viet`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ca-tru-nghe-thuat-hat-tho-dac-sac-cua-nguoi-viet
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ca-tru-nghe-thuat-hat-tho-dac-sac-cua-nguoi-viet.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ca-tru-nghe-thuat-hat-tho-dac-sac-cua-nguoi-viet | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ca-tru-nghe-thuat-hat-tho-dac-sac-cua-nguoi-viet | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ca-tru-nghe-thuat-hat-tho-dac-sac-cua-nguoi-viet | 🟠 HIGH | 7 | 2 | 4 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ca-tru-nghe-thuat-hat-tho-dac-sac-cua-nguoi-viet | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ca-tru-nghe-thuat-hat-tho-dac-sac-cua-nguoi-viet | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ca-tru-nghe-thuat-hat-tho-dac-sac-cua-nguoi-viet | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ca-tru-nghe-thuat-hat-tho-dac-sac-cua-nguoi-viet | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[10]` | người sử dụng đàn đáy để đệm cho giọng hát | 껩 단으로, 단 바우를 사용해 노래에 반주한다 | `cultural_term_error` | Nhầm nhạc cụ: dịch 'đàn đáy' thành '단 바우' (đàn bầu). | 껩 단으로, 단 다이(đàn đáy)를 사용해 노래에 반주한다 |
| `ko` | 🟠 HIGH | `blocks[11]` | thể hiện sự tán thưởng đối với người diễn | 연주자에 대한赞赏을 표현하는 역할을 맡는다 | `unnatural_phrasing` | Lẫn chữ Hán giản thể '赞赏' vào văn bản tiếng Hàn. | 연주자에 대한 찬사를 표현하는 역할을 맡는다 |
| `fr` | 🟡 MEDIUM | `blocks[10]` | tạo nên đặc trưng âm nhạc của ca trù.để đệ | confère au ca trù sa caractéristique musicale.để đệ | `unnatural_phrasing` | Sót mảnh ký tự lỗi 'để đệ' từ bản gốc. | confère au ca trù sa caractéristique musicale. |
| `ko` | 🟡 MEDIUM | `blocks[11]` | Đồng hành với đào nương là kép đàn, người sử dụng đàn đáy để đệm cho giọng hát. Đây là nhạc cụ có cần đàn dài, thân đàn | 세 번째 요소는 꽌 비엔으로, 음률과 공연 예술에 대한 이해를 갖춘 감상자이다. 꽌 비엔은 쭈옹 차우(trống chầu)를 잡고 북소리로 박자를 유지하며 연주자에 대한赞赏을 표현하는 역할을 맡는다. | `hanzi_in_ko` | Lẫn chữ Hán (赏赞) trong văn bản tiếng Hàn. | Chuyển chữ Hán (赏赞) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `blocks[11]` | Đồng hành với đào nương là kép đàn, người sử dụng đàn đáy để đệm cho giọng hát. Đây là nhạc cụ có cần đàn dài, thân đàn | 세 번째 요소는 꽌 비엔으로, 음률과 공연 예술에 대한 이해를 갖춘 감상자이다. 꽌 비엔은 쭈옹 차우(trống chầu)를 잡고 북소리로 박자를 유지하며 연주자에 대한赞赏을 표현하는 역할을 맡는다. | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (차우(trống, chầu)를) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[6]` | Ca trù có lịch sử lâu đời ở miền Bắc Việt Nam, song thời điểm ra đời chính xác vẫn chưa được xác định. Loại hình này bắt | 까쭈의 기원은 직업의 시조에 관한 여러 전설과 연결되어 있다. 하노이의 로케 마을에서는 옥파에 딘 즈엡이 딘 레 장군의 아들로서 아내 만 드엉 호아와 함께 노래 직업을 전수한 공적이 기록되어 있다. 한편 하띤성 꼬담 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (바우(đàn, đáy)의) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[7]` | Nguồn gốc ca trù gắn với nhiều truyền thuyết về tổ nghề. Tại làng Lỗ Khê, Hà Nội, ngọc phả ghi nhận Đinh Dự, con của tướ | 과거에 교오프엉(giáo phường)은 노래를 직업으로 삼는 사람들을 모으고 예술을 전수하던 조직이었다. 다오 느엉과 껩 단은 교오프엉을 따라 마을 딘, 사당, 궁정, 가연에서 공연했다. 공간에 따라 까쭈는 제사 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (phường)은) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Ngày 1/10/2009, ca trù được UNESCO ghi danh vào Danh sách Di sản văn hóa phi vật thể cần được bảo vệ khẩn cấp. Đây là dấ | 目前，歌筹仍在河内、北宁、海防、兴安、宁平、清化和河静等多个地方得到实践。在河内，各俱乐部和艺人团体持续开展演出和教学活动。Lỗ Khê是与这一艺术形式渊源悠久的地点之一，其中歌公祠是供奉行业祖师之处，也与社区的歌筹活动紧密相连。 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (目前，歌筹仍在河内、北宁、海防、兴安、宁平、清化和河静等多个地方得到实践。在河内，各俱乐部和艺人团体持续开展演出和教学活动。Lỗ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[6]` | Ca trù có lịch sử lâu đời ở miền Bắc Việt Nam, song thời điểm ra đời chính xác vẫn chưa được xác định. Loại hình này bắt | 歌筹的起源与许多关于行业祖师的神话传说相关联。在河内Lỗ Khê村，玉谱记载了将领Đinh Lễ之子Đinh Dự及其妻子Mãn Đường Hoa传授歌唱技艺的功绩。与此同时，河静省Cổ Đạm地区的传说则将Đinh Lễ与底琴的诞生联系 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (歌筹的起源与许多关于行业祖师的神话传说相关联。在河内Lỗ, Khê村，玉谱记载了将领Đinh, Lễ之子Đinh, Dự及其妻子Mãn, Đường, Hoa传授歌唱技艺的功绩。与此同时，河静省Cổ, Đạm地区的传说则将Đinh, Lễ与底琴的诞生联系在一起。这些故事在各社区中口耳相传，促成了关于歌筹历史的集体记忆的形成。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `ko` | 🔵 LOW | `title` | Ca trù: Nghệ thuật hát thơ đặc sắc của người Việt - Toàn quốc \| Deep Culture | Ca trù: Nghệ thuật hát thơ đặc sắc của người Việt - 전국 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
