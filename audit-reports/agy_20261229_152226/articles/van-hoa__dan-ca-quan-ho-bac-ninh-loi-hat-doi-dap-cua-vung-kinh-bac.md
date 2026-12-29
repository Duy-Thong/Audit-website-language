# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dan-ca-quan-ho-bac-ninh-loi-hat-doi-dap-cua-vung-kinh-bac`

- **Route:** `/van-hoa/dan-ca-quan-ho-bac-ninh-loi-hat-doi-dap-cua-vung-kinh-bac`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dan-ca-quan-ho-bac-ninh-loi-hat-doi-dap-cua-vung-kinh-bac
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dan-ca-quan-ho-bac-ninh-loi-hat-doi-dap-cua-vung-kinh-bac.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dan-ca-quan-ho-bac-ninh-loi-hat-doi-dap-cua-vung-kinh-bac | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dan-ca-quan-ho-bac-ninh-loi-hat-doi-dap-cua-vung-kinh-bac | 🟠 HIGH | 3 | 1 | 1 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dan-ca-quan-ho-bac-ninh-loi-hat-doi-dap-cua-vung-kinh-bac | 🟠 HIGH | 3 | 3 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dan-ca-quan-ho-bac-ninh-loi-hat-doi-dap-cua-vung-kinh-bac | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dan-ca-quan-ho-bac-ninh-loi-hat-doi-dap-cua-vung-kinh-bac | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dan-ca-quan-ho-bac-ninh-loi-hat-doi-dap-cua-vung-kinh-bac | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dan-ca-quan-ho-bac-ninh-loi-hat-doi-dap-cua-vung-kinh-bac | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks[4]` | Dân ca quan họ Bắc Ninh là lối hát đối đáp giữa liền anh và liền chị vùng Kinh Bắc. Hát quan họ truyền thống... | (Thiếu đoạn mở đầu blocks[4]; blocks[4] nhảy thẳng sang heading 'Ursprung des Quan-Họ...') | `array_mismatch` | Bản de có 23 blocks (vi 24 blocks) do thiếu toàn bộ đoạn mở đầu vi blocks[4]; description cũng lấy nhầm đoạn thân bài. **→ Gợi ý:** Bổ sung bản dịch đoạn mở đầu vào blocks[4] và cập nhật description tương ứng. |
| `en` | 🟠 HIGH | `blocks[4]` | Dân ca quan họ Bắc Ninh là lối hát đối đáp giữa liền anh và liền chị vùng Kinh Bắc. Hát quan họ truyền thống... | (Thiếu đoạn mở đầu blocks[4]; blocks[4] nhảy thẳng sang heading 'Origin of Quan Ho...') | `array_mismatch` | Bản en có 23 blocks (vi 24 blocks) do thiếu toàn bộ đoạn mở đầu vi blocks[4]; description cũng lấy nhầm đoạn thân bài. **→ Gợi ý:** Bổ sung bản dịch đoạn mở đầu vào blocks[4] và cập nhật description tương ứng. |
| `es` | 🟠 HIGH | `blocks[4]` | Dân ca quan họ Bắc Ninh là lối hát đối đáp giữa liền anh và liền chị vùng Kinh Bắc. Hát quan họ truyền thống... | (Thiếu đoạn mở đầu blocks[4]; blocks[4] nhảy thẳng sang heading 'Origen del quan họ...') | `array_mismatch` | Bản es có 23 blocks (vi 24 blocks) do thiếu toàn bộ đoạn mở đầu vi blocks[4]; description cũng lấy nhầm đoạn thân bài. **→ Gợi ý:** Bổ sung bản dịch đoạn mở đầu vào blocks[4] và cập nhật description tương ứng. |
| `fr` | 🟠 HIGH | `blocks[4]` | Dân ca quan họ Bắc Ninh là lối hát đối đáp giữa liền anh và liền chị vùng Kinh Bắc. Hát quan họ truyền thống... | (Thiếu đoạn mở đầu blocks[4]; blocks[4] nhảy thẳng sang heading 'Origines du quan họ...') | `array_mismatch` | Bản fr có 23 blocks (vi 24 blocks) do thiếu toàn bộ đoạn mở đầu vi blocks[4]; description cũng lấy nhầm đoạn thân bài. **→ Gợi ý:** Bổ sung bản dịch đoạn mở đầu vào blocks[4] và cập nhật description tương ứng. |
| `ja` | 🟠 HIGH | `blocks[4]` | Dân ca quan họ Bắc Ninh là lối hát đối đáp giữa liền anh và liền chị vùng Kinh Bắc. Hát quan họ truyền thống... | (Thiếu đoạn mở đầu blocks[4]; blocks[4] nhảy thẳng sang heading '伝説と結義の習俗...') | `array_mismatch` | Bản ja có 23 blocks (vi 24 blocks) do thiếu toàn bộ đoạn mở đầu vi blocks[4]; description cũng lấy nhầm đoạn thân bài. **→ Gợi ý:** Bổ sung bản dịch đoạn mở đầu vào blocks[4] và cập nhật description tương ứng. |
| `ko` | 🟠 HIGH | `blocks[16]` | Canh hát có phần xã giao mời trầu, mời nước. | 노래판에는 차와 물을 권하는 사교의 순서가 있다. | `mistranslation` | Dịch sai 'mời trầu' (trầu cau) thành '차' (trà). **→ Gợi ý:** Sửa '차와 물' thành '빈랑(trầu)과 물'. |
| `ko` | 🟠 HIGH | `blocks[4]` | Dân ca quan họ Bắc Ninh là lối hát đối đáp giữa liền anh và liền chị vùng Kinh Bắc. Hát quan họ truyền thống... | (Thiếu đoạn mở đầu blocks[4]; blocks[4] nhảy thẳng sang heading '전설과 결의(結義)...') | `array_mismatch` | Bản ko có 23 blocks (vi 24 blocks) do thiếu toàn bộ đoạn mở đầu vi blocks[4]; description cũng lấy nhầm đoạn thân bài. **→ Gợi ý:** Bổ sung bản dịch đoạn mở đầu vào blocks[4] và cập nhật description tương ứng. |
| `ko` | 🟠 HIGH | `blocks[6]` | trong đó làng Viêm Xá, tên nôm là làng Diềm, được nhắc đến nhiều nhất. | 그중에서도 냄(Viêm Xá) 마을, 속칭 지엠(Diềm) 마을이 가장 많이 언급된다. | `wrong_place_name` | Phiên âm sai tên làng 'Viêm Xá' thành '냄' (lặp lại ở blocks[20]). **→ Gợi ý:** Sửa '냄(Viêm Xá)' thành '비엠싸(Viêm Xá)'. |
| `zh` | 🟠 HIGH | `blocks[4]` | Dân ca quan họ Bắc Ninh là lối hát đối đáp giữa liền anh và liền chị vùng Kinh Bắc. Hát quan họ truyền thống... | (Thiếu đoạn mở đầu blocks[4]; blocks[4] nhảy thẳng sang heading '从传说与结契习俗...') | `array_mismatch` | Bản zh có 23 blocks (vi 24 blocks) do thiếu toàn bộ đoạn mở đầu vi blocks[4]; description cũng lấy nhầm đoạn thân bài. **→ Gợi ý:** Bổ sung bản dịch đoạn mở đầu vào blocks[4] và cập nhật description tương ứng. |
| `zh` | 🟠 HIGH | `blocks[7]` | kể về hai vị quan quê ở làng Diềm và làng Bịu, kết bạn với nhau khi về hưu. | 讲述炎舍村与侬村两位同乡官员，退休后结为好友。 | `wrong_place_name` | Dịch sai tên 'làng Bịu' thành '侬村' (làng Nùng/Nông). **→ Gợi ý:** Sửa '侬村' thành 'Bịu村' (hoặc '标村'). |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Canh hát có phần xã giao mời trầu, mời nước. | 歌の会にはtrầuや水を勧める社交の場面がある。 | `untranslated_term` | Để sót từ tiếng Việt 'trầu' giữa câu tiếng Nhật. **→ Gợi ý:** Dịch 'trầu' thành 'キンマ' (hoặc 'キンマ（trầu）'). |
| `ja` | 🔵 LOW | `blocks[17]` | Nhóm liền anh và liền chị đứng đối diện nhau hát giao duyên, đối đáp | liền anhとliền chịの組が向かい合って立ち、giao duyênの歌を掛け合いで歌う。 | `untranslated_term` | Để sót từ tiếng Việt 'giao duyên' giữa câu tiếng Nhật. **→ Gợi ý:** Dịch 'hát giao duyên' thành '恋の掛け合い歌' hoặc '相聞の歌'. |
