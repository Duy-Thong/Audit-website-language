# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-nai/chua-quoc-an-khai-tuong`

- **Route:** `/van-hoa/dong-nai/chua-quoc-an-khai-tuong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-nai/chua-quoc-an-khai-tuong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-nai__chua-quoc-an-khai-tuong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/chua-quoc-an-khai-tuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-nai/chua-quoc-an-khai-tuong | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-nai/chua-quoc-an-khai-tuong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-nai/chua-quoc-an-khai-tuong | 🟡 MEDIUM | 4 | 0 | 3 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/chua-quoc-an-khai-tuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-nai/chua-quoc-an-khai-tuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-nai/chua-quoc-an-khai-tuong | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `ja` | 🟡 MEDIUM | `headings[7]` | Thiền viện Trúc Lâm Trí Đức | Trúc Lâm Trí Đức禅寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán '禅寺' (cũng lặp lại ở blocks[17]). **→ Gợi ý:** Sửa thành '竹林智徳禅院' hoặc 'チュックラム・チードゥック禅院'. |
| `ja` | 🟡 MEDIUM | `headings[8]` | Chùa Cồ Đàm | Cồ Đàm寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán '寺' (cũng lặp lại ở blocks[18]). **→ Gợi ý:** Sửa thành 'コーダム寺' hoặc '瞿曇寺'. |
| `ja` | 🟡 MEDIUM | `headings[9]` | Chùa Pháp Hoa Long Thành | Pháp Hoa Long Thành寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán '寺' (cũng lặp lại ở blocks[19]). **→ Gợi ý:** Sửa thành 'ロンタイン・ファップホア寺'. |
| `ko` | 🟡 MEDIUM | `headings[14]` | Chùa Tịnh Nghiêm | 뚜이응이엠 사찰 | `mistranslation` | Phiên âm sai 'Tịnh' thành '뚜이' (Tuy) (cũng lặp lại ở blocks[24]). **→ Gợi ý:** Sửa thành '띤응이엠 사찰' hoặc '정엄사'. |
| `zh` | 🟡 MEDIUM | `headings[7]` | Thiền viện Trúc Lâm Trí Đức | Trúc Lâm Trí Đức禅院 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán '禅院' (cũng lặp lại ở blocks[17]). **→ Gợi ý:** Dịch sang Hán tự '竹林智德禅院'. |
| `zh` | 🟡 MEDIUM | `headings[8]` | Chùa Cồ Đàm | Cồ Đàm寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán '寺' (cũng lặp lại ở blocks[18]). **→ Gợi ý:** Dịch sang Hán tự '瞿昙寺'. |
| `zh` | 🟡 MEDIUM | `headings[9]` | Chùa Pháp Hoa Long Thành | Pháp Hoa Long Thành寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán '寺' (cũng lặp lại ở blocks[19]). **→ Gợi ý:** Dịch sang Hán tự '法华龙城寺'. |
| `zh` | 🔵 LOW | `blocks[5]` | Chùa Quốc Ân Khải Tường nằm tại khu vực ấp Đất Mới, xã Long Phước, tỉnh Đồng Nai . | 国恩启祥寺位于 同奈省隆福乡 新土村区域。 | `mistranslation` | Dịch nghĩa đen địa danh riêng 'ấp Đất Mới' thành '新土村' thay vì phiên âm, và thừa khoảng trắng. **→ Gợi ý:** Sửa thành '位于同奈省隆福乡达梅邑（Đất Mới）区域'. |
