# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hue/lang-dan-lat-bao-la`

- **Route:** `/van-hoa/hue/lang-dan-lat-bao-la`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hue/lang-dan-lat-bao-la
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hue__lang-dan-lat-bao-la.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hue/lang-dan-lat-bao-la | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hue/lang-dan-lat-bao-la | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hue/lang-dan-lat-bao-la | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hue/lang-dan-lat-bao-la | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hue/lang-dan-lat-bao-la | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hue/lang-dan-lat-bao-la | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hue/lang-dan-lat-bao-la | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `headings[5], blocks[15]` | Làng hoa giấy Thanh Tiên | hoa giấy Thanh Tiên Village | `leftover_vietnamese` | Cụm từ tiếng Việt 'hoa giấy' (viết thường) bị sót lại chưa dịch trong tên làng nghề tiếng Anh. | Thanh Tiên Paper Flower Village |
| `ja` | 🟡 MEDIUM | `headings[5], blocks[15]` | Làng hoa giấy Thanh Tiên | hoa giấy Thanh Tiên村 | `leftover_vietnamese` | Cụm từ tiếng Việt 'hoa giấy' bị sót lại chưa dịch trong tên làng nghề tiếng Nhật. | タインティエン紙花村 |
| `ja` | 🟡 MEDIUM | `headings[9], blocks[19]` | tại đường Mai Thúc Loan | マイルアン・トゥック・ロアン通りにある | `wrong_name` | Tên đường 'Mai Thúc Loan' bị phiên âm sai thành 'マイルアン・トゥック・ロアン' (dư âm 'ルアン' ở chữ Mai). | マイ・トゥック・ロアン通りにある |
| `ko` | 🟡 MEDIUM | `blocks[9], blocks[10]` | UBND tỉnh Thừa Thiên Huế | 티엔후에성 인민위원회 | `wrong_name` | Thiếu chữ 'Thừa' (트어) trong tên tỉnh Thừa Thiên Huế, chỉ viết là '티엔후에성' (Thiên Huế). | 트어티엔후에성 인민위원회 |
| `ko` | 🟡 MEDIUM | `headings[5], blocks[15]` | Làng hoa giấy Thanh Tiên | hoa giấy Thanh Tiên 마을 | `leftover_vietnamese` | Cụm từ tiếng Việt 'hoa giấy' bị sót lại chưa dịch trong tên làng nghề tiếng Hàn. | 타인티엔 종이꽃 마을 |
| `zh` | 🟡 MEDIUM | `headings[5], blocks[15]` | Làng hoa giấy Thanh Tiên | hoa giấy Thanh Tiên村 | `leftover_vietnamese` | Cụm từ tiếng Việt 'hoa giấy' bị sót lại chưa dịch trong tên làng nghề tiếng Trung. | 清仙纸花村 |
| `fr` | 🔵 LOW | `blocks[5]` | rổ, rá, thúng, mủng | des paniers, des van, des hottes | `grammar` | Thiếu 's' số nhiều sau mạo từ 'des' ('des van'). | des vans |
| `zh` | 🔵 LOW | `blocks[6]` | đòi hỏi sự khéo léo và kinh nghiệm | 都需要灵巧和經驗 | `mixed_script` | Lẫn chữ phồn thể '經驗' trong văn bản tiếng Trung giản thể. | 都需要灵巧和经验 |
