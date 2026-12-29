# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dan-ca-vi-giam-nghe-tinh-net-duyen-trong-loi-hat-dan-gian`

- **Route:** `/van-hoa/dan-ca-vi-giam-nghe-tinh-net-duyen-trong-loi-hat-dan-gian`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dan-ca-vi-giam-nghe-tinh-net-duyen-trong-loi-hat-dan-gian
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dan-ca-vi-giam-nghe-tinh-net-duyen-trong-loi-hat-dan-gian.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dan-ca-vi-giam-nghe-tinh-net-duyen-trong-loi-hat-dan-gian | 🟠 HIGH | 2 | 1 | 0 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dan-ca-vi-giam-nghe-tinh-net-duyen-trong-loi-hat-dan-gian | 🟠 HIGH | 3 | 2 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dan-ca-vi-giam-nghe-tinh-net-duyen-trong-loi-hat-dan-gian | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dan-ca-vi-giam-nghe-tinh-net-duyen-trong-loi-hat-dan-gian | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dan-ca-vi-giam-nghe-tinh-net-duyen-trong-loi-hat-dan-gian | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dan-ca-vi-giam-nghe-tinh-net-duyen-trong-loi-hat-dan-gian | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dan-ca-vi-giam-nghe-tinh-net-duyen-trong-loi-hat-dan-gian | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `blocks[4]` | Dân ca ví, giặm Nghệ Tĩnh là hai lối hát dân gian được lưu truyền trong cộng đồng người dân Nghệ An và Hà Tĩnh... | (Thiếu đoạn mở đầu blocks[4]; blocks[4] nhảy thẳng sang heading 'Songs Born from Working Life') | `array_mismatch` | Bản en có 23 blocks (vi 24 blocks) do thiếu toàn bộ đoạn mở đầu vi blocks[4]; description cũng lấy nhầm đoạn thân bài. **→ Gợi ý:** Bổ sung bản dịch đoạn mở đầu vào blocks[4] và cập nhật description tương ứng. |
| `ja` | 🟠 HIGH | `blocks[14]` | các chàng trai mới được mời vào nhà uống nước, ăn trầu và tiếp tục hát giao duyên. | 若者たちは家に招かれて水を飲み、噛みタバコを食べながら、さらに掛け合いの歌を続けることができた。 | `mistranslation` | Dịch sai 'ăn trầu' thành '噛みタバコ' (thuốc lá nhai). **→ Gợi ý:** Sửa '噛みタバコ' thành 'キンマ' (lá trầu). |
| `ja` | 🟠 HIGH | `blocks[4]` | Dân ca ví, giặm Nghệ Tĩnh là hai lối hát dân gian được lưu truyền trong cộng đồng người dân Nghệ An và Hà Tĩnh... | (Thiếu đoạn mở đầu blocks[4]; blocks[4] nhảy thẳng sang heading '労働の暮らしから生まれた歌') | `array_mismatch` | Bản ja có 23 blocks (vi 24 blocks) do thiếu toàn bộ đoạn mở đầu vi blocks[4]; description cũng lấy nhầm đoạn thân bài. **→ Gợi ý:** Bổ sung bản dịch đoạn mở đầu vào blocks[4] và cập nhật description tương ứng. |
| `ko` | 🟠 HIGH | `blocks[4]` | Dân ca ví, giặm Nghệ Tĩnh là hai lối hát dân gian được lưu truyền trong cộng đồng người dân Nghệ An và Hà Tĩnh... | (Thiếu đoạn mở đầu blocks[4]; blocks[4] nhảy thẳng sang heading '노동 생활에서 태어난 노래') | `array_mismatch` | Bản ko có 23 blocks (vi 24 blocks) do thiếu toàn bộ đoạn mở đầu vi blocks[4]; description cũng lấy nhầm đoạn thân bài. **→ Gợi ý:** Bổ sung bản dịch đoạn mở đầu vào blocks[4] và cập nhật description tương ứng. |
| `zh` | 🟠 HIGH | `blocks[4]` | Dân ca ví, giặm Nghệ Tĩnh là hai lối hát dân gian được lưu truyền trong cộng đồng người dân Nghệ An và Hà Tĩnh... | (Thiếu đoạn mở đầu blocks[4]; blocks[4] nhảy thẳng sang heading '从劳动生活中诞生的歌声') | `array_mismatch` | Bản zh có 23 blocks (vi 24 blocks) do thiếu toàn bộ đoạn mở đầu vi blocks[4]; description cũng lấy nhầm đoạn thân bài. **→ Gợi ý:** Bổ sung bản dịch đoạn mở đầu vào blocks[4] và cập nhật description tương ứng. |
| `ja` | 🟡 MEDIUM | `blocks[6]` | Dân ca ví, giặm được hình thành từ đời sống lao động và sinh hoạt của người dân xứ Nghệ qua nhiều thế hệ. | ヴィー、ザムの民謡は、何世代にもわたるゲア地方の人々の労働と日常生活の中から生まれた。 | `wrong_place_name` | Phiên âm sai 'Nghệ' (xứ Nghệ) thành 'ゲア' (thiếu âm mũi, lặp lại ở blocks[5] và blocks[20]). **→ Gợi ý:** Sửa 'ゲア' thành 'ゲティン' hoặc 'ンゲ' (xứ Nghệ). |
| `en` | 🔵 LOW | `blocks[18]` | Tiết mục biểu diễn tại liên hoan dân ca ví, giặm Nghệ Tĩnh | A performance at the liên hoan dân ca ví, giặm Nghệ Tĩnh | `untranslated_term` | Để sót cụm 'liên hoan' tiếng Việt giữa câu tiếng Anh. **→ Gợi ý:** Sửa thành 'A performance at the Nghệ Tĩnh ví, giặm folk song festival'. |
