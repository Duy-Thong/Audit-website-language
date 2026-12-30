# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thai-nguyen/den-luu-nhan-chu`

- **Route:** `/van-hoa/thai-nguyen/den-luu-nhan-chu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thai-nguyen/den-luu-nhan-chu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thai-nguyen__den-luu-nhan-chu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thai-nguyen/den-luu-nhan-chu | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thai-nguyen/den-luu-nhan-chu | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thai-nguyen/den-luu-nhan-chu | 🟠 HIGH | 3 | 2 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thai-nguyen/den-luu-nhan-chu | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thai-nguyen/den-luu-nhan-chu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thai-nguyen/den-luu-nhan-chu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thai-nguyen/den-luu-nhan-chu | 🟡 MEDIUM | 2 | 0 | 1 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `headings[9]` | Bảo tàng Văn hóa các Dân tộc Việt Nam | Vietnam Museum of Ethnology | `wrong_entity_name` | Dịch sai tên bảo tàng: 'Bảo tàng Văn hóa các Dân tộc Việt Nam' (ở Thái Nguyên) bị dịch thành 'Vietnam Museum of Ethnology' (Bảo tàng Dân tộc học Việt Nam ở Hà Nội). | Museum of Cultures of Vietnam's Ethnic Groups |
| `ja` | 🟠 HIGH | `headings[7]` | Làng nghề truyền thống bánh chưng Bờ Đậu | truyền thống bánh chưng Bờ Đậu伝統工芸村 | `mixed_language` | Trộn tiếng Việt có dấu với tiếng Nhật '伝統工芸村' ở mục địa điểm gần đây (lặp lại ở blocks[21]). | バイン・チュン・ボー・ダウの伝統工芸村 |
| `ko` | 🟠 HIGH | `headings[6]` | Thiền viện Trúc Lâm Tây Thiên | 죽림 대이전 선원 | `wrong_place_name` | Dịch sai tên địa danh 'Tây Thiên' (서천/떠이티엔) thành '대이전' (lặp lại ở blocks[20]). | 죽림 떠이티엔 선원 |
| `ko` | 🟠 HIGH | `headings[7]` | Làng nghề truyền thống bánh chưng Bờ Đậu | truyền thống bánh chưng Bờ Đậu 공예 마을 | `mixed_language` | Trộn tiếng Việt có dấu với tiếng Hàn '공예 마을' ở mục địa điểm gần đây (lặp lại ở blocks[21]). | 보더우 전통 반쯩 공예 마을 |
| `zh` | 🟠 HIGH | `headings[7]` | Làng nghề truyền thống bánh chưng Bờ Đậu | truyền thống bánh chưng Bờ Đậu工艺村 | `mixed_language` | Trộn tiếng Việt có dấu với tiếng Trung '工艺村' ở mục địa điểm gần đây (lặp lại ở blocks[21]). | 婆豆粽传统手工艺村 |
| `de` | 🟡 MEDIUM | `headings[4]` | Khu Di tích 27-7 | Khu Di tích 27-7 | `untranslated_nearby_place` | Mục địa điểm gần đây chưa được dịch sang tiếng Đức (tương tự headings[5] và headings[7]). | Historische Gedenkstätte 27-7 |
| `en` | 🟡 MEDIUM | `headings[7]` | Làng nghề truyền thống bánh chưng Bờ Đậu | truyền thống bánh chưng Bờ Đậu Craft Village | `mixed_language` | Sót cụm tiếng Việt có dấu viết thường 'truyền thống bánh chưng Bờ Đậu' ghép với 'Craft Village' (lặp lại ở blocks[21]). | Bờ Đậu Traditional Bánh Chưng Craft Village |
| `es` | 🟡 MEDIUM | `headings[4]` | Khu Di tích 27-7 | Khu Di tích 27-7 | `untranslated_nearby_place` | Mục địa điểm gần đây chưa được dịch sang tiếng Tây Ban Nha (tương tự headings[5], [6], [7]). | Sitio histórico 27-7 |
| `fr` | 🟡 MEDIUM | `headings[4]` | Khu Di tích 27-7 | Khu Di tích 27-7 | `untranslated_nearby_place` | Mục địa điểm gần đây chưa được dịch sang tiếng Pháp (tương tự headings[5], [6], [7]). | Site historique du 27 juillet |
| `ko` | 🟡 MEDIUM | `headings[11]` | Khu di tích lịch sử quốc gia 60 liệt sĩ TNXP Đại đội 915, Đội 91 Bắc Thái. | 제915대대 박북(北太) 91부대 청년돌격대 60명 열사 국가역사유적지 | `wrong_place_name` | Dịch sai tên tỉnh cũ 'Bắc Thái' (Bắc Kạn + Thái Nguyên) thành '박북(北太)' (lặp lại ở blocks[25]). | 제915중대 박타이(北太) 91부대 청년돌격대 60열사 국가역사유적지 |
| `es` | 🔵 LOW | `blocks[10]` | am thờ trong vách núi và các công trình phụ trợ | la am thờ en la pared de la montaña y las obras auxiliares | `grammar_error` | Để nguyên từ tiếng Việt 'am thờ' và dùng mạo từ giống cái 'la' không phù hợp. | el pequeño santuario (am thờ) en la pared de la montaña y las obras auxiliares |
