# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dan-toc-chut-gin-giu-ban-sac-van-hoa-giua-dai-ngan-truong-son`

- **Route:** `/van-hoa/dan-toc-chut-gin-giu-ban-sac-van-hoa-giua-dai-ngan-truong-son`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dan-toc-chut-gin-giu-ban-sac-van-hoa-giua-dai-ngan-truong-son
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dan-toc-chut-gin-giu-ban-sac-van-hoa-giua-dai-ngan-truong-son.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dan-toc-chut-gin-giu-ban-sac-van-hoa-giua-dai-ngan-truong-son | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dan-toc-chut-gin-giu-ban-sac-van-hoa-giua-dai-ngan-truong-son | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dan-toc-chut-gin-giu-ban-sac-van-hoa-giua-dai-ngan-truong-son | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dan-toc-chut-gin-giu-ban-sac-van-hoa-giua-dai-ngan-truong-son | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dan-toc-chut-gin-giu-ban-sac-van-hoa-giua-dai-ngan-truong-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dan-toc-chut-gin-giu-ban-sac-van-hoa-giua-dai-ngan-truong-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dan-toc-chut-gin-giu-ban-sac-van-hoa-giua-dai-ngan-truong-son | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `blocks[4]` | Sinh sống chủ yếu ở vùng núi phía tây tỉnh Quảng Trị và một phần Hà Tĩnh, người Chứt gồm năm nhóm địa phương... | (Thiếu đoạn mở đầu blocks[4]; blocks[4] nhảy thẳng sang heading 'The Chứt community...') | `array_mismatch` | Bản en có 43 blocks (vi 44 blocks) do thiếu toàn bộ đoạn mở đầu vi blocks[4]; description cũng lấy nhầm đoạn thân bài. **→ Gợi ý:** Bổ sung bản dịch đoạn mở đầu vào blocks[4] và cập nhật description tương ứng. |
| `ja` | 🟠 HIGH | `blocks[4]` | Sinh sống chủ yếu ở vùng núi phía tây tỉnh Quảng Trị và một phần Hà Tĩnh, người Chứt gồm năm nhóm địa phương... | (Thiếu đoạn mở đầu blocks[4]; blocks[4] nhảy thẳng sang heading 'チュット族コミュニティ...') | `array_mismatch` | Bản ja có 43 blocks (vi 44 blocks) do thiếu toàn bộ đoạn mở đầu vi blocks[4]; description cũng lấy nhầm đoạn thân bài. **→ Gợi ý:** Bổ sung bản dịch đoạn mở đầu vào blocks[4] và cập nhật description tương ứng. |
| `ko` | 🟠 HIGH | `blocks[38]` | một số hộ dân còn thử nghiệm trồng cây dó trầm trên đất nương đồi, mở thêm hướng phát triển kinh tế cho gia đình. | 일부 가구가 언덕 밭에 두충나무를 시험 재배하며 가정 경제 발전의 방향을 더 열었다. | `mistranslation` | Dịch sai 'cây dó trầm' (trầm hương) thành '두충나무' (cây đỗ trọng). **→ Gợi ý:** Sửa '두충나무' thành '침향나무' (cây dó trầm). |
| `ko` | 🟠 HIGH | `blocks[4]` | Sinh sống chủ yếu ở vùng núi phía tây tỉnh Quảng Trị và một phần Hà Tĩnh, người Chứt gồm năm nhóm địa phương... | (Thiếu đoạn mở đầu blocks[4]; blocks[4] nhảy thẳng sang heading '쯧족 공동체...') | `array_mismatch` | Bản ko có 43 blocks (vi 44 blocks) do thiếu toàn bộ đoạn mở đầu vi blocks[4]; description cũng lấy nhầm đoạn thân bài. **→ Gợi ý:** Bổ sung bản dịch đoạn mở đầu vào blocks[4] và cập nhật description tương ứng. |
| `zh` | 🟠 HIGH | `blocks[4]` | Sinh sống chủ yếu ở vùng núi phía tây tỉnh Quảng Trị và một phần Hà Tĩnh, người Chứt gồm năm nhóm địa phương... | (Thiếu đoạn mở đầu blocks[4]; blocks[4] nhảy thẳng sang heading '哲族社区...') | `array_mismatch` | Bản zh có 43 blocks (vi 44 blocks) do thiếu toàn bộ đoạn mở đầu vi blocks[4]; description cũng lấy nhầm đoạn thân bài. **→ Gợi ý:** Bổ sung bản dịch đoạn mở đầu vào blocks[4] và cập nhật description tương ứng. |
