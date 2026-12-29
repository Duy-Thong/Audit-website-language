# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hung-yen/dinh-nom`

- **Route:** `/van-hoa/hung-yen/dinh-nom`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hung-yen/dinh-nom
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hung-yen__dinh-nom.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hung-yen/dinh-nom | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hung-yen/dinh-nom | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hung-yen/dinh-nom | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hung-yen/dinh-nom | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hung-yen/dinh-nom | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hung-yen/dinh-nom | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hung-yen/dinh-nom | 🟠 HIGH | 2 | 1 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟠 HIGH | `blocks[4]` | Đình Nôm (tên gọi chính thức là Đình Đại Đồng hay Đình Tam Giang)... | El Casa comunal Nôm (cuyo nombre oficial es Đình Đại Đồng o Đình Tam Giang)... | `grammar_error` | Sai giống danh từ tiếng Tây Ban Nha: 'Casa' là giống cái, không thể dùng 'El Casa comunal Nôm' (lỗi lặp lại 7 lần từ blocks[4] đến blocks[8]). | Sửa tất cả 'El Casa comunal Nôm' thành 'La Casa comunal Nôm'. |
| `fr` | 🟠 HIGH | `blocks[4]` | Đình Nôm (tên gọi chính thức là Đình Đại Đồng hay Đình Tam Giang)... | Le Maison communale Nôm (officiellement appelé Đình Đại Đồng ou Đình Tam Giang)... | `grammar_error` | Sai giống danh từ tiếng Pháp: 'Maison' là giống cái, không thể dùng 'Le Maison communale Nôm' (lỗi lặp lại 7 lần từ blocks[4] đến blocks[8]). | Sửa tất cả 'Le Maison communale Nôm' thành 'La Maison communale Nôm' (và 'appelée', 'située'). |
| `es` | 🟡 MEDIUM | `blocks[7]` | ngói mũi hài... bức cốn, đầu dư... cung cấm... hoành phi, câu đối | tejas mũi hài... los paneles cốn y los extremos dư... cung cấm... los paneles hoành phi, los câu đối | `untranslated_term` | Nhiều từ tiếng Việt bị để nguyên giữa câu tiếng Tây Ban Nha không có giải thích (cùng 'giải vũ' ở blocks[6]). | Dịch sang tiếng Tây Ban Nha (như 'galerías laterales', 'cámara sagrada', 'tablillas horizontales y pareados'). |
| `ko` | 🟡 MEDIUM | `blocks[4]` | Đình Nôm là nơi tôn thờ Đức Thánh Tam Giang. | 딘놈은 딱타인땀장을 모시는 곳입니다. | `wrong_name` | 'Đức Thánh Tam Giang' bị phiên âm sai thành '딱타인땀장' ('딱' không khớp 'Đức'; lặp lại ở description và blocks[5]). | Sửa thành '득타인땀장(땀장 성인)'. |
| `ko` | 🟡 MEDIUM | `description` | Nơi đây nổi bật với kiến trúc chữ Quốc bề thế | 웅장한 国자형 건축, 정교한 철목 조각 예술 | `mixed_characters` | Trộn chữ Hán giản thể '国' trực tiếp vào câu tiếng Hàn không có Hangul. | Sửa thành '국(国)자형 건축' hoặc '국자형 건축'. |
| `ko` | 🔵 LOW | `blocks[7]` | các bộ vì kèo "chồng rường giá chiêng", bức cốn, đầu dư | "총르엉자찌엉" 구조의 트러스, 꼰, 다우 등은 옛 장인들이 수작업으로 | `untranslated_term` | 'đầu dư' bị cắt mất chữ 'dư' thành '다우' và để nguyên phiên âm không giải thích. | Dịch nghĩa các bộ phận kiến trúc gỗ sang tiếng Hàn. |
