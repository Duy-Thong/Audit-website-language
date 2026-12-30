# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thanh-hoa/chua-thanh-ha`

- **Route:** `/van-hoa/thanh-hoa/chua-thanh-ha`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thanh-hoa/chua-thanh-ha
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thanh-hoa__chua-thanh-ha.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thanh-hoa/chua-thanh-ha | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thanh-hoa/chua-thanh-ha | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thanh-hoa/chua-thanh-ha | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thanh-hoa/chua-thanh-ha | 🟠 HIGH | 4 | 2 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thanh-hoa/chua-thanh-ha | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thanh-hoa/chua-thanh-ha | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thanh-hoa/chua-thanh-ha | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `headings[2], blocks[5,7,14]` | xứ Thanh | 乂安大地 / 乂安地区 / 乂安佛教 | `wrong_place_name` | Sai địa danh nghiêm trọng: 'xứ Thanh' (Thanh Hóa) bị dịch nhầm thành '乂安' (Nghệ An) ở 4 vị trí trong bài. | Sửa '乂安' thành '清化' ở tất cả các vị trí tương ứng. |
| `zh` | 🟠 HIGH | `title, h1, headings[0,2], blocks[2,4,5,7,8,10,13,14]` | Chùa Thanh Hà | 清化寺 | `wrong_entity_name` | Dịch sai tên chùa xuyên suốt toàn bài: 'Chùa Thanh Hà' bị dịch nhầm thành '清化寺' (Chùa Thanh Hóa). | Đổi tất cả '清化寺' thành '清河寺'. |
| `ja` | 🟡 MEDIUM | `headings[8..10], blocks[17..19]` | Bảo tàng Thanh Hóa / Chùa Đại Bi / Đài tưởng niệm Mẹ Việt Nam | Thanh Hóa博物館 / Đại Bi寺 / Đài tưởng niệm Mẹ Việt Nam | `mixed_script_untranslated` | Tên địa danh lân cận còn sót tiếng Việt có dấu ghép chữ Hán (Thanh Hóa博物館, Đại Bi寺) hoặc chưa dịch hoàn toàn. | Dịch thống nhất sang tiếng Nhật: タインホア博物館 / ダイビー寺 / ベトナムの母記念碑. |
| `ko` | 🟡 MEDIUM | `blocks[7]` | chùa Thanh Hà ban đầu được tạo dựng bên bờ sông Nhà Lê | 타인하 사원은 처음에 녀호아 레 강 기슭에 세워졌습니다. | `transliteration_error` | Tên sông 'Nhà Lê' bị phiên âm sai/lỗi thành '녀호아 레 강' (giống 'nhờ hoa lê'). | Sửa thành '냐레 강' hoặc '냐레(Nhà Lê) 강'. |
| `ko` | 🟡 MEDIUM | `headings[8..10], blocks[17..19]` | Bảo tàng Thanh Hóa / Chùa Đại Bi / Đài tưởng niệm Mẹ Việt Nam | Thanh Hóa 박물관 / Đại Bi 사찰 / Đài tưởng niệm Mẹ Việt Nam | `leftover_vietnamese` | Tên địa danh lân cận còn sót tiếng Việt có dấu (Thanh Hóa, Đại Bi) hoặc chưa dịch (Đài tưởng niệm Mẹ Việt Nam). | Dịch thống nhất sang tiếng Hàn: 타인호아 박물관 / 다이비 사찰 / 베트남 어머니 기념비. |
| `zh` | 🟡 MEDIUM | `blocks[10]` | phong cách chùa cổ truyền thống vùng châu thổ Bắc Bộ | 融合了北部湾传统古寺风格 | `wrong_place_name` | Dịch sai địa danh: 'châu thổ Bắc Bộ' (Đồng bằng Bắc Bộ) bị dịch thành '北部湾' (Vịnh Bắc Bộ). | Sửa '北部湾' thành '北部三角洲' hoặc '北部平原'. |
| `zh` | 🟡 MEDIUM | `headings[8..10], blocks[17..19]` | Bảo tàng Thanh Hóa / Chùa Đại Bi / Đài tưởng niệm Mẹ Việt Nam | Thanh Hóa博物馆 / Đại Bi寺 / Đài tưởng niệm Mẹ Việt Nam | `mixed_script_untranslated` | Tên địa danh lân cận còn sót tiếng Việt có dấu ghép chữ Hán hoặc chưa dịch. | Dịch sang tiếng Trung: 清化博物馆 / 大悲寺 / 越南母亲纪念碑. |
| `en` | 🔵 LOW | `headings[10], blocks[19]` | Đài tưởng niệm Mẹ Việt Nam | Đài tưởng niệm Mẹ Việt Nam | `untranslated_entity` | Địa danh lân cận bị bỏ sót chưa dịch sang tiếng Anh. | Dịch thành 'Vietnamese Mother Memorial'. |
