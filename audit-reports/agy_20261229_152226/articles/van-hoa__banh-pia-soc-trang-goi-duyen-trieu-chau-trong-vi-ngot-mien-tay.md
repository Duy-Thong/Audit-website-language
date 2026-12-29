# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/banh-pia-soc-trang-goi-duyen-trieu-chau-trong-vi-ngot-mien-tay`

- **Route:** `/van-hoa/banh-pia-soc-trang-goi-duyen-trieu-chau-trong-vi-ngot-mien-tay`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/banh-pia-soc-trang-goi-duyen-trieu-chau-trong-vi-ngot-mien-tay
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__banh-pia-soc-trang-goi-duyen-trieu-chau-trong-vi-ngot-mien-tay.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/banh-pia-soc-trang-goi-duyen-trieu-chau-trong-vi-ngot-mien-tay | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/banh-pia-soc-trang-goi-duyen-trieu-chau-trong-vi-ngot-mien-tay | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/banh-pia-soc-trang-goi-duyen-trieu-chau-trong-vi-ngot-mien-tay | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/banh-pia-soc-trang-goi-duyen-trieu-chau-trong-vi-ngot-mien-tay | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/banh-pia-soc-trang-goi-duyen-trieu-chau-trong-vi-ngot-mien-tay | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/banh-pia-soc-trang-goi-duyen-trieu-chau-trong-vi-ngot-mien-tay | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/banh-pia-soc-trang-goi-duyen-trieu-chau-trong-vi-ngot-mien-tay | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[9]` | bánh được mang ra bán ở tiệm tạp hóa, quán nước, chợ quê | 이후 과자는 잡화점, 물집, 시골 시장에서 팔리게 되었다 | `mistranslated` | Dịch máy 'quán nước' thành '물집' (mụn nước). **→ Gợi ý:** 이후 과자는 잡화점, 찻집, 시골 시장에서 팔리게 되었다 |
| `zh` | 🟠 HIGH | `description` | Bánh pía Sóc Trăng: Gói duyên Triều Châu trong vị ngọt miền Tây | Sóc Trăng 潮州月饼：湄公河三角洲的甜蜜情缘 | `cultural_term_error` | Nhầm bánh pía thành '潮州月饼' (bánh trung thu Triều Châu). **→ Gợi ý:** 朔庄皮亚饼：湄公河三角洲的潮州甜蜜情缘 |
| `de` | 🟡 MEDIUM | `headings[1]` | Bánh pía Sóc Trăng: Gói duyên Triều Châu trong vị ngọt miền Tây | Bánh pía Sóc Trăng: Das Bündnis von Triều Châu in der Süße des Mekong-Deltas | `mistranslated` | Dịch nhầm 'gói duyên' thành 'Bündnis' (liên minh). **→ Gợi ý:** Bánh pía Sóc Trăng: Der Charme von Triều Châu in der Süße des Mekong-Deltas |
| `fr` | 🟡 MEDIUM | `headings[1]` | Bánh pía Sóc Trăng: Gói duyên Triều Châu trong vị ngọt miền Tây | Bánh pía Sóc Trăng : Un gage d'amour Triều Châu dans la douceur de l'Ouest | `mistranslated` | Dịch nhầm 'gói duyên' thành 'gage d'amour' (tín vật tình yêu). **→ Gợi ý:** Bánh pía Sóc Trăng : Le charme Triều Châu dans la douceur du Delta |
