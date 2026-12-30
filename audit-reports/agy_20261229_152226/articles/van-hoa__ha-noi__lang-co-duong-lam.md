# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/lang-co-duong-lam`

- **Route:** `/van-hoa/ha-noi/lang-co-duong-lam`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/lang-co-duong-lam
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__lang-co-duong-lam.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/lang-co-duong-lam | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/lang-co-duong-lam | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/lang-co-duong-lam | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/lang-co-duong-lam | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/lang-co-duong-lam | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-noi/lang-co-duong-lam | 🟠 HIGH | 2 | 1 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-noi/lang-co-duong-lam | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `description, blocks[5]` | vùng xứ Đoài | der Region Xoai | `wrong_name` | Sai tên địa danh: 'Đoài' bị viết nhầm thành 'Xoai'. | der Region Đoài |
| `fr` | 🟠 HIGH | `description, blocks[5]` | vùng xứ Đoài | la région de Xoai | `wrong_name` | Sai tên địa danh: 'Đoài' bị viết nhầm thành 'Xoai'. | la région de Đoài |
| `zh` | 🟠 HIGH | `description, blocks[5]` | xứ Đoài | 沱派地区 | `wrong_name` | Dịch sai địa danh 'xứ Đoài' thành '沱派地区' (không tồn tại). | 兑地（Xứ Đoài） |
| `ko` | 🟡 MEDIUM | `title, h1, blocks[4]` | Làng cổ Đường Lâm | 동라암 고대 마을 | `wrong_name` | Phiên âm sai địa danh 'Đường Lâm' thành '동라암' (giống Đông La Am). | 드엉람 고대 마을 |
| `de` | 🔵 LOW | `blocks[4]` | hệ thống di sản vật thể và phi vật thể | System materieller und immaterieller Erbes | `grammar` | Sai biến cách tính từ tiếng Đức: danh từ giống trung số ít 'Erbes' phải đi với 'materiellen und immateriellen'. | System materiellen und immateriellen Erbes |
| `es` | 🔵 LOW | `blocks[5]` | cây đa | árboles de higuera | `mistranslation` | 'Cây đa' là cây đa (baniano), dịch thành 'higuera' (cây sung/cây vả) chưa chính xác về mặt văn hóa. | árboles banianos |
| `ko` | 🔵 LOW | `title` | Làng cổ Đường Lâm - Hà Nội \| Deep Culture | 동라암 고대 마을 - 하노이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
