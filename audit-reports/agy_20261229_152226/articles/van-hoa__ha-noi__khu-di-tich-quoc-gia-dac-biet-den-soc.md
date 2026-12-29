# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/khu-di-tich-quoc-gia-dac-biet-den-soc`

- **Route:** `/van-hoa/ha-noi/khu-di-tich-quoc-gia-dac-biet-den-soc`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/khu-di-tich-quoc-gia-dac-biet-den-soc
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__khu-di-tich-quoc-gia-dac-biet-den-soc.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/khu-di-tich-quoc-gia-dac-biet-den-soc | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/khu-di-tich-quoc-gia-dac-biet-den-soc | 🟡 MEDIUM | 5 | 0 | 5 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/khu-di-tich-quoc-gia-dac-biet-den-soc | 🟡 MEDIUM | 6 | 0 | 5 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/khu-di-tich-quoc-gia-dac-biet-den-soc | 🟠 HIGH | 5 | 1 | 4 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/khu-di-tich-quoc-gia-dac-biet-den-soc | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-noi/khu-di-tich-quoc-gia-dac-biet-den-soc | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-noi/khu-di-tich-quoc-gia-dac-biet-den-soc | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `blocks[5]` | chủ yếu dưới các triều Lê và Nguyễn | 主要在李朝和阮朝时期 | `historical_error` | Sai triều đại lịch sử: dịch nhầm 'triều Lê' (黎朝) thành '李朝' (triều Lý). | 主要在黎朝和阮朝时期 |
| `en` | 🟡 MEDIUM | `blocks[14]` | Làng Đông Ngạc | Đông Ngạc Village | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Làng Đông Ngạc' \| Thực tế='Đông Ngạc Village' \| Chuẩn H1='Dong Ngac Village' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `en` | 🟡 MEDIUM | `headings[4], blocks[11]` | Làng rối nước Đào Thục | rối nước Đào Thục Village | `leftover_vietnamese` | Sót cụm từ tiếng Việt 'rối nước' chưa dịch sang tiếng Anh. | Dao Thuc Water Puppet Village |
| `ja` | 🟡 MEDIUM | `blocks[13]` | Di tích Thành Cổ Loa | Di tích Thành Cổ Loa | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cổ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Làng Đông Ngạc | Đông Ngạc村 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đông, Ngạc村) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Làng Đông Ngạc | Đông Ngạc村 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Làng Đông Ngạc' \| Thực tế='Đông Ngạc村' \| Chuẩn H1='ドンナック村' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[5]` | Đền Trình (Đền Hạ) | ディン寺（下寺） | `wrong_name` | Sai tên di tích: 'Đền Trình' bị phiên âm nhầm thành 'ディン' (Đình). | チン祠（下祠） |
| `ja` | 🟡 MEDIUM | `headings[4], blocks[11]` | Làng rối nước Đào Thục | rối nước Đào Thục村 | `leftover_vietnamese` | Sót cụm từ tiếng Việt 'rối nước' chưa dịch sang tiếng Nhật. | ダオトゥック水上人形村 |
| `ko` | 🟡 MEDIUM | `blocks[13]` | Di tích Thành Cổ Loa | Di tích Thành Cổ Loa | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cổ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Làng Đông Ngạc | Đông Ngạc 마을 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đông, Ngạc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Làng Đông Ngạc | Đông Ngạc 마을 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Làng Đông Ngạc' \| Thực tế='Đông Ngạc 마을' \| Chuẩn H1='동낙 마을' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `description, blocks[4]` | Thánh Gióng | 탄조인 성자 지옹 | `wrong_name` | Phiên âm sai và lặp tên 'Thánh Gióng' thành '탄조인' ngay trước '성자 지옹'. | 성자 지옹(Thánh Gióng) |
| `ko` | 🟡 MEDIUM | `headings[4], blocks[11]` | Làng rối nước Đào Thục | rối nước Đào Thục 마을 | `leftover_vietnamese` | Sót cụm từ tiếng Việt 'rối nước' chưa dịch sang tiếng Hàn. | 다오툭 수상인형극 마을 |
| `zh` | 🟡 MEDIUM | `blocks[13]` | Di tích Thành Cổ Loa | Di tích Thành Cổ Loa | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cổ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Làng Đông Ngạc | Đông Ngạc村 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đông, Ngạc村) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Làng Đông Ngạc | Đông Ngạc村 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Làng Đông Ngạc' \| Thực tế='Đông Ngạc村' \| Chuẩn H1='东鄂村' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `headings[4], blocks[11]` | Làng rối nước Đào Thục | rối nước Đào Thục村 | `leftover_vietnamese` | Sót cụm từ tiếng Việt 'rối nước' chưa dịch sang tiếng Trung. | 桃熟水上木偶村 |
| `ko` | 🔵 LOW | `title` | Khu di tích quốc gia đặc biệt Đền Sóc - Hà Nội \| Deep Culture | 특별국가유적지 덴속 사원 - 하노이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
