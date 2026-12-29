# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/le-don-tieng-sam-dau-nam-cua-dan-toc-o-du-tap-quan-dac-trung-noi-thuong-nguon-xu-nghe`

- **Route:** `/van-hoa/le-don-tieng-sam-dau-nam-cua-dan-toc-o-du-tap-quan-dac-trung-noi-thuong-nguon-xu-nghe`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/le-don-tieng-sam-dau-nam-cua-dan-toc-o-du-tap-quan-dac-trung-noi-thuong-nguon-xu-nghe
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__le-don-tieng-sam-dau-nam-cua-dan-toc-o-du-tap-quan-dac-trung-noi-thuong-nguon-xu-nghe.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/le-don-tieng-sam-dau-nam-cua-dan-toc-o-du-tap-quan-dac-trung-noi-thuong-nguon-xu-nghe | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/le-don-tieng-sam-dau-nam-cua-dan-toc-o-du-tap-quan-dac-trung-noi-thuong-nguon-xu-nghe | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/le-don-tieng-sam-dau-nam-cua-dan-toc-o-du-tap-quan-dac-trung-noi-thuong-nguon-xu-nghe | 🟠 HIGH | 5 | 1 | 4 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/le-don-tieng-sam-dau-nam-cua-dan-toc-o-du-tap-quan-dac-trung-noi-thuong-nguon-xu-nghe | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/le-don-tieng-sam-dau-nam-cua-dan-toc-o-du-tap-quan-dac-trung-noi-thuong-nguon-xu-nghe | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/le-don-tieng-sam-dau-nam-cua-dan-toc-o-du-tap-quan-dac-trung-noi-thuong-nguon-xu-nghe | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/le-don-tieng-sam-dau-nam-cua-dan-toc-o-du-tap-quan-dac-trung-noi-thuong-nguon-xu-nghe | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[15]` | nghi thức buộc chỉ thiên vào cổ tay nhằm giữ hồn, giữ vía | 구성원의 혼과 넋을 지키기 위해 손목에 천을 묶는 의식이 행해진다. | `mistranslation` | Dịch sai nghĩa từ 'chỉ' (sợi chỉ: 실) thành '천' (mảnh vải). | 손목에 실을 묶는 의식 |
| `en` | 🟡 MEDIUM | `headings, blocks` | Lễ đón tiếng sấm đầu năm của dân tộc Ơ Đu - Tập quán đặc trưng nơi thượng nguồn xứ nghệ | The first thunder welcoming ceremony of the Ơ Đu people - A distinctive custom in the upper reaches of xứ Nghệ | `array_mismatch` | Lệch số phần tử (headings 5 vs 4, blocks 23 vs 22) do giữ h1 tiếng Việt ở headings[0]/blocks[2] và chèn thêm bản dịch tiêu đề ở headings[1]/blocks[4]. | Dịch trực tiếp headings[0] và blocks[2], bỏ phần tử tiêu đề lặp ở headings[1] và blocks[4]. |
| `ja` | 🟡 MEDIUM | `headings, blocks` | Lễ đón tiếng sấm đầu năm của dân tộc Ơ Đu - Tập quán đặc trưng nơi thượng nguồn xứ nghệ | Ơ Đu族の年初の雷を迎える儀礼 - ゲアン上流地域に特徴的な習俗 | `array_mismatch` | Lệch số phần tử (headings 5 vs 4, blocks 23 vs 22) do giữ h1 tiếng Việt ở headings[0]/blocks[2] và chèn thêm bản dịch tiêu đề ở headings[1]/blocks[4]. | Dịch trực tiếp headings[0] và blocks[2], bỏ phần tử tiêu đề lặp ở headings[1] và blocks[4]. |
| `ko` | 🟡 MEDIUM | `blocks[22]` | của người Ơ Đu | Ơ Đu족의 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt 'Ơ Đu' với Hangul '족' ở đoạn cuối, không nhất quán với '오두족' ở toàn bộ phần trên. | 오두족의 |
| `ko` | 🟡 MEDIUM | `blocks[7], blocks[11], blocks[20]` | bản Văng Môn | 반방몬 마을 | `mistranslation_proper_noun` | Phiên âm gộp cả danh từ chung 'bản' (반) vào tên riêng 'Văng Môn' thành '반방몬', rồi lại thêm từ '마을' (làng/bản) gây lặp nghĩa. | 방몬 마을 |
| `ko` | 🟡 MEDIUM | `blocks[9]` | người dân có tập quán kiêng đánh trống, đánh chiêng hoặc tạo ra âm thanh vang dội | 주민들은 일상생활에서 북이나 징을 치거나 요란한 소리를 내는 것을 금기는 풍습이 있다. | `grammar` | Sai ngữ pháp tiếng Hàn: dùng '금기는' (không phải dạng định ngữ đúng của động từ) trước '풍습'. | ...요란한 소리를 내는 것을 금기시하는 풍습이 있다. |
| `ko` | 🟡 MEDIUM | `headings, blocks` | Lễ đón tiếng sấm đầu năm của dân tộc Ơ Đu - Tập quán đặc trưng nơi thượng nguồn xứ nghệ | 오두족의 새해 첫 천둥 맞이 의례 - 응에안 상류 지역의 독특한 풍습 | `array_mismatch` | Lệch số phần tử (headings 5 vs 4, blocks 23 vs 22) do giữ h1 tiếng Việt ở headings[0]/blocks[2] và chèn thêm bản dịch tiêu đề ở headings[1]/blocks[4]. | Dịch trực tiếp headings[0] và blocks[2], bỏ phần tử tiêu đề lặp ở headings[1] và blocks[4]. |
| `zh` | 🟡 MEDIUM | `headings, blocks` | Lễ đón tiếng sấm đầu năm của dân tộc Ơ Đu - Tập quán đặc trưng nơi thượng nguồn xứ nghệ | Ơ Đu族的新年迎雷仪式——义安上游地区的特色习俗 | `array_mismatch` | Lệch số phần tử (headings 5 vs 4, blocks 23 vs 22) do giữ h1 tiếng Việt ở headings[0]/blocks[2] và chèn thêm bản dịch tiêu đề ở headings[1]/blocks[4]. | Dịch trực tiếp headings[0] và blocks[2], bỏ phần tử tiêu đề lặp ở headings[1] và blocks[4]. |
