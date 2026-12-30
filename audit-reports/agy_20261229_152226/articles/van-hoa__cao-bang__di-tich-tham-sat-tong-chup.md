# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/cao-bang/di-tich-tham-sat-tong-chup`

- **Route:** `/van-hoa/cao-bang/di-tich-tham-sat-tong-chup`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/cao-bang/di-tich-tham-sat-tong-chup
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__cao-bang__di-tich-tham-sat-tong-chup.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/cao-bang/di-tich-tham-sat-tong-chup | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/cao-bang/di-tich-tham-sat-tong-chup | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/cao-bang/di-tich-tham-sat-tong-chup | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/cao-bang/di-tich-tham-sat-tong-chup | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/cao-bang/di-tich-tham-sat-tong-chup | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/cao-bang/di-tich-tham-sat-tong-chup | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/cao-bang/di-tich-tham-sat-tong-chup | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟡 MEDIUM | `blocks[4]` | Địa điểm tưởng niệm Tổng Chúp nằm ở khu vực Đống Chúp, phường Thục Phán, tỉnh Cao Bằng (trước đây thuộc xã Hưng Đạo) | 똥쭙 추모 공간은 까오방성 투억판坊 동쭙 지역에 위치하며, 과거에는 까오방시 흥다오社에 속했습니다. | `mixed_script` | Trộn chữ Hán '坊' và '社' vào văn bản tiếng Hàn. | Thay '투억판坊' thành '투억판동', '흥다오社' thành '흥다오사'. |
| `ja` | 🔵 LOW | `title` | Di tích thảm sát Tổng Chúp - Cao Bằng \| Deep Culture | トンチュップ虐殺遺跡 - カオバン省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Di tích thảm sát Tổng Chúp - Cao Bằng \| Deep Culture | 똥쭙 학살 유적지 - 까오방 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
