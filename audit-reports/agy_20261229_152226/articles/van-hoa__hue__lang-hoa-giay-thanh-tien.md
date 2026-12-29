# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hue/lang-hoa-giay-thanh-tien`

- **Route:** `/van-hoa/hue/lang-hoa-giay-thanh-tien`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hue/lang-hoa-giay-thanh-tien
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hue__lang-hoa-giay-thanh-tien.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hue/lang-hoa-giay-thanh-tien | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hue/lang-hoa-giay-thanh-tien | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hue/lang-hoa-giay-thanh-tien | 🟡 MEDIUM | 5 | 0 | 4 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hue/lang-hoa-giay-thanh-tien | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hue/lang-hoa-giay-thanh-tien | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hue/lang-hoa-giay-thanh-tien | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hue/lang-hoa-giay-thanh-tien | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `headings[6], blocks[18]` | Bảo tàng Cổ vật Cung đình | Cổ vật Cung đình Museum | `leftover_vietnamese` | Cụm từ tiếng Việt 'Cổ vật Cung đình' (có dấu) bị sót chưa dịch trong tên địa điểm tiếng Anh. | Museum of Royal Antiquities |
| `ja` | 🟡 MEDIUM | `headings[4], blocks[16]` | Làng Sình | Sình村 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt 'Sình' với chữ Hán '村' trong tiếng Nhật. | シン村 |
| `ja` | 🟡 MEDIUM | `headings[6], blocks[18]` | Bảo tàng Cổ vật Cung đình | Cổ vật Cung đình博物館 | `mixed_script` | Trộn cụm từ tiếng Việt có dấu 'Cổ vật Cung đình' với chữ Hán '博物館' trong tiếng Nhật. | 宮廷古物博物館 |
| `ko` | 🟡 MEDIUM | `blocks[11]` | tại Hồ Tịnh Tâm | 띠엔떰 호수에서 | `proper_noun_error` | Phiên âm sai địa danh 'Hồ Tịnh Tâm' thành '띠엔떰' (giống Tiên Tâm). | 띤떰 호수에서 |
| `ko` | 🟡 MEDIUM | `blocks[4]` | nay thuộc phường Dương Nỗ, thành phố Huế | 현재 후에시 즈엉노坊에 속하며 | `mixed_script` | Trộn chữ Hán '坊' vào giữa câu tiếng Hàn (Hangul). | 현재 후에시 즈엉노방에 속하며 |
| `ko` | 🟡 MEDIUM | `headings[4], blocks[16]` | Làng Sình | Sình 마을 | `mixed_script` | Sót từ tiếng Việt có dấu 'Sình' trước từ tiếng Hàn '마을'. | 싱 마을 |
| `ko` | 🟡 MEDIUM | `headings[6], blocks[18]` | Bảo tàng Cổ vật Cung đình | Cổ vật Cung đình 박물관 | `mixed_script` | Sót cụm từ tiếng Việt có dấu 'Cổ vật Cung đình' trước từ tiếng Hàn '박물관'. | 황실 고물 박물관 |
| `zh` | 🟡 MEDIUM | `headings[4], blocks[16]` | Làng Sình | Sình村 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt 'Sình' với chữ Hán '村'. | 仕村（或辛村） |
| `zh` | 🟡 MEDIUM | `headings[6], blocks[18]` | Bảo tàng Cổ vật Cung đình | Cổ vật Cung đình博物馆 | `mixed_script` | Trộn cụm từ tiếng Việt có dấu 'Cổ vật Cung đình' với chữ Hán '博物馆'. | 宫廷古物博物馆 |
| `de` | 🔵 LOW | `blocks[9], blocks[12]` | Đằng sau mỗi cành hoa / những cành hoa giấy | Hinter jedem Blumen zweig / diese Papierblumen zweige | `spelling_grammar` | Tách sai khoảng trắng giữa từ ghép tiếng Đức ('Blumen zweig', 'Papierblumen zweige'). | Blumenzweig / Papierblumenzweige |
| `ja` | 🔵 LOW | `blocks[4], blocks[13]` | Nằm bên bờ hạ lưu sông Hương... vẻ đẹp văn hóa của Cố đô. | 「フオン川下流のほとりに位置する...示唆に富むイメージとなっています。」 | `formatting_artifact` | Toàn bộ thân bài tiếng Nhật bị bọc trong cặp dấu ngoặc kép thừa 「...」 ở blocks[4] và blocks[13]. | Xóa dấu 「 ở đầu blocks[4] và dấu 」 ở cuối blocks[13]. |
| `ko` | 🔵 LOW | `blocks[11]` | công nhận Điểm du lịch Làng nghề truyền thống Hoa giấy Thanh Tiên – Tranh dân gian làng Sình. | 타인티엔 전통 종이꽃 공예 마을 – 싱 마을 민화 관광지를 관광지로 인정했습니다. | `redundancy` | Lặp từ '관광지를 관광지로' (công nhận điểm du lịch ... là điểm du lịch). | 타인티엔 전통 종이꽃 공예 마을 – 싱 마을 민화를 관광지로 지정했습니다. |
