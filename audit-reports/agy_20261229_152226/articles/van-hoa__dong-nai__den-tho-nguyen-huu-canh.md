# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-nai/den-tho-nguyen-huu-canh`

- **Route:** `/van-hoa/dong-nai/den-tho-nguyen-huu-canh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-nai/den-tho-nguyen-huu-canh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-nai__den-tho-nguyen-huu-canh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/den-tho-nguyen-huu-canh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-nai/den-tho-nguyen-huu-canh | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-nai/den-tho-nguyen-huu-canh | 🔵 LOW | 1 | 0 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-nai/den-tho-nguyen-huu-canh | 🟠 HIGH | 2 | 1 | 0 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/den-tho-nguyen-huu-canh | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-nai/den-tho-nguyen-huu-canh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-nai/den-tho-nguyen-huu-canh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `blocks[5]` | danh tướng thời chúa Nguyễn | 他是阮主时期的名称 | `mistranslation` | Dịch sai nghĩa/nhầm chữ Hán: "danh tướng" (名将) bị viết nhầm thành "名称" (tên gọi). **→ Gợi ý:** 他是阮主时期的名将 |
| `ja` | 🟡 MEDIUM | `blocks[8]` | nền lát gạch tàu | 床はタウ砖が敷かれ | `mixed_script` | Dùng chữ Hán giản thể tiếng Trung "砖" lẫn trong câu tiếng Nhật. **→ Gợi ý:** 床はタウ煉瓦が敷かれ |
| `ja` | 🟡 MEDIUM | `blocks[8]` | hoành phi, liễn đối, bao lam và hương án | 横額、対聯、 bao lam、香案があります | `untranslated_word` | Sót cụm từ tiếng Việt "bao lam" giữa câu tiếng Nhật. **→ Gợi ý:** 横額、対聯、透かし彫りの欄間（バオラム）、香案があります |
| `fr` | 🔵 LOW | `blocks[13]` | học sinh, sinh viên và người dân | d'élèves, d'étudiants et de habitants | `grammar_error` | Lỗi ngữ pháp tiếng Pháp: "de habitants" phải viết lược âm thành "d'habitants". **→ Gợi ý:** d'élèves, d'étudiants et d'habitants |
| `ja` | 🔵 LOW | `headings[7..9]` | Chùa Ông... / Chùa Đại Giác / Chùa Thanh Lương | Ông - Thất Phủ Cổ Miếu寺 / Đại Giác寺 / Thanh Lương寺 | `mixed_script` | Trộn ký tự Latin có dấu tiếng Việt với chữ Hán (寺) trong mục địa điểm gần đây. **→ Gợi ý:** オング寺 - 七府古廟 / ダイギアック寺 / タインレオン寺 |
| `ko` | 🔵 LOW | `headings[7..9]` | Chùa Ông... / Chùa Đại Giác / Chùa Thanh Lương | Ông - Thất Phủ Cổ Miếu 사찰 / Đại Giác 사찰 / Thanh Lương 사찰 | `mixed_script` | Trộn ký tự Latin có dấu tiếng Việt với chữ Hangul (사찰) trong mục địa điểm gần đây. **→ Gợi ý:** 오공사 - 칠부고묘 / 다이각 사원 / 타인르엉 사원 |
| `zh` | 🔵 LOW | `headings[7..9]` | Chùa Ông... / Chùa Đại Giác / Chùa Thanh Lương | Ông - Thất Phủ Cổ Miếu寺 / Đại Giác寺 / Thanh Lương寺 | `mixed_script` | Trộn ký tự Latin có dấu tiếng Việt với chữ Hán (寺) trong mục địa điểm gần đây. **→ Gợi ý:** 翁寺 - 七府古庙 / 大觉寺 / 清凉寺 |
