# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thanh-hoa/thien-vien-truc-lam-ham-rong`

- **Route:** `/van-hoa/thanh-hoa/thien-vien-truc-lam-ham-rong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thanh-hoa/thien-vien-truc-lam-ham-rong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thanh-hoa__thien-vien-truc-lam-ham-rong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thanh-hoa/thien-vien-truc-lam-ham-rong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thanh-hoa/thien-vien-truc-lam-ham-rong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thanh-hoa/thien-vien-truc-lam-ham-rong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thanh-hoa/thien-vien-truc-lam-ham-rong | 🟠 HIGH | 3 | 2 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thanh-hoa/thien-vien-truc-lam-ham-rong | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thanh-hoa/thien-vien-truc-lam-ham-rong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thanh-hoa/thien-vien-truc-lam-ham-rong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `blocks[10], blocks[11]` | Đại Hùng Bảo Điện | 雄王宝殿 | `cultural_religious_mistranslation` | 'Đại Hùng Bảo Điện' (điện thờ Phật Thích Ca) bị dịch nhầm thành '雄王宝殿' (Điện Hùng Vương). | Sửa thành '大雄宝殿'. |
| `zh` | 🟠 HIGH | `headings[13], blocks[22]` | Chùa Thanh Hà | 清化寺 | `proper_noun_mistranslation` | 'Chùa Thanh Hà' bị dịch sai tên thành '清化寺' (Chùa Thanh Hóa). | Sửa thành '清河寺'. |
| `de` | 🟡 MEDIUM | `headings[8], headings[9], headings[10], blocks[17], blocks[18], blocks[19]` | Đông Sơn Cổ Tự / Đài tưởng niệm Mẹ Việt Nam / Bảo tàng Thanh Hóa | Đông Sơn Cổ Tự / Đài tưởng niệm Mẹ Việt Nam / Bảo tàng Thanh Hóa | `untranslated_text` | Các địa danh ở phần Địa điểm gần đây bị bỏ sót chưa dịch sang tiếng Đức. | Dịch sang tiếng Đức (vd: 'Alte Pagode Đông Sơn', 'Denkmal für die vietnamesischen Mütter', 'Museum Thanh Hóa'). |
| `en` | 🟡 MEDIUM | `headings[8], headings[9], blocks[17], blocks[18]` | Đông Sơn Cổ Tự / Đài tưởng niệm Mẹ Việt Nam | Đông Sơn Cổ Tự / Đài tưởng niệm Mẹ Việt Nam | `untranslated_text` | Hai địa danh ở phần Địa điểm gần đây bị giữ nguyên tiếng Việt có dấu, không dịch sang tiếng Anh. | Dịch sang tiếng Anh (vd: 'Dong Son Ancient Pagoda', 'Vietnamese Mother Monument'). |
| `es` | 🟡 MEDIUM | `headings[8], headings[9], headings[10], blocks[17], blocks[18], blocks[19]` | Đông Sơn Cổ Tự / Đài tưởng niệm Mẹ Việt Nam / Bảo tàng Thanh Hóa | Đông Sơn Cổ Tự / Đài tưởng niệm Mẹ Việt Nam / Bảo tàng Thanh Hóa | `untranslated_text` | Các địa danh ở phần Địa điểm gần đây bị bỏ sót chưa dịch sang tiếng Tây Ban Nha. | Dịch sang tiếng Tây Ban Nha (vd: 'Pagoda Antigua Dong Son', 'Monumento a las Madres Vietnamitas', 'Museo de Thanh Hoa'). |
| `fr` | 🟡 MEDIUM | `blocks[5]` | Được khởi công xây dựng từ năm 2010 và chính thức khánh thành vào năm 2017, thiền viện là... | Dont la construction a débuté en 2010 et qui a été officiellement inauguré en 2017, le thiền viện est... | `grammar_error` | Bắt đầu câu độc lập bằng đại từ quan hệ 'Dont' là sai ngữ pháp tiếng Pháp. | Sửa thành 'Construit à partir de 2010 et officiellement inauguré en 2017, le thiền viện est...'. |
| `fr` | 🟡 MEDIUM | `headings[8], headings[9], headings[10], blocks[17], blocks[18], blocks[19]` | Đông Sơn Cổ Tự / Đài tưởng niệm Mẹ Việt Nam / Bảo tàng Thanh Hóa | Đông Sơn Cổ Tự / Đài tưởng niệm Mẹ Việt Nam / Bảo tàng Thanh Hóa | `untranslated_text` | Các địa danh ở phần Địa điểm gần đây bị bỏ sót chưa dịch sang tiếng Pháp. | Dịch sang tiếng Pháp (vd: 'Pagode ancienne de Đông Sơn', 'Monument aux Mères vietnamiennes', 'Musée de Thanh Hóa'). |
| `ja` | 🟡 MEDIUM | `headings[8], headings[9], headings[10], blocks[17], blocks[18], blocks[19]` | Đông Sơn Cổ Tự / Đài tưởng niệm Mẹ Việt Nam / Bảo tàng Thanh Hóa | Đông Sơn Cổ Tự / Đài tưởng niệm Mẹ Việt Nam / Thanh Hóa博物館 | `mixed_script_untranslated` | Sót tiếng Việt có dấu ở phần Địa điểm gần đây và trộn Latin có dấu với chữ Kanji ('Thanh Hóa博物館'). | Dịch đầy đủ sang tiếng Nhật (vd: 'ドンソン古寺', 'ベトナムの母記念碑', 'タインホア博物館'). |
| `ko` | 🟡 MEDIUM | `headings[8], headings[9], headings[10], blocks[17], blocks[18], blocks[19]` | Đông Sơn Cổ Tự / Đài tưởng niệm Mẹ Việt Nam / Bảo tàng Thanh Hóa | Đông Sơn Cổ Tự / Đài tưởng niệm Mẹ Việt Nam / Thanh Hóa 박물관 | `mixed_script_untranslated` | Sót tiếng Việt có dấu ở phần Địa điểm gần đây và trộn Latin có dấu với Hangul ('Thanh Hóa 박물관'). | Dịch/phiên âm sang tiếng Hàn (vd: '동선 고사', '베트남 어머니 기념비', '타인호아 박물관'). |
| `zh` | 🟡 MEDIUM | `headings[8], headings[9], headings[10], blocks[17], blocks[18], blocks[19]` | Đông Sơn Cổ Tự / Đài tưởng niệm Mẹ Việt Nam / Bảo tàng Thanh Hóa | Đông Sơn Cổ Tự / Đài tưởng niệm Mẹ Việt Nam / Thanh Hóa博物馆 | `mixed_script_untranslated` | Sót tiếng Việt có dấu ở phần Địa điểm gần đây và trộn Latin có dấu với chữ Hán ('Thanh Hóa博物馆'). | Dịch sang tiếng Trung (vd: '东山古寺', '越南母亲纪念碑', '清化博物馆'). |
