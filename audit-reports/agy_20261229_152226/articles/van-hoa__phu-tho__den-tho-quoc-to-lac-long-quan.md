# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/phu-tho/den-tho-quoc-to-lac-long-quan`

- **Route:** `/van-hoa/phu-tho/den-tho-quoc-to-lac-long-quan`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/phu-tho/den-tho-quoc-to-lac-long-quan
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__phu-tho__den-tho-quoc-to-lac-long-quan.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/den-tho-quoc-to-lac-long-quan | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/phu-tho/den-tho-quoc-to-lac-long-quan | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/phu-tho/den-tho-quoc-to-lac-long-quan | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/phu-tho/den-tho-quoc-to-lac-long-quan | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/den-tho-quoc-to-lac-long-quan | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/phu-tho/den-tho-quoc-to-lac-long-quan | 🔵 LOW | 2 | 0 | 0 | 2 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/phu-tho/den-tho-quoc-to-lac-long-quan | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `blocks[7]` | mình khoác long bào | draped in a long robe | `cultural_term_mistranslation` | 'long bào' nghĩa là áo bào thêu rồng (dragon robe), không phải áo dài ('long robe'). | draped in a dragon robe |
| `en` | 🟡 MEDIUM | `headings[6], blocks[14]` | Làng cổ Hùng Lô | cổ Hùng Lô Village | `untranslated_fragment` | Sót từ tiếng Việt 'cổ' (viết thường) giữa cụm tiếng Anh, đồng thời mất chữ 'Làng'. | Hung Lo Ancient Village |
| `fr` | 🟡 MEDIUM | `blocks[7]` | mình khoác long bào | le corps revêtu d'un long manteau | `cultural_term_mistranslation` | Dịch nhầm 'long bào' (áo rồng) thành 'long manteau' (áo khoác dài). | le corps revêtu d'une robe impériale (long bào) |
| `fr` | 🟡 MEDIUM | `blocks[8]` | tiêu binh rước Quốc kỳ và cờ Hội | portant le drapeau national et le drapeau de l'Association | `mistranslation` | 'cờ Hội' là cờ lễ hội, bị dịch nhầm thành 'drapeau de l'Association' (cờ của Hiệp hội). | le drapeau national et le drapeau du festival |
| `ja` | 🟡 MEDIUM | `headings[6], blocks[14]` | Làng cổ Hùng Lô | cổ Hùng Lô村 | `mixed_script_untranslated` | Sót từ tiếng Việt có dấu 'cổ' và tên riêng Latin lẫn với chữ Hán '村'. | フンロー古村 |
| `ko` | 🟡 MEDIUM | `blocks[4], blocks[9]` | của vùng Đất Tổ / hành trình về Đất Tổ | 땅의 조상 지역의 / 땅의 조상 지역을 찾는 | `mistranslation` | Dịch ngược trật tự thành 'tổ tiên của đất' (땅의 조상) thay vì 'vùng đất Tổ' (조상의 땅 / 시조의 땅). | 조상의 땅(시조의 땅) |
| `ko` | 🟡 MEDIUM | `blocks[8]` | đoàn hành lễ gồm tiêu binh rước Quốc kỳ và cờ Hội | 국기와 회기를 봉송하는 시범병 | `cultural_term_mistranslation` | 'tiêu binh' (lính danh dự/tiêu binh) bị dịch nhầm thành '시범병' (lính làm mẫu/biểu diễn). | 의장병 (또는 표병) |
| `ko` | 🟡 MEDIUM | `headings[6], blocks[14]` | Làng cổ Hùng Lô | cổ Hùng Lô 마을 | `untranslated_fragment` | Sót từ tiếng Việt có dấu 'cổ' lẫn với Hangul. | 흥로 고촌 |
| `zh` | 🟡 MEDIUM | `headings[6], blocks[14]` | Làng cổ Hùng Lô | cổ Hùng Lô村 | `mixed_script_untranslated` | Sót từ tiếng Việt có dấu 'cổ' và tên riêng Latin lẫn với chữ Hán '村'. | 雄炉古村 |
| `de` | 🔵 LOW | `blocks[6]` | phương đình | das quadratische Pavillon | `grammar_error` | Sai giống danh từ tiếng Đức: 'Pavillon' là giống đực (der/den Pavillon), không phải giống trung (das). | den quadratischen Pavillon |
| `de` | 🔵 LOW | `blocks[7]` | chân đi dép cỏ | Grasandalen an den Füßen | `typo` | Thiếu một chữ 's' trong từ ghép tiếng Đức 'Grassandalen'. | Grassandalen an den Füßen |
| `ja` | 🔵 LOW | `blocks[7]` | bức đại tự “Xích quang mãn địa” | 「Xích quang mãn địa」の大額 | `untranslated_fragment` | Bức đại tự Hán tự để nguyên chữ Quốc ngữ có dấu trong văn bản tiếng Nhật thay vì Kanji. | 「赤光満地」の大額 |
