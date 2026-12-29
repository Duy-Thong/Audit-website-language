# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/le-hoi-den-suoi-mo-khuc-tri-an-vi-thanh-mau-mo-mach-nguon-song`

- **Route:** `/van-hoa/le-hoi-den-suoi-mo-khuc-tri-an-vi-thanh-mau-mo-mach-nguon-song`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/le-hoi-den-suoi-mo-khuc-tri-an-vi-thanh-mau-mo-mach-nguon-song
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__le-hoi-den-suoi-mo-khuc-tri-an-vi-thanh-mau-mo-mach-nguon-song.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/le-hoi-den-suoi-mo-khuc-tri-an-vi-thanh-mau-mo-mach-nguon-song | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/le-hoi-den-suoi-mo-khuc-tri-an-vi-thanh-mau-mo-mach-nguon-song | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/le-hoi-den-suoi-mo-khuc-tri-an-vi-thanh-mau-mo-mach-nguon-song | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/le-hoi-den-suoi-mo-khuc-tri-an-vi-thanh-mau-mo-mach-nguon-song | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/le-hoi-den-suoi-mo-khuc-tri-an-vi-thanh-mau-mo-mach-nguon-song | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/le-hoi-den-suoi-mo-khuc-tri-an-vi-thanh-mau-mo-mach-nguon-song | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/le-hoi-den-suoi-mo-khuc-tri-an-vi-thanh-mau-mo-mach-nguon-song | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟡 MEDIUM | `blocks[5]` | tưởng nhớ công đức Thánh Mẫu Thượng Ngàn Quế Mỵ Nương | Suối Mỡ 祠の祭りは、聖母上Ngàn Quế Mỵ Nương の功徳を偲んで毎年開催される。 | `mixed_characters` | Trộn chữ Kanji và chữ Việt '聖母上Ngàn' (lặp lại ở description, blocks[7], [9], [13], [14], [19]). | 聖母トゥオンガン・クエミーヌオン（または上岸聖母） |
| `ko` | 🟡 MEDIUM | `blocks[22]` | góp phần gìn giữ không gian văn hóa Suối Mỡ. Qua mỗi mùa lễ hội, câu chuyện về Quế Mỵ Nương | Suối Mỡ의 문화 공간을 지키는 데 기여한다. 축제 시즌이 돌아올 때마다 Quế Mỵ Nương와 전설의 시내에 관한 이야기는 | `untranslated_fragment` | Sót chữ Latin tiếng Việt 'Suối Mỡ' và 'Quế Mỵ Nương' giữa câu tiếng Hàn, không nhất quán với '수오이모' và '꾸에미느엉' ở các đoạn trên. | 수오이모의 문화 공간을 지키는 데 기여한다. 축제 시즌이 돌아올 때마다 꾸에미느엉과 전설의 시내에 관한 이야기는 |
| `zh` | 🟡 MEDIUM | `blocks[22]` | góp phần gìn giữ không gian văn hóa Suối Mỡ. Qua mỗi mùa lễ hội, câu chuyện về Quế Mỵ Nương | 共同守护着Suối Mỡ文化空间。每一个节庆季，关于Quế Mỵ Nương和传说溪流的故事继续被传承 | `untranslated_fragment` | Sót chữ Latin tiếng Việt 'Suối Mỡ' và 'Quế Mỵ Nương' giữa câu tiếng Trung, không nhất quán với '溪脂' và '桂媚娘' ở các đoạn trên. | 共同守护着溪脂文化空间。每一个节庆季，关于桂媚娘和传说溪流的故事继续被传承 |
