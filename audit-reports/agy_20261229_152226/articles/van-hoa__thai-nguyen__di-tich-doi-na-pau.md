# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thai-nguyen/di-tich-doi-na-pau`

- **Route:** `/van-hoa/thai-nguyen/di-tich-doi-na-pau`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thai-nguyen/di-tich-doi-na-pau
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thai-nguyen__di-tich-doi-na-pau.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thai-nguyen/di-tich-doi-na-pau | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thai-nguyen/di-tich-doi-na-pau | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thai-nguyen/di-tich-doi-na-pau | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thai-nguyen/di-tich-doi-na-pau | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thai-nguyen/di-tich-doi-na-pau | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thai-nguyen/di-tich-doi-na-pau | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thai-nguyen/di-tich-doi-na-pau | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `blocks[6]` | Công trình gồm hai gian, kết hợp nửa sàn và nửa đất | Das Bauwerk umfasst zwei Räume und verbindet halb Boden, halb Fußboden | `mistranslation` | Dịch sai/trùng nghĩa 'nửa sàn và nửa đất' thành 'halb Boden, halb Fußboden' (không thể hiện được kiểu nửa nhà sàn nâng cao, nửa nền đất). | Das Bauwerk umfasst zwei Räume und kombiniert zur Hälfte eine erhöhte Pfahlkonstruktion und zur Hälfte einen Lehmboden |
| `de` | 🟡 MEDIUM | `headings[4]` | Di tích lịch sử Quốc gia Bản Ca | Di tích lịch sử Quốc gia Bản Ca | `untranslated_nearby_place` | Mục địa điểm gần đây chưa được dịch sang tiếng Đức (tương tự headings[5] và headings[6]). | Nationale historische Gedenkstätte Bản Ca |
| `en` | 🟡 MEDIUM | `headings[4]` | Di tích lịch sử Quốc gia Bản Ca | Di tích lịch sử Quốc gia Bản Ca | `untranslated_nearby_place` | Mục địa điểm gần đây chưa được dịch sang tiếng Anh (tương tự headings[5] 'Di tích Nhà tù Chợ Chu' và headings[6] 'Di tích lịch sử Đình làng Quặng'). | Bản Ca National Historical Site |
| `es` | 🟡 MEDIUM | `headings[4]` | Di tích lịch sử Quốc gia Bản Ca | Di tích lịch sử Quốc gia Bản Ca | `untranslated_nearby_place` | Mục địa điểm gần đây chưa được dịch sang tiếng Tây Ban Nha (tương tự headings[5] và headings[6]). | Sitio histórico nacional de Bản Ca |
| `fr` | 🟡 MEDIUM | `headings[4]` | Di tích lịch sử Quốc gia Bản Ca | Di tích lịch sử Quốc gia Bản Ca | `untranslated_nearby_place` | Mục địa điểm gần đây chưa được dịch sang tiếng Pháp (tương tự headings[5] và headings[6]). | Site historique national de Bản Ca |
| `ja` | 🟡 MEDIUM | `headings[4]` | Di tích lịch sử Quốc gia Bản Ca | Di tích lịch sử Quốc gia Bản Ca | `untranslated_nearby_place` | Mục địa điểm gần đây chưa được dịch sang tiếng Nhật (tương tự headings[5] và headings[6]). | バンカ国家歴史遺跡 |
| `ko` | 🟡 MEDIUM | `headings[4]` | Di tích lịch sử Quốc gia Bản Ca | Di tích lịch sử Quốc gia Bản Ca | `untranslated_nearby_place` | Mục địa điểm gần đây chưa được dịch sang tiếng Hàn (tương tự headings[5] và headings[6]). | 반까 국가역사유적지 |
| `zh` | 🟡 MEDIUM | `blocks[9]` | Ngày 7/2/1951 là một dấu mốc đáng chú ý trong lịch sử Nà Pậu. | 1951年2月7日的那坡山历史值得注意的里程碑。 | `grammar_error` | Thiếu động từ hệ từ '是' và sai cấu trúc ngữ pháp tiếng Trung ('的' dư thừa/sai vị trí). | 1951年2月7日是那坡山历史上一个值得注意的里程碑。 |
| `zh` | 🟡 MEDIUM | `headings[4]` | Di tích lịch sử Quốc gia Bản Ca | Di tích lịch sử Quốc gia Bản Ca | `untranslated_nearby_place` | Mục địa điểm gần đây chưa được dịch sang tiếng Trung (tương tự headings[5] và headings[6]). | 板卡国家历史遗迹 |
| `ja` | 🔵 LOW | `blocks[16]` | Nà Pậu vẫn giữ được sức gợi đặc biệt của một “địa chỉ đỏ”. | ナーパウは「赤い地址」としての特別な喚起力を依然として保っています。 | `mistranslation` | Dùng từ Hán-Trung '地址' trong tiếng Nhật cho cụm 'địa chỉ đỏ' (tiếng Nhật dùng '地址' để chỉ địa chỉ hành chính). | ナーパウは革命の聖地（赤い史跡）としての特別な喚起力を依然として保っています。 |
