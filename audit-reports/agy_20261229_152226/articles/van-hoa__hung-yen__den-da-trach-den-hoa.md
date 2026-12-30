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
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hung-yen/den-da-trach-den-hoa | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hung-yen/den-da-trach-den-hoa | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hung-yen/den-da-trach-den-hoa | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hung-yen/den-da-trach-den-hoa | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hung-yen/den-da-trach-den-hoa | 🟡 MEDIUM | 2 | 0 | 2 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[6]` | Thủ tướng Chính phủ ban hành Quyết định số 1473/QĐ-TTg | 총리는 결정 제1473/QĐ-TTg호를颁布하여 | `mixed_script` | Simplified Chinese characters '颁布' are mixed into the Korean sentence instead of Korean. | 총리는 결정 제1473/QĐ-TTg호를 반포하여 (or 발표하여) |
| `ko` | 🟠 HIGH | `blocks[6]` | Cùng với Đền Đa Hòa, Đền Dạ Trạch tạo thành quần thể di tích có ý nghĩa đặc biệt trong việc bảo tồn và tôn vinh truyền t | 다호아 사당과 함께 다착 사당은 쯔동뜨–띠엔중 전설을 보존하고 기리는 데 특별한 의미를 지닌 유적군을 형성합니다. 역사적, 건축적, 예술적 가치뿐만 아니라, 이 유적은 지역 공동체의 신앙 생활과 전통 축제의 중심지이 | `hanzi_in_ko` | Sót chữ Hán ngoài ngoặc (布颁) trong thân bài tiếng Hàn | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `es` | 🟡 MEDIUM | `blocks[4]` | tín ngưỡng thờ Tứ bất tử | de la creencia en el culto a los Tu Bat Tu | `untranslated_text` | Cultural term 'Tứ bất tử' (Four Immortals) is left untranslated in Spanish without explanation. | culto a los Cuatro Inmortales (Tứ Bất Tử) |
| `es` | 🟡 MEDIUM | `blocks[5]` | tượng thờ, sắc phong và đồ thờ tự | estatuas de culto, sac phong y utensilios rituales | `untranslated_text` | Vietnamese term 'sắc phong' (royal decrees/edicts) is left untranslated in Spanish without explanation. | decretos reales (sắc phong) |
