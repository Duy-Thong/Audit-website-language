# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hung-yen/den-da-trach-den-hoa`

- **Route:** `/van-hoa/hung-yen/den-da-trach-den-hoa`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hung-yen/den-da-trach-den-hoa
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hung-yen__den-da-trach-den-hoa.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hung-yen/den-da-trach-den-hoa | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hung-yen/den-da-trach-den-hoa | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hung-yen/den-da-trach-den-hoa | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hung-yen/den-da-trach-den-hoa | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hung-yen/den-da-trach-den-hoa | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hung-yen/den-da-trach-den-hoa | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hung-yen/den-da-trach-den-hoa | 🟡 MEDIUM | 2 | 0 | 2 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[6]` | Thủ tướng Chính phủ ban hành Quyết định số 1473/QĐ-TTg | 총리는 결정 제1473/QĐ-TTg호를颁布하여 | `mixed_script` | Simplified Chinese characters '颁布' are mixed into the Korean sentence instead of Korean. | 총리는 결정 제1473/QĐ-TTg호를 반포하여 (or 발표하여) |
| `es` | 🟡 MEDIUM | `blocks[4]` | tín ngưỡng thờ Tứ bất tử | de la creencia en el culto a los Tu Bat Tu | `untranslated_text` | Cultural term 'Tứ bất tử' (Four Immortals) is left untranslated in Spanish without explanation. | culto a los Cuatro Inmortales (Tứ Bất Tử) |
| `es` | 🟡 MEDIUM | `blocks[5]` | tượng thờ, sắc phong và đồ thờ tự | estatuas de culto, sac phong y utensilios rituales | `untranslated_text` | Vietnamese term 'sắc phong' (royal decrees/edicts) is left untranslated in Spanish without explanation. | decretos reales (sắc phong) |
