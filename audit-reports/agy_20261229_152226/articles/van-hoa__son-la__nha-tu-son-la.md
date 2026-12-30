# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/son-la/nha-tu-son-la`

- **Route:** `/van-hoa/son-la/nha-tu-son-la`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/son-la/nha-tu-son-la
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__son-la__nha-tu-son-la.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/son-la/nha-tu-son-la | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/son-la/nha-tu-son-la | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/son-la/nha-tu-son-la | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/son-la/nha-tu-son-la | 🟡 MEDIUM | 4 | 0 | 4 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/son-la/nha-tu-son-la | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/son-la/nha-tu-son-la | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/son-la/nha-tu-son-la | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟡 MEDIUM | `blocks[12]` | Nghĩa địa Gốc Ổi | 고이 응에아 묘지 | `proper_name` | Phiên âm sai địa danh 'Gốc Ổi' thành '고이 응에아' (nhầm lẫn từ 'Nghĩa' trong 'Nghĩa địa'). | 곡오이(Gốc Ổi) 묘지 |
| `zh` | 🟡 MEDIUM | `blocks[11]` | Bên cạnh đó, các cán bộ của Đảng ta còn bí mật phát hành báo Suối Reo, loại báo được viết tay, bí mật lưu truyền giữa cá | 此外，我党干部还秘密出版《Suối Reo》报，这是一种手写报纸，在各牢房之间秘密流传，用于传递消息、教育斗争精神并维持政治犯的团结。尽管只有极少数手抄本被传阅阅读，《Suối Reo》仍成为监狱中一项特殊的文化和政治活动。 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: 此外，我党干部还秘密出版《Suối, Reo》报，这是一种手写报纸，在各牢房之间秘密流传，用于传递消息、教育斗争精神并维持政治犯的团结。尽管只有极少数手抄本被传阅阅读，《Suối | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `zh` | 🟡 MEDIUM | `blocks[12]` | Quần thể di tích còn có Nghĩa địa Gốc Ổi, cây đa bản Hẹo và nhiều dấu tích liên quan đến hoạt động của tù chính trị. Ngà | 遗迹群还包括Gốc Ổi墓地、bản Hẹo榕树以及许多与政治犯活动相关的遗迹。如今，山罗监狱是重要的参观、传统教育和历史研究地点，参观者可以从狭小的关押空间走到关于革命组织、同志情谊以及曾被关押于此的人们超越处境的意志的故事。 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: 遗迹群还包括Gốc, Ổi墓地、bản, Hẹo榕树以及许多与政治犯活动相关的遗迹。如今，山罗监狱是重要的参观、传统教育和历史研究地点，参观者可以从狭小的关押空间走到关于革命组织、同志情谊以及曾被关押于此的人们超越处境的意志的故事。 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `zh` | 🟡 MEDIUM | `blocks[5]` | Di tích lịch sử Nhà tù Sơn La nằm trên đồi Khau Cả, Tổ 8, phường Tô Hiệu, tỉnh Sơn La, được thực dân Pháp xây dựng từ nă | 山罗监狱历史遗迹位于山罗省苏孝坊第8组Khau Cả山丘，由法国殖民者于1908年建造，用于关押囚犯。这里曾关押过14批政治犯，共1,013人次，其中包括许多党的领导干部，如苏孝、黎笋、黎德寿以及其他许多革命者。特别是在严酷的监狱条件下，共 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: Cả山丘，由法国殖民者于1908年建造，用于关押囚犯。这里曾关押过14批政治犯，共1,013人次，其中包括许多党的领导干部，如苏孝、黎笋、黎德寿以及其他许多革命者。特别是在严酷的监狱条件下，共产党人组织学习、斗争和培训干部，把监狱变成了一所革命学校。 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `zh` | 🟡 MEDIUM | `blocks[9]` | Tô Hiệu, Suối Reo và những câu chuyện còn lại sau song sắt | 苏孝、Suối Reo以及铁窗后留下的故事 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: 苏孝、Suối | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
