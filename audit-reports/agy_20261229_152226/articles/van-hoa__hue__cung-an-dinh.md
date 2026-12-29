# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hue/cung-an-dinh`

- **Route:** `/van-hoa/hue/cung-an-dinh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hue/cung-an-dinh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hue__cung-an-dinh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hue/cung-an-dinh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hue/cung-an-dinh | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hue/cung-an-dinh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hue/cung-an-dinh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hue/cung-an-dinh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hue/cung-an-dinh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hue/cung-an-dinh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `headings[8]` | Nhà lưu niệm thời niên thiếu của Chủ tịch Hồ Chí Minh tại đường Mai Thúc Loan | マイルアン・トゥック・ロアン通りにあるホー・チ・ミン主席の少年時代の記念館 | `wrong_proper_noun` | Tên đường 'Mai Thúc Loan' bị phiên âm sai thành 'マイルアン・トゥック・ロアン' (lặp lại ở blocks[21]). | マイ・トゥック・ロアン通りにあるホー・チ・ミン主席の少年時代の記念館 |
| `de` | 🟡 MEDIUM | `blocks[9]` | tồn tại với tứ linh, tứ quý, bát bửu và hoa văn truyền thống | existiert neben tứ linh, tứ quý, bát bửu und traditionellen Ornamenten | `untranslated_fragment` | Các thuật ngữ văn hóa tiếng Việt ('tứ linh', 'tứ quý', 'bát bửu') bị sót nguyên dạng giữa câu tiếng Đức. | existiert neben den vier heiligen Tieren, den vier edlen Pflanzen, den acht Kostbarkeiten und traditionellen Ornamenten |
| `en` | 🟡 MEDIUM | `headings[6]` | Bảo tàng Cổ vật Cung đình | Cổ vật Cung đình Museum | `untranslated_fragment` | Cụm từ tiếng Việt 'Cổ vật Cung đình' bị sót nguyên dạng trong tiêu đề tiếng Anh (lặp lại ở blocks[19]). | Museum of Royal Antiquities |
| `fr` | 🟡 MEDIUM | `blocks[9]` | tồn tại với tứ linh, tứ quý, bát bửu và hoa văn truyền thống | coexiste avec les tứ linh, tứ quý, bát bửu et motifs traditionnels | `untranslated_fragment` | Các thuật ngữ văn hóa tiếng Việt ('tứ linh', 'tứ quý', 'bát bửu') bị sót nguyên dạng giữa câu tiếng Pháp. | coexiste avec les quatre animaux sacrés, les quatre plantes précieuses, les huit trésors et les motifs traditionnels |
| `ja` | 🟡 MEDIUM | `headings[6]` | Bảo tàng Cổ vật Cung đình | Cổ vật Cung đình博物館 | `untranslated_fragment` | Cụm từ tiếng Việt 'Cổ vật Cung đình' bị sót nguyên dạng trước '博物館' (lặp lại ở blocks[19]). | 宮廷古物博物館 |
| `ko` | 🟡 MEDIUM | `headings[6]` | Bảo tàng Cổ vật Cung đình | Cổ vật Cung đình 박물관 | `untranslated_fragment` | Cụm từ tiếng Việt 'Cổ vật Cung đình' bị sót nguyên dạng trong tiêu đề tiếng Hàn (lặp lại ở blocks[19]). | 황실 고물 박물관 |
| `zh` | 🟡 MEDIUM | `headings[6]` | Bảo tàng Cổ vật Cung đình | Cổ vật Cung đình博物馆 | `untranslated_fragment` | Cụm từ tiếng Việt 'Cổ vật Cung đình' bị sót nguyên dạng trước '博物馆' (lặp lại ở blocks[19]). | 宫廷古物博物馆 |
