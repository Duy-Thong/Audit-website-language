# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/phu-tho/den-di-nau`

- **Route:** `/van-hoa/phu-tho/den-di-nau`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/phu-tho/den-di-nau
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__phu-tho__den-di-nau.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/den-di-nau | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/phu-tho/den-di-nau | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/phu-tho/den-di-nau | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/phu-tho/den-di-nau | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/den-di-nau | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/phu-tho/den-di-nau | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/phu-tho/den-di-nau | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks[5]` | vật liệu truyền thống như đá ong, gỗ lim, gạch và ngói | Materialien wie Laterit, Limettenholz, Ziegel und Dachziegel | `mistranslation` | 'gỗ lim' (ironwood/Eisenholz) bị dịch sai hoàn toàn thành 'Limettenholz' (gỗ chanh/gỗ đoạn). | Eisenholz (Lim-Holz) |
| `ko` | 🟠 HIGH | `blocks[6]` | ngai thờ, án gian, kiệu bát cống và kinh sách | 신좌, 안장, 팔각 가마, 경전 | `mistranslation` | 'án gian' (bàn thờ) bị dịch nhầm thành '안장' (yên ngựa); 'kiệu bát cống' (8 người khiêng) dịch nhầm thành '팔각 가마' (kiệu bát giác). | 신좌, 제단(안잔), 팔인교(바트꽁 가마), 경전 |
| `de` | 🟡 MEDIUM | `blocks[6]` | kiệu bát cống | achteckige Sänften | `mistranslation` | 'kiệu bát cống' (kiệu 8 người khiêng) bị dịch nhầm thành 'achteckige Sänften' (kiệu hình bát giác). | achtträgrige Sänften (Bát-cống-Sänften) |
| `zh` | 🟡 MEDIUM | `description, blocks[4]` | di tích lịch sử – văn hóa | 历文化遗迹 | `typo` | Lỗi chính tả tiếng Trung thiếu chữ '史' trong cụm '历史文化遗迹'. | 历史文化遗迹 |
| `fr` | 🔵 LOW | `blocks[7]` | cấy lúa | la repiquage du riz | `grammar` | Sai giống danh từ tiếng Pháp: 'repiquage' là giống đực (le repiquage), không phải 'la'. | le repiquage du riz |
