# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/quang-ninh/mieu-tien-cong`

- **Route:** `/van-hoa/quang-ninh/mieu-tien-cong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/quang-ninh/mieu-tien-cong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__quang-ninh__mieu-tien-cong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/quang-ninh/mieu-tien-cong | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/quang-ninh/mieu-tien-cong | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/quang-ninh/mieu-tien-cong | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/quang-ninh/mieu-tien-cong | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/quang-ninh/mieu-tien-cong | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/quang-ninh/mieu-tien-cong | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/quang-ninh/mieu-tien-cong | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[5], blocks[11]` | Lễ hội Tiên Công | 仙公会議 | `mistranslation` | Dịch sai nghĩa 'Lễ hội' thành '会議' (hội nghị/cuộc họp) trong tiếng Nhật. | 仙公祭り |
| `ja` | 🟡 MEDIUM | `headings[8..9], blocks[15..16]` | Đình Yên Giang / Chùa Đống Phúc | Yên Giang亭 / Đống Phúc寺 | `mixed_script_nearby_place` | Trộn chữ Latin tiếng Việt có dấu với Hán tự trong mục Địa điểm gần đây. | イエンザン亭 / ドンフック寺 |
| `ko` | 🟡 MEDIUM | `blocks[5], blocks[7]` | phường Phong Cốc / phường Kim Hoa | 퐁꼭坊 / 김호아坊 | `mixed_hanja_in_korean` | Lẫn chữ Hán '坊' vào giữa câu tiếng Hàn thay vì phiên âm hoặc dịch nghĩa. | 퐁꼭 프엉 / 김호아 프엉 |
| `ko` | 🟡 MEDIUM | `blocks[7]` | phủ Phụng Thiên | 푸엉티엔 부 | `wrong_place_name` | Phiên âm sai địa danh 'Phụng Thiên' thành '푸엉티엔' (giống Phương Thiên). | 풍티엔 부 |
| `ko` | 🟡 MEDIUM | `headings[8..9], blocks[15..16]` | Đình Yên Giang / Chùa Đống Phúc | Yên Giang 정자 / Đống Phúc 사찰 | `mixed_script_nearby_place` | Trộn chữ Latin tiếng Việt có dấu với tiếng Hàn trong mục Địa điểm gần đây. | 옌장 정 / 동푹 사찰 |
| `zh` | 🟡 MEDIUM | `blocks[7]` | phủ Phụng Thiên, thành Thăng Long | 升龙府奉天府 | `wrong_place_name` | Dịch sai 'thành Thăng Long' thành '升龙府' (trùng lặp cấp '府' với 奉天府). | 升龙城奉天府 |
| `zh` | 🟡 MEDIUM | `headings[8..9], blocks[15..16]` | Đình Yên Giang / Chùa Đống Phúc | Yên Giang古亭 / Đống Phúc寺 | `mixed_script_nearby_place` | Trộn chữ Latin tiếng Việt có dấu với chữ Hán trong mục Địa điểm gần đây. | 安兴亭 / 同福寺 |
| `de` | 🔵 LOW | `headings[7..9], blocks[14..16]` | Chùa Chanh / Đình Yên Giang / Chùa Đống Phúc | Chùa Chanh / Đình Yên Giang / Chùa Đống Phúc | `untranslated_nearby_place` | Các danh từ loại hình di tích (Chùa, Đình) trong Địa điểm gần đây chưa được dịch sang tiếng Đức. | Chanh-Pagode / Yên Giang-Gemeinschaftshaus / Đống Phúc-Pagode |
| `es` | 🔵 LOW | `headings[7..9], blocks[14..16]` | Chùa Chanh / Đình Yên Giang / Chùa Đống Phúc | Chùa Chanh / Đình Yên Giang / Chùa Đống Phúc | `untranslated_nearby_place` | Các danh từ loại hình di tích (Chùa, Đình) trong Địa điểm gần đây chưa được dịch sang tiếng Tây Ban Nha. | Pagoda Chanh / Casa comunal Yên Giang / Pagoda Đống Phúc |
| `fr` | 🔵 LOW | `headings[7..9], blocks[14..16]` | Chùa Chanh / Đình Yên Giang / Chùa Đống Phúc | Chùa Chanh / Đình Yên Giang / Chùa Đống Phúc | `untranslated_nearby_place` | Các danh từ loại hình di tích (Chùa, Đình) trong Địa điểm gần đây chưa được dịch sang tiếng Pháp. | Pagode Chanh / Maison communale Yên Giang / Pagode Đống Phúc |
