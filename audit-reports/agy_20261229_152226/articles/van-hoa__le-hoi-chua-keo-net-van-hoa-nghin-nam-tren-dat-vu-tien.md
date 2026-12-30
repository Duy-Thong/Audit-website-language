# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/le-hoi-chua-keo-net-van-hoa-nghin-nam-tren-dat-vu-tien`

- **Route:** `/van-hoa/le-hoi-chua-keo-net-van-hoa-nghin-nam-tren-dat-vu-tien`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/le-hoi-chua-keo-net-van-hoa-nghin-nam-tren-dat-vu-tien
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__le-hoi-chua-keo-net-van-hoa-nghin-nam-tren-dat-vu-tien.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/le-hoi-chua-keo-net-van-hoa-nghin-nam-tren-dat-vu-tien | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/le-hoi-chua-keo-net-van-hoa-nghin-nam-tren-dat-vu-tien | 🟠 HIGH | 3 | 2 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/le-hoi-chua-keo-net-van-hoa-nghin-nam-tren-dat-vu-tien | 🟠 HIGH | 5 | 3 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/le-hoi-chua-keo-net-van-hoa-nghin-nam-tren-dat-vu-tien | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/le-hoi-chua-keo-net-van-hoa-nghin-nam-tren-dat-vu-tien | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/le-hoi-chua-keo-net-van-hoa-nghin-nam-tren-dat-vu-tien | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/le-hoi-chua-keo-net-van-hoa-nghin-nam-tren-dat-vu-tien | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `blocks[14]` | chèo cạn, múa ếch vồ | dry cheo singing, frog-catching dance | `mistranslation_cultural_term` | 'chèo cạn' là điệu múa chèo thuyền trên cạn, không phải hát chèo ('cheo singing'); 'múa ếch vồ' là múa mô phỏng ếch vồ mồi, không phải bắt ếch ('frog-catching'). | dry-land rowing dance, pouncing frog dance |
| `ja` | 🟠 HIGH | `blocks[14]` | chèo cạn, múa ếch vồ | 乾いた田でのチェオ劇、蛙捕まえの踊り | `mistranslation_cultural_term` | Dịch sai hoàn toàn 'chèo cạn' thành 'チェオ劇 trên ruộng khô' (đây là múa chèo thuyền trên cạn) và 'múa ếch vồ' thành 'điệu múa bắt ếch'. | 陸漕ぎ踊り（chèo cạn）、飛びかかる蛙の踊り（múa ếch vồ） |
| `ja` | 🟠 HIGH | `description, blocks[5], blocks[8], blocks[10]` | Quốc sư Dương Không Lộ | 国師ズオン・コン・ロック | `mistranslation_proper_noun` | Sai tên nhân vật lịch sử: phiên âm chữ 'Lộ' thành 'ロック' (Lộc) thay vì 'ロ' (Lộ). | ズオン・コン・ロ |
| `ko` | 🟠 HIGH | `blocks[13]` | thi têm trầu cánh phượng | 약혼 잎槟榔 만들기 시합 | `mixed_script` | Trộn chữ Hán giản thể '槟榔' vào giữa câu tiếng Hàn thay vì viết bằng Hangul '빈랑'. | 봉황 날개 모양 빈랑 잎 싸기 대회 |
| `ko` | 🟠 HIGH | `blocks[13]` | Hội thu – kỳ chính hội lớn nhất – diễn ra từ ngày 10 đến ngày 15 tháng Chín âm lịch. Phần lễ gồm nghi thức khai chỉ, rướ | 가을 축제 – 가장 큰 본축제 – 는 음력 9월 10일부터 15일까지 열린다. 의례 부분은 개지 의식, 성인 가마를 내사에서 외사로 모시는 행렬, 그리고 자로이 좌에서의 불·성인 제례를 포함한다. 축제 부분은 성인 | `hanzi_in_ko` | Sót chữ Hán ngoài ngoặc (榔槟) trong thân bài tiếng Hàn | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `ko` | 🟠 HIGH | `description, blocks[5], blocks[8], blocks[10]` | Quốc sư Dương Không Lộ | 국사 즈엉 콩 록 | `mistranslation_proper_noun` | Sai tên nhân vật lịch sử: phiên âm chữ 'Lộ' thành '록' (Lộc) thay vì '로' (Lộ). | 즈엉 콩 로 |
| `zh` | 🟠 HIGH | `blocks[20]` | bản sắc văn hóa vùng châu thổ Bắc Bộ. | 丰富了北部湾三角洲地区的文化特色。 | `mistranslation_proper_noun` | Dịch sai địa danh 'vùng châu thổ Bắc Bộ' thành '北部湾三角洲地区' (Vịnh Bắc Bộ là vùng biển, không phải châu thổ Bắc Bộ). | 北部三角洲地区 |
| `en` | 🟡 MEDIUM | `headings, blocks` | Lễ hội Chùa Keo-nét văn hóa nghìn năm trên đất Vũ Tiên | Keo Pagoda Festival: A Thousand-Year Cultural Heritage in Vu Tien Land | `array_mismatch` | Lệch số phần tử (headings 5 vs 4, blocks 21 vs 20) do lặp bản dịch thứ 2 của tiêu đề ở headings[1] và blocks[4] ngay sau h1 đã dịch. | Xóa phần tử tiêu đề lặp ở headings[1] và blocks[4]. |
| `ja` | 🟡 MEDIUM | `headings, blocks` | Lễ hội Chùa Keo-nét văn hóa nghìn năm trên đất Vũ Tiên | ケオ寺の祭り――ヴーティエンの地に千年続く文化 | `array_mismatch` | Lệch số phần tử (headings 5 vs 4, blocks 21 vs 20) do lặp bản dịch thứ 2 của tiêu đề ở headings[1] và blocks[4] ngay sau h1 đã dịch. | Xóa phần tử tiêu đề lặp ở headings[1] và blocks[4]. |
| `ko` | 🟡 MEDIUM | `blocks[13]` | múa ếch vồ | 개구리 사냥춤 | `mistranslation_cultural_term` | Dịch sai 'múa ếch vồ' (mô phỏng con ếch vồ mồi) thành '개구리 사냥춤' (điệu múa săn bắt ếch). | 개구리 덮치기 춤 |
| `ko` | 🟡 MEDIUM | `headings, blocks` | Lễ hội Chùa Keo-nét văn hóa nghìn năm trên đất Vũ Tiên | 께오 사원 축제 - 브우띠엔 땅의 천년 문화 | `array_mismatch` | Lệch số phần tử (headings 5 vs 4, blocks 21 vs 20) do lặp bản dịch thứ 2 của tiêu đề ở headings[1] và blocks[4] ngay sau h1 đã dịch. | Xóa phần tử tiêu đề lặp ở headings[1] và blocks[4]. |
| `zh` | 🟡 MEDIUM | `headings, blocks` | Lễ hội Chùa Keo-nét văn hóa nghìn năm trên đất Vũ Tiên | 胶寺节——武仙大地上的千年文化 | `array_mismatch` | Lệch số phần tử (headings 5 vs 4, blocks 21 vs 20) do lặp bản dịch thứ 2 của tiêu đề ở headings[1] và blocks[4] ngay sau h1 đã dịch. | Xóa phần tử tiêu đề lặp ở headings[1] và blocks[4]. |
