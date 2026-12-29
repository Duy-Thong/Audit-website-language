# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hue/lang-tu-duc`

- **Route:** `/van-hoa/hue/lang-tu-duc`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hue/lang-tu-duc
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hue__lang-tu-duc.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hue/lang-tu-duc | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hue/lang-tu-duc | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hue/lang-tu-duc | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hue/lang-tu-duc | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hue/lang-tu-duc | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hue/lang-tu-duc | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hue/lang-tu-duc | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `headings[4]` | Làng hương Thủy Xuân | hương Thủy Xuân Village | `untranslated_fragment` | Từ tiếng Việt "hương" bị sót chưa dịch sang tiếng Anh (tương tự ở blocks[18]). | Thủy Xuân Incense Village |
| `ja` | 🟡 MEDIUM | `blocks[11]` | Núi Giáng Khiêm giữ vai trò tiền án | 嘉謙山が前案 | `wrong_name` | Dịch sai Hán tự tên núi "Giáng Khiêm" thành "嘉謙" (Gia Khiêm) thay vì "降謙". | 降謙山が前案 |
| `ja` | 🟡 MEDIUM | `headings[4]` | Làng hương Thủy Xuân | hương Thủy Xuân村 | `untranslated_fragment` | Từ tiếng Việt "hương" bị sót chưa dịch sang tiếng Nhật và ghép với "村" (tương tự ở blocks[18]). | トゥイスアン線香村 |
| `ko` | 🟡 MEDIUM | `headings[4]` | Làng hương Thủy Xuân | hương Thủy Xuân 마을 | `untranslated_fragment` | Từ tiếng Việt "hương" bị sót chưa dịch sang tiếng Hàn (tương tự ở blocks[18]). | 투이쑤언 향촌 |
| `zh` | 🟡 MEDIUM | `headings[4]` | Làng hương Thủy Xuân | hương Thủy Xuân村 | `untranslated_fragment` | Từ tiếng Việt "hương" bị sót chưa dịch sang tiếng Trung và ghép với "村" (tương tự ở blocks[18]). | 水春香村 |
| `es` | 🔵 LOW | `blocks[7]` | Toàn bộ khu lăng rộng khoảng 13 ha | Todo el recinto del mausoleo abarca unos 13 hectáreas | `grammar` | Sai giống từ chỉ số lượng: "hectáreas" là danh từ giống cái, phải dùng "unas" thay vì "unos". | Todo el recinto del mausoleo abarca unas 13 hectáreas |
| `fr` | 🔵 LOW | `blocks[6]` | Nhà vua thường đến đây nghỉ ngơi, đọc sách | Le roi venait souvent y se reposer, lire | `grammar` | Sai trật tự đại từ phản thân và trạng từ trong tiếng Pháp ("y se reposer" thay vì "s'y reposer"). | Le roi venait souvent s'y reposer, lire |
