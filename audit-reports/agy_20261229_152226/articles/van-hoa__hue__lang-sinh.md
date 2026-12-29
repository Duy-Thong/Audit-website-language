# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hue/lang-sinh`

- **Route:** `/van-hoa/hue/lang-sinh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hue/lang-sinh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hue__lang-sinh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hue/lang-sinh | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hue/lang-sinh | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hue/lang-sinh | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hue/lang-sinh | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hue/lang-sinh | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hue/lang-sinh | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hue/lang-sinh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `title` | Làng Sình - Huế \| Deep Culture | ラム・シン村 - フエ \| Deep Culture | `wrong_name` | Dịch sai tên địa danh "Làng Sình" thành "ラム・シン村" (làng Lam Sình), lặp lại xuyên suốt h1, description, headings và blocks. | シン村 - フエ \| Deep Culture |
| `en` | 🟡 MEDIUM | `headings[4]` | Làng hoa giấy Thanh Tiên | hoa giấy Thanh Tiên Village | `untranslated_fragment` | Cụm từ tiếng Việt "hoa giấy" bị sót chưa dịch sang tiếng Anh (tương tự ở blocks[20]). | Thanh Tiên Paper Flower Village |
| `en` | 🟡 MEDIUM | `headings[6]` | Bảo tàng Cổ vật Cung đình | Cổ vật Cung đình Museum | `untranslated_fragment` | Cụm từ tiếng Việt "Cổ vật Cung đình" bị sót chưa dịch sang tiếng Anh (tương tự ở blocks[22]). | Museum of Royal Antiquities |
| `ja` | 🟡 MEDIUM | `headings[4]` | Làng hoa giấy Thanh Tiên | hoa giấy Thanh Tiên村 | `untranslated_fragment` | Cụm từ tiếng Việt "hoa giấy" bị sót chưa dịch sang tiếng Nhật và ghép trực tiếp với chữ Hán "村" (tương tự ở blocks[20]). | タインティエン紙花村 |
| `ja` | 🟡 MEDIUM | `headings[6]` | Bảo tàng Cổ vật Cung đình | Cổ vật Cung đình博物館 | `untranslated_fragment` | Cụm từ tiếng Việt "Cổ vật Cung đình" bị sót chưa dịch sang tiếng Nhật và ghép với "博物館" (tương tự ở blocks[22]). | 宮廷古物博物館 |
| `ko` | 🟡 MEDIUM | `blocks[4]` | nay thuộc phường Dương Nỗ, thành phố Huế | 현재 후에시 즈엉노坊에 속해 있는 | `mixed_script` | Trộn chữ Hán "坊" vào giữa câu tiếng Hàn. | 현재 후에시 즈엉노방에 속해 있는 |
| `ko` | 🟡 MEDIUM | `headings[4]` | Làng hoa giấy Thanh Tiên | hoa giấy Thanh Tiên 마을 | `untranslated_fragment` | Cụm từ tiếng Việt "hoa giấy" bị sót chưa dịch sang tiếng Hàn (tương tự ở blocks[20]). | 타인티엔 종이꽃 마을 |
| `ko` | 🟡 MEDIUM | `headings[6]` | Bảo tàng Cổ vật Cung đình | Cổ vật Cung đình 박물관 | `untranslated_fragment` | Cụm từ tiếng Việt "Cổ vật Cung đình" bị sót chưa dịch sang tiếng Hàn (tương tự ở blocks[22]). | 황실 고물 박물관 |
| `zh` | 🟡 MEDIUM | `headings[4]` | Làng hoa giấy Thanh Tiên | hoa giấy Thanh Tiên村 | `untranslated_fragment` | Cụm từ tiếng Việt "hoa giấy" bị sót chưa dịch sang tiếng Trung và ghép với "村" (tương tự ở blocks[20]). | 清仙纸花村 |
| `zh` | 🟡 MEDIUM | `headings[6]` | Bảo tàng Cổ vật Cung đình | Cổ vật Cung đình博物馆 | `untranslated_fragment` | Cụm từ tiếng Việt "Cổ vật Cung đình" bị sót chưa dịch sang tiếng Trung và ghép với "博物馆" (tương tự ở blocks[22]). | 宫廷古物博物馆 |
| `de` | 🔵 LOW | `blocks[7]` | Những gam màu xanh, vàng, đỏ, đen hay lục được phối hợp mạnh mẽ | Die Farbtöne Grün, Gelb, Rot, Schwarz oder Grün werden kraftvoll kombiniert | `mistranslation` | Cả "xanh" và "lục" đều bị dịch thành "Grün", gây lặp từ vô nghĩa. | Die Farbtöne Blau, Gelb, Rot, Schwarz oder Grün werden kraftvoll kombiniert |
| `fr` | 🔵 LOW | `blocks[7]` | Những gam màu xanh, vàng, đỏ, đen hay lục được phối hợp mạnh mẽ | Les gammes de couleurs vertes, jaunes, rouges, noires ou vertes sont combinées avec force | `mistranslation` | Cả "xanh" và "lục" đều bị dịch thành "vertes", gây lặp từ vô nghĩa. | Les gammes de couleurs bleues, jaunes, rouges, noires ou vertes sont combinées avec force |
