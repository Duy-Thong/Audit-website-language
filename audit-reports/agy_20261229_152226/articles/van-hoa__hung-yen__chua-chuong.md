# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hung-yen/chua-chuong`

- **Route:** `/van-hoa/hung-yen/chua-chuong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hung-yen/chua-chuong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hung-yen__chua-chuong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hung-yen/chua-chuong | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hung-yen/chua-chuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hung-yen/chua-chuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hung-yen/chua-chuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hung-yen/chua-chuong | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hung-yen/chua-chuong | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hung-yen/chua-chuong | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `description` | với kiến trúc "Nội công ngoại quốc" | mit der Architektur „innen öffentlich... | `cultural_term` | Dịch sai thuật ngữ kiến trúc "Nội công ngoại quốc" thành "innen öffentlich, außen national" (tương tự ở blocks[6]). | mit der Architektur im Stil „Nội công ngoại quốc“ |
| `en` | 🟠 HIGH | `description` | Chùa Chuông mang nét đẹp cổ kính với kiến trúc "Nội công ngoại quốc". | Chuong Pagoda has an ancient beauty with 'inner public, outer private' architecture. | `cultural_term` | Dịch sai nghiêm trọng thuật ngữ kiến trúc "Nội công ngoại quốc" (chữ Công 工 ở trong, chữ Quốc 国 ở ngoài) thành "inner public, outer private" (tương tự ở blocks[6]). | Chuong Pagoda has an ancient beauty with the "Noi cong ngoai quoc" architectural layout. |
| `fr` | 🟠 HIGH | `description` | với kiến trúc "Nội công ngoại quốc" | avec une architecture « intérieure publique... | `cultural_term` | Dịch sai thuật ngữ kiến trúc "Nội công ngoại quốc" thành "intérieure publique, extérieur national" (tương tự ở blocks[6]). | avec une architecture de type « Nội công ngoại quốc » |
| `de` | 🟡 MEDIUM | `blocks[6]` | lầu chuông, lầu khánh | Glockenturm, Khánh-Pavillon | `untranslated_fragment` | Sót từ tiếng Việt "Khánh" chưa dịch sang tiếng Đức ("Klangstein"). | Glockenturm, Klangstein-Pavillon |
| `en` | 🟡 MEDIUM | `blocks[6]` | dẫn thẳng tới nhà Tiền đường, Thiêu hương, Thượng điện, Nhà Tổ, Nhà Mẫu, lầu chuông, lầu khánh | leading directly to the Tien Duong, Thieu Huong, Thuong Dien, Nha To, Nha Mau, bell tower, khánh tower | `untranslated_fragment` | Sót từ tiếng Việt "khánh" chưa dịch sang tiếng Anh ("stone chime" / "khanh gong"). | bell tower, stone chime tower |
| `fr` | 🟡 MEDIUM | `blocks[6]` | lầu chuông, lầu khánh | au pavillon de la cloche, au pavillon du khánh | `untranslated_fragment` | Sót từ tiếng Việt "khánh" chưa dịch hoặc giải thích ("gong de pierre"). | au pavillon de la cloche, au pavillon du gong de pierre |
