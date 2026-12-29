# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/72-nam-ngay-bac-ho-ve-phu-chu-tich-gin-giu-di-san-cua-nguoi`

- **Route:** `/van-hoa/72-nam-ngay-bac-ho-ve-phu-chu-tich-gin-giu-di-san-cua-nguoi`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/72-nam-ngay-bac-ho-ve-phu-chu-tich-gin-giu-di-san-cua-nguoi
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__72-nam-ngay-bac-ho-ve-phu-chu-tich-gin-giu-di-san-cua-nguoi.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/72-nam-ngay-bac-ho-ve-phu-chu-tich-gin-giu-di-san-cua-nguoi | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/72-nam-ngay-bac-ho-ve-phu-chu-tich-gin-giu-di-san-cua-nguoi | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/72-nam-ngay-bac-ho-ve-phu-chu-tich-gin-giu-di-san-cua-nguoi | 🔵 LOW | 2 | 0 | 0 | 2 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/72-nam-ngay-bac-ho-ve-phu-chu-tich-gin-giu-di-san-cua-nguoi | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/72-nam-ngay-bac-ho-ve-phu-chu-tich-gin-giu-di-san-cua-nguoi | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/72-nam-ngay-bac-ho-ve-phu-chu-tich-gin-giu-di-san-cua-nguoi | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/72-nam-ngay-bac-ho-ve-phu-chu-tich-gin-giu-di-san-cua-nguoi | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🔵 LOW | `blocks[26]` | Từ nhà sàn, ao cá đến những kỷ vật giản dị, di sản tại khu Phủ Chủ tịch | 高床式住居や鯉の池から素朴な遺品に至るまで、主席宮殿地区の遺産は | `cultural_term_error` | Dịch 'ao cá' thành 'hồ cá koi' (鯉の池) và không nhất quán tên '主席府'. | 高床式住居や魚の池から素朴な遺品に至るまで、主席府地区の遺産は |
| `ko` | 🔵 LOW | `blocks[16]` | đoàn đại biểu anh hùng, chiến sĩ thi đua các lực lượng vũ trang | 남부 해방 인민무장세력의 영웅, 전투 영웅 대표단이 | `mistranslated` | Dịch 'chiến sĩ thi đua' thành '전투 영웅' (anh hùng chiến đấu). | 영웅 및 모범 전사 대표단이 |
| `ko` | 🔵 LOW | `title` | 72 năm ngày Bác Hồ về Phủ Chủ tịch: Gìn giữ di sản của Người - Toàn quốc \| Deep Culture | 72 năm ngày Bác Hồ về Phủ Chủ tịch: Gìn giữ di sản của Người - 전국 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
