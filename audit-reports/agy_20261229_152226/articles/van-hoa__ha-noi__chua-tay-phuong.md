# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/chua-tay-phuong`

- **Route:** `/van-hoa/ha-noi/chua-tay-phuong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/chua-tay-phuong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__chua-tay-phuong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/chua-tay-phuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/chua-tay-phuong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/chua-tay-phuong | 🟠 HIGH | 3 | 2 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/chua-tay-phuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/chua-tay-phuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-noi/chua-tay-phuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-noi/chua-tay-phuong | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[5]` | với kết cấu khung gỗ lim, mái ngói mũi hài nhiều tầng cong vút | 자단나무 골조 구조, 여러 층으로 굽이치는 처마의 응와 지붕 | `mistranslation` | Dịch sai "gỗ lim" thành "자단나무" (gỗ trắc/đàn hương) và phiên âm bừa "ngói" thành "응와". **→ Gợi ý:** 철목(림 나무) 골조 구조, 여러 층으로 굽이치는 기와 지붕 |
| `ko` | 🟠 HIGH | `blocks[6]` | Ngoài ra, chùa còn lưu giữ nhiều tượng Phật | 此外, 사원에는 여러 시대에 걸친 베트남 불교 예술의 발전을 반영하는 | `mixed_script` | Trộn chữ Hán "此外" (Ngoài ra) vào giữa văn bản tiếng Hàn. **→ Gợi ý:** 이 외에도 사원에는 |
| `ja` | 🟡 MEDIUM | `blocks[4]` | thuộc xã Thạch Xá, thành phố Hà Nội. | ハノイ市タイクサ社のカウラウ山の頂に位置しています。 | `mistranslated_proper_noun` | Phiên âm sai tên xã "Thạch Xá" thành "タイクサ" (giống Tây Xá). **→ Gợi ý:** ハノイ市タックサ社のカウラウ山の頂に位置しています。 |
| `ko` | 🟡 MEDIUM | `headings[7], blocks[16]` | Làng cổ Đường Lâm | 동라암 고대 마을 | `mistranslated_proper_noun` | Phiên âm sai tên địa danh "Đường Lâm" thành "동라암" (Đông La Am). **→ Gợi ý:** 드엉럼 고대 마을 |
