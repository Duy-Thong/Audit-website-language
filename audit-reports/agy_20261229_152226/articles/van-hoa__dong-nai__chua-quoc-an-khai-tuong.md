# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-nai/chua-quoc-an-khai-tuong`

- **Route:** `/van-hoa/dong-nai/chua-quoc-an-khai-tuong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-nai/chua-quoc-an-khai-tuong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-nai__chua-quoc-an-khai-tuong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/chua-quoc-an-khai-tuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-nai/chua-quoc-an-khai-tuong | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-nai/chua-quoc-an-khai-tuong | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-nai/chua-quoc-an-khai-tuong | 🔵 LOW | 1 | 0 | 0 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/chua-quoc-an-khai-tuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-nai/chua-quoc-an-khai-tuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-nai/chua-quoc-an-khai-tuong | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟡 MEDIUM | `blocks[12]` | Ngôi chùa Khải Tường trong lịch sử gắn với thời kỳ Nguyễn Ánh hoạt động tại Gia Định. Đây cũng là địa điểm được nhắc đến | 역사 속 카이즈엉 사찰은 응우옌 아인( Nguyen Ánh)이 자딘에서 활동하던 시기와 연결됩니다. 이곳은 또한 응우옌 왕조 역사에서 1791년 사찰의 후료 구역에서 태어난 응우옌 푹 담(Nguyễn Phúc Đảm | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (담(Nguyễn, Đảm) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ja` | 🔵 LOW | `title` | Chùa Quốc Ân Khải Tường - Đồng Nai \| Deep Culture | クオック・アン・カイ・トゥオン寺 - ドンナイ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Quốc Ân Khải Tường - Đồng Nai \| Deep Culture | 꾸옥언카이즈엉 사찰 - 동나이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `zh` | 🔵 LOW | `blocks[5]` | Chùa Quốc Ân Khải Tường nằm tại khu vực ấp Đất Mới, xã Long Phước, tỉnh Đồng Nai . | 国恩启祥寺位于 同奈省隆福乡 新土村区域。 | `mistranslation` | Dịch nghĩa đen địa danh riêng 'ấp Đất Mới' thành '新土村' thay vì phiên âm, và thừa khoảng trắng. | Sửa thành '位于同奈省隆福乡达梅邑（Đất Mới）区域'. |
