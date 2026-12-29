# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-thap/chua-thanh-luong`

- **Route:** `/van-hoa/dong-thap/chua-thanh-luong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-thap/chua-thanh-luong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-thap__chua-thanh-luong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/chua-thanh-luong | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-thap/chua-thanh-luong | 🟡 MEDIUM | 5 | 0 | 4 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-thap/chua-thanh-luong | 🟡 MEDIUM | 6 | 0 | 5 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-thap/chua-thanh-luong | 🟡 MEDIUM | 5 | 0 | 4 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/chua-thanh-luong | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-thap/chua-thanh-luong | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-thap/chua-thanh-luong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `blocks[14]` | Chùa Hưng Thiền | Hưng Thiền Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hưng Thiền' \| Thực tế='Hưng Thiền Pagoda' \| Chuẩn H1='Hung Thien Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `en` | 🟡 MEDIUM | `blocks[16]` | Chùa Liên Hoa | Liên Hoa Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Liên Hoa' \| Thực tế='Liên Hoa Pagoda' \| Chuẩn H1='Lien Hoa Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `es` | 🟡 MEDIUM | `blocks[2]` | Chùa Thanh Lương | Pagoda Thanh Lương | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Lương' \| Thực tế='Pagoda Thanh Lương' \| Chuẩn H1='Pagoda Thanh Luong' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Chùa Hưng Thiền | Hưng Thiền寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hưng, Thiền寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Chùa Hưng Thiền | Hưng Thiền寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hưng Thiền' \| Thực tế='Hưng Thiền寺' \| Chuẩn H1='フン・ティエン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Khu tưởng niệm Nguyễn Sinh Sắc | Khu tưởng niệm Nguyễn Sinh Sắc | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (tưởng, niệm, Nguyễn, Sắc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Chùa Liên Hoa | Liên Hoa寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Liên Hoa' \| Thực tế='Liên Hoa寺' \| Chuẩn H1='蓮華寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Chùa Hưng Thiền | Hưng Thiền 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hưng, Thiền) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Chùa Hưng Thiền | Hưng Thiền 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hưng Thiền' \| Thực tế='Hưng Thiền 사찰' \| Chuẩn H1='흥티엔 사찰' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Khu tưởng niệm Nguyễn Sinh Sắc | Khu tưởng niệm Nguyễn Sinh Sắc | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (tưởng, niệm, Nguyễn, Sắc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Liên Hoa | Liên Hoa 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Liên Hoa' \| Thực tế='Liên Hoa 사찰' \| Chuẩn H1='리엔호아 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[2]` | Chùa Thanh Lương | 타인르엉 사 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Lương' \| Thực tế='타인르엉 사' \| Chuẩn H1='타인르엉 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Chùa Hưng Thiền | Hưng Thiền寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hưng, Thiền寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Chùa Hưng Thiền | Hưng Thiền寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hưng Thiền' \| Thực tế='Hưng Thiền寺' \| Chuẩn H1='兴禅寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Khu tưởng niệm Nguyễn Sinh Sắc | Khu tưởng niệm Nguyễn Sinh Sắc | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (tưởng, niệm, Nguyễn, Sắc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Chùa Liên Hoa | Liên Hoa寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Liên Hoa' \| Thực tế='Liên Hoa寺' \| Chuẩn H1='莲华寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🔵 LOW | `title` | Chùa Thanh Lương - Đồng Tháp \| Deep Culture | タインレオン寺 - ドンタップ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Thanh Lương - Đồng Tháp \| Deep Culture | 타인르엉 사 - 동탑 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `zh` | 🔵 LOW | `title, h1, headings, blocks` | Chùa Thanh Lương - Đồng Tháp | 清涼寺 / 十八世紀末 ... 详细介绍 / 附近地点 | `mixed_script` | Trộn lẫn chữ Hán Phồn thể ở phần nội dung bài với chữ Giản thể ở các nhãn giao diện. | Thống nhất dùng một hệ chữ Hán (Giản thể hoặc Phồn thể) xuyên suốt trang. |
