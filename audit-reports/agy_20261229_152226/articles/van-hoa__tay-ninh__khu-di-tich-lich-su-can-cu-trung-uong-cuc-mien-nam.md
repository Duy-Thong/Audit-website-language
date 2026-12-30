# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/tay-ninh/khu-di-tich-lich-su-can-cu-trung-uong-cuc-mien-nam`

- **Route:** `/van-hoa/tay-ninh/khu-di-tich-lich-su-can-cu-trung-uong-cuc-mien-nam`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/tay-ninh/khu-di-tich-lich-su-can-cu-trung-uong-cuc-mien-nam
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__tay-ninh__khu-di-tich-lich-su-can-cu-trung-uong-cuc-mien-nam.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/tay-ninh/khu-di-tich-lich-su-can-cu-trung-uong-cuc-mien-nam | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/tay-ninh/khu-di-tich-lich-su-can-cu-trung-uong-cuc-mien-nam | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/tay-ninh/khu-di-tich-lich-su-can-cu-trung-uong-cuc-mien-nam | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/tay-ninh/khu-di-tich-lich-su-can-cu-trung-uong-cuc-mien-nam | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/tay-ninh/khu-di-tich-lich-su-can-cu-trung-uong-cuc-mien-nam | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/tay-ninh/khu-di-tich-lich-su-can-cu-trung-uong-cuc-mien-nam | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/tay-ninh/khu-di-tich-lich-su-can-cu-trung-uong-cuc-mien-nam | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `description` | nhiều nhà làm việc và hầm chông được phục dựng nguyên trạng... địa chỉ đỏ | 多くの作業小屋や蟻地獄が当時のまま復元された... 誇りをもって教育する赤い地址です。 | `mistranslation` | Dịch sai 'hầm chông' thành '蟻地獄' (hố kiến sư tử) và dịch máy móc 'địa chỉ đỏ' thành chữ Hán '赤い地址'. | Sửa '蟻地獄' thành '落とし穴（竹槍の罠）' và '赤い地址' thành '革命の聖地'. |
| `ko` | 🟠 HIGH | `headings[14], blocks[21]` | Tòa Thánh Tây Ninh | 떠이닌 성당 | `mistranslation_cultural_term` | Dịch 'Tòa Thánh Tây Ninh' (đạo Cao Đài) thành '성당' (nhà thờ Công giáo). | Sửa thành '떠이닌 성좌 (까오다이교 성지)' hoặc '떠이닌 성좌'. |
| `en` | 🟡 MEDIUM | `headings, blocks` | Quan Âm Tự \| Chùa Quan Âm (15 headings, 22 blocks) | Quan Am Pagoda (14 headings, 21 blocks) | `array_length_mismatch` | Thiếu 1 phần tử ở mục Địa điểm gần đây: 'Quan Âm Tự' và 'Chùa Quan Âm' bị gộp thành 1 mục 'Quan Am Pagoda'. | Giữ đủ 15 headings và 22 blocks, phân biệt hai địa điểm. |
| `ja` | 🟡 MEDIUM | `headings[8], blocks[16]` | Núi Bà Đen | Bà Đen山 | `mixed_script_untranslated` | Trộn chữ Latin có dấu tiếng Việt 'Bà Đen' với chữ Hán Nhật '山'. | Phiên âm đồng nhất thành 'バーデン山'. |
| `ko` | 🟡 MEDIUM | `headings[8], blocks[16]` | Núi Bà Đen | Bà Đen산 | `mixed_script_untranslated` | Trộn chữ Latin có dấu tiếng Việt 'Bà Đen' với chữ Hàn '산'. | Phiên âm đồng nhất thành '바덴산'. |
| `zh` | 🟡 MEDIUM | `headings[8], blocks[16]` | Núi Bà Đen | Bà Đen山 | `mixed_script_untranslated` | Trộn chữ Latin có dấu tiếng Việt 'Bà Đen' với chữ Hán '山'. | Dịch đồng nhất thành '黑婆山'. |
