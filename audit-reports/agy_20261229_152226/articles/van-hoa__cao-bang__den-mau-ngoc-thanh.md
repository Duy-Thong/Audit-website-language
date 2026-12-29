# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/cao-bang/den-mau-ngoc-thanh`

- **Route:** `/van-hoa/cao-bang/den-mau-ngoc-thanh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/cao-bang/den-mau-ngoc-thanh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__cao-bang__den-mau-ngoc-thanh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/cao-bang/den-mau-ngoc-thanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/cao-bang/den-mau-ngoc-thanh | 🟡 MEDIUM | 5 | 0 | 4 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/cao-bang/den-mau-ngoc-thanh | 🟠 HIGH | 6 | 1 | 4 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/cao-bang/den-mau-ngoc-thanh | 🟡 MEDIUM | 4 | 0 | 4 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/cao-bang/den-mau-ngoc-thanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/cao-bang/den-mau-ngoc-thanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/cao-bang/den-mau-ngoc-thanh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `title` | Đền Mẫu Ngọc Thanh - Cao Bằng \| Deep Culture | 응우옌 타인 모 사원 - 까오방 \| Deep Culture | `wrong_name` | Dịch sai tên riêng 'Ngọc Thanh' thành '응우옌 타인' (Nguyễn Thanh). | 응옥 타인 성모 사원 - 까오방 \| Deep Culture |
| `ja` | 🟡 MEDIUM | `blocks[11]` | Chùa Phố Cũ | Phố Cũ寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phố, Cũ寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[11]` | Chùa Phố Cũ | Phố Cũ寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Phố Cũ' \| Thực tế='Phố Cũ寺' \| Chuẩn H1='チュア・フォー・クー' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[12]` | Địa điểm lưu niệm đồng chí Hoàng Đình Giong | Địa điểm lưu niệm đồng chí Hoàng Đình Giong | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Địa, điểm, lưu, niệm, đồng, Đình) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[13]` | Di tích thảm sát Tổng Chúp | Di tích thảm sát Tổng Chúp | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (thảm, Tổng) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[11]` | Chùa Phố Cũ | Phố Cũ 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phố, Cũ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[11]` | Chùa Phố Cũ | Phố Cũ 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Phố Cũ' \| Thực tế='Phố Cũ 사찰' \| Chuẩn H1='쭈아 포 꾸' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[12]` | Địa điểm lưu niệm đồng chí Hoàng Đình Giong | Địa điểm lưu niệm đồng chí Hoàng Đình Giong | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Địa, điểm, lưu, niệm, đồng, Đình) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[13]` | Di tích thảm sát Tổng Chúp | Di tích thảm sát Tổng Chúp | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (thảm, Tổng) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[11]` | Chùa Phố Cũ | Phố Cũ寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phố, Cũ寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[11]` | Chùa Phố Cũ | Phố Cũ寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Phố Cũ' \| Thực tế='Phố Cũ寺' \| Chuẩn H1='旧街寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[12]` | Địa điểm lưu niệm đồng chí Hoàng Đình Giong | Địa điểm lưu niệm đồng chí Hoàng Đình Giong | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Địa, điểm, lưu, niệm, đồng, Đình) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[13]` | Di tích thảm sát Tổng Chúp | Di tích thảm sát Tổng Chúp | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (thảm, Tổng) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `ja` | 🔵 LOW | `title` | Đền Mẫu Ngọc Thanh - Cao Bằng \| Deep Culture | 玉清聖母祠 - カオバン省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Đền Mẫu Ngọc Thanh - Cao Bằng \| Deep Culture | 응우옌 타인 모 사원 - 까오방 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
