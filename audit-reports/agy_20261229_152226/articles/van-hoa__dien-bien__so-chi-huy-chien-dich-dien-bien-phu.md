# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dien-bien/so-chi-huy-chien-dich-dien-bien-phu`

- **Route:** `/van-hoa/dien-bien/so-chi-huy-chien-dich-dien-bien-phu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dien-bien/so-chi-huy-chien-dich-dien-bien-phu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dien-bien__so-chi-huy-chien-dich-dien-bien-phu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/so-chi-huy-chien-dich-dien-bien-phu | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dien-bien/so-chi-huy-chien-dich-dien-bien-phu | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dien-bien/so-chi-huy-chien-dich-dien-bien-phu | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dien-bien/so-chi-huy-chien-dich-dien-bien-phu | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/so-chi-huy-chien-dich-dien-bien-phu | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dien-bien/so-chi-huy-chien-dich-dien-bien-phu | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dien-bien/so-chi-huy-chien-dich-dien-bien-phu | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `zh` | 🟡 MEDIUM | `blocks[10]` | hồ Pá Khoang và bản Che Căn | Pá Khoang湖和Che Căn村 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt 'Pá Khoang' và 'Che Căn' trong câu tiếng Trung (trong khi headings[7] đã dịch là '车根村'). **→ Gợi ý:** 巴空湖和车根村 |
| `zh` | 🟡 MEDIUM | `blocks[5], blocks[7]` | rừng Pú Đồn / núi Pú Đồn | Pú Đồn森林 / Pú Đồn山脚下 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt 'Pú Đồn' trực tiếp trong câu tiếng Trung. **→ Gợi ý:** 布敦森林 / 布敦山脚下 |
| `zh` | 🟡 MEDIUM | `blocks[9]` | tại Hang Huổi He | 在Huổi He洞 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt 'Huổi He' trực tiếp trong câu tiếng Trung. **→ Gợi ý:** 在会赫洞（Huổi He） |
| `es` | 🔵 LOW | `blocks[9]` | Đến 15 giờ ngày 7/5/1954 | Hasta las 15:00 del 7/5/1954 | `mistranslation` | 'Hasta las 15:00' mang nghĩa 'cho đến 15:00', khác với thời điểm ra lệnh tổng công kích 'vào lúc 15:00'. **→ Gợi ý:** A las 15:00 del 7/5/1954 |
