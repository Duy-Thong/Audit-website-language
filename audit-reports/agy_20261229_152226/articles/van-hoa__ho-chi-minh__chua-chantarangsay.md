# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ho-chi-minh/chua-chantarangsay`

- **Route:** `/van-hoa/ho-chi-minh/chua-chantarangsay`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ho-chi-minh/chua-chantarangsay
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ho-chi-minh__chua-chantarangsay.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/chua-chantarangsay | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ho-chi-minh/chua-chantarangsay | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ho-chi-minh/chua-chantarangsay | 🔵 LOW | 1 | 0 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ho-chi-minh/chua-chantarangsay | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/chua-chantarangsay | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ho-chi-minh/chua-chantarangsay | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ho-chi-minh/chua-chantarangsay | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `description` | mang đậm kiến trúc Phật giáo Nam tông Khmer. | 具有浓厚的 Khmer 南传佛教建筑风格。 | `untranslated_term` | The ethnic/cultural term 'Khmer' is left untranslated in English across description, headings[2]-[4], and blocks[4]-[11]. | 具有浓厚的高棉南传佛教建筑风格。 |
| `zh` | 🟡 MEDIUM | `blocks[11]` | nhiều lễ hội truyền thống như Chôl Chnăm Thmây, Sene Đônta, Ok Om Bok và lễ Kathina. | 如 Chôl Chnăm Thmây、Sene Đônta、Ok Om Bok 和 Kathina 节。 | `untranslated_term` | Festival names are left in Vietnamese/Latin script with Vietnamese diacritics inside Chinese text. | 如新年节（Chôl Chnăm Thmây）、报恩节（Sene Đônta）、拜月节（Ok Om Bok）和迦絺那衣节。 |
| `zh` | 🟡 MEDIUM | `blocks[7]` | gồm chánh điện, sala, Tăng xá, tháp cốt | 包括正殿、sala、僧舍、骨塔 | `untranslated_term` | 'sala' (ceremonial/meeting hall) is left untranslated in Latin script inside a Chinese sentence. | 包括正殿、讲堂（萨拉厅）、僧舍、骨塔 |
| `ko` | 🔵 LOW | `title` | Chùa Chantarangsay - Hồ Chí Minh \| Deep Culture | 쩐따랑사이 사원 - 호치민시 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
