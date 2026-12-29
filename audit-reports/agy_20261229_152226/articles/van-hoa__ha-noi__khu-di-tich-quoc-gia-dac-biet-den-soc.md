# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/khu-di-tich-quoc-gia-dac-biet-den-soc`

- **Route:** `/van-hoa/ha-noi/khu-di-tich-quoc-gia-dac-biet-den-soc`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/khu-di-tich-quoc-gia-dac-biet-den-soc
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__khu-di-tich-quoc-gia-dac-biet-den-soc.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/khu-di-tich-quoc-gia-dac-biet-den-soc | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/khu-di-tich-quoc-gia-dac-biet-den-soc | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/khu-di-tich-quoc-gia-dac-biet-den-soc | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/khu-di-tich-quoc-gia-dac-biet-den-soc | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/khu-di-tich-quoc-gia-dac-biet-den-soc | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-noi/khu-di-tich-quoc-gia-dac-biet-den-soc | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-noi/khu-di-tich-quoc-gia-dac-biet-den-soc | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `blocks[5]` | chủ yếu dưới các triều Lê và Nguyễn | 主要在李朝和阮朝时期 | `historical_error` | Sai triều đại lịch sử: dịch nhầm 'triều Lê' (黎朝) thành '李朝' (triều Lý). **→ Gợi ý:** 主要在黎朝和阮朝时期 |
| `en` | 🟡 MEDIUM | `headings[4], blocks[11]` | Làng rối nước Đào Thục | rối nước Đào Thục Village | `leftover_vietnamese` | Sót cụm từ tiếng Việt 'rối nước' chưa dịch sang tiếng Anh. **→ Gợi ý:** Dao Thuc Water Puppet Village |
| `ja` | 🟡 MEDIUM | `blocks[5]` | Đền Trình (Đền Hạ) | ディン寺（下寺） | `wrong_name` | Sai tên di tích: 'Đền Trình' bị phiên âm nhầm thành 'ディン' (Đình). **→ Gợi ý:** チン祠（下祠） |
| `ja` | 🟡 MEDIUM | `headings[4], blocks[11]` | Làng rối nước Đào Thục | rối nước Đào Thục村 | `leftover_vietnamese` | Sót cụm từ tiếng Việt 'rối nước' chưa dịch sang tiếng Nhật. **→ Gợi ý:** ダオトゥック水上人形村 |
| `ko` | 🟡 MEDIUM | `description, blocks[4]` | Thánh Gióng | 탄조인 성자 지옹 | `wrong_name` | Phiên âm sai và lặp tên 'Thánh Gióng' thành '탄조인' ngay trước '성자 지옹'. **→ Gợi ý:** 성자 지옹(Thánh Gióng) |
| `ko` | 🟡 MEDIUM | `headings[4], blocks[11]` | Làng rối nước Đào Thục | rối nước Đào Thục 마을 | `leftover_vietnamese` | Sót cụm từ tiếng Việt 'rối nước' chưa dịch sang tiếng Hàn. **→ Gợi ý:** 다오툭 수상인형극 마을 |
| `zh` | 🟡 MEDIUM | `headings[4], blocks[11]` | Làng rối nước Đào Thục | rối nước Đào Thục村 | `leftover_vietnamese` | Sót cụm từ tiếng Việt 'rối nước' chưa dịch sang tiếng Trung. **→ Gợi ý:** 桃熟水上木偶村 |
