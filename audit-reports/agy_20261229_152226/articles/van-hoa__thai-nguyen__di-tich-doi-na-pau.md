# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thai-nguyen/di-tich-doi-na-pau`

- **Route:** `/van-hoa/thai-nguyen/di-tich-doi-na-pau`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thai-nguyen/di-tich-doi-na-pau
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thai-nguyen__di-tich-doi-na-pau.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thai-nguyen/di-tich-doi-na-pau | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thai-nguyen/di-tich-doi-na-pau | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thai-nguyen/di-tich-doi-na-pau | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thai-nguyen/di-tich-doi-na-pau | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thai-nguyen/di-tich-doi-na-pau | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thai-nguyen/di-tich-doi-na-pau | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thai-nguyen/di-tich-doi-na-pau | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `blocks[6]` | Công trình gồm hai gian, kết hợp nửa sàn và nửa đất | Das Bauwerk umfasst zwei Räume und verbindet halb Boden, halb Fußboden | `mistranslation` | Dịch sai/trùng nghĩa 'nửa sàn và nửa đất' thành 'halb Boden, halb Fußboden' (không thể hiện được kiểu nửa nhà sàn nâng cao, nửa nền đất). | Das Bauwerk umfasst zwei Räume und kombiniert zur Hälfte eine erhöhte Pfahlkonstruktion und zur Hälfte einen Lehmboden |
| `ja` | 🟡 MEDIUM | `blocks[10]` | Nà Pậu được Bộ Văn hóa – Thông tin công nhận là Di tích lịch sử quốc gia theo Quyết định số 1460-QĐ/VH ngày 28/6/1996. T | ナーパウは、1996年6月28日付文化情報省決定第1460-QĐ/VH号により国家歴史遺跡として認定されました。この決定では、この地は「ナーパウ——1951年初頭のホー・チ・ミン主席の住居兼執務所」と明記されています。この指定は、遺跡の保護 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: ナーパウは、1996年6月28日付文化情報省決定第1460-QĐ/VH号により国家歴史遺跡として認定されました。この決定では、この地は「ナーパウ——1951年初頭のホー・チ・ミン主席の住居兼執務所」と明記されています。この指定は、遺跡の保護、復元、価値の発揮のための法的根拠を形成しました。2016年には、ナーパウを重要な構成要素とするチョドン安全区... | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `ko` | 🟡 MEDIUM | `blocks[10]` | Nà Pậu được Bộ Văn hóa – Thông tin công nhận là Di tích lịch sử quốc gia theo Quyết định số 1460-QĐ/VH ngày 28/6/1996. T | 나 파우는 1996년 6월 28일 문화정보부 결정 제1460-QĐ/VH에 따라 국가 역사 유적으로 인정되었습니다. 이 결정에서 장소는 "나 파우 – 1951년 초 호찌민 주석의 거주 및 업무 장소"로 명시되었습니다. | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: 제1460-QĐ/VH에 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `zh` | 🟡 MEDIUM | `blocks[10]` | Nà Pậu được Bộ Văn hóa – Thông tin công nhận là Di tích lịch sử quốc gia theo Quyết định số 1460-QĐ/VH ngày 28/6/1996. T | 那坡山于1996年6月28日根据第1460-QĐ/VH号决定被文化信息部认定为国家历史遗址。该决定明确记载该地点为“那坡山——1951年初胡志明主席居住和工作的地方”。这一评级为遗址的保护、复原和 价值发挥提供了法律依据。到2016年，整个 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: 那坡山于1996年6月28日根据第1460-QĐ/VH号决定被文化信息部认定为国家历史遗址。该决定明确记载该地点为“那坡山——1951年初胡志明主席居住和工作的地方”。这一评级为遗址的保护、复原和 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `zh` | 🟡 MEDIUM | `blocks[9]` | Ngày 7/2/1951 là một dấu mốc đáng chú ý trong lịch sử Nà Pậu. | 1951年2月7日的那坡山历史值得注意的里程碑。 | `grammar_error` | Thiếu động từ hệ từ '是' và sai cấu trúc ngữ pháp tiếng Trung ('的' dư thừa/sai vị trí). | 1951年2月7日是那坡山历史上一个值得注意的里程碑。 |
| `ja` | 🔵 LOW | `blocks[16]` | Nà Pậu vẫn giữ được sức gợi đặc biệt của một “địa chỉ đỏ”. | ナーパウは「赤い地址」としての特別な喚起力を依然として保っています。 | `mistranslation` | Dùng từ Hán-Trung '地址' trong tiếng Nhật cho cụm 'địa chỉ đỏ' (tiếng Nhật dùng '地址' để chỉ địa chỉ hành chính). | ナーパウは革命の聖地（赤い史跡）としての特別な喚起力を依然として保っています。 |
