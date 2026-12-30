# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/chua-quan-su`

- **Route:** `/van-hoa/ha-noi/chua-quan-su`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/chua-quan-su
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__chua-quan-su.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/chua-quan-su | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/chua-quan-su | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/chua-quan-su | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/chua-quan-su | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/chua-quan-su | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-noi/chua-quan-su | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-noi/chua-quan-su | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟡 MEDIUM | `blocks[4]` | tọa lạc tại số 73 phố Quán Sứ, phường Cửa Nam, thành phố Hà Nội. | 하노이시 꾸아남坊 꽌스 거리 73번지에 자리하고 있습니다. | `mixed_script` | Trộn chữ Hán "坊" trực tiếp vào giữa câu tiếng Hàn. | 하노이시 꾸아남동 꽌스 거리 73번지에 자리하고 있습니다. |
| `ko` | 🟡 MEDIUM | `blocks[4]` | Chùa Quán Sứ là một trong những ngôi chùa có vị trí đặc biệt quan trọng trong đời sống Phật giáo Việt Nam, tọa lạc tại s | 꽌스 사원은 베트남 불교 생활에서 특히 중요한 위치를 차지하는 사원 중 하나로, 하노이시 꾸아남坊 꽌스 거리 73번지에 자리하고 있습니다. 이 사원은 후 레 왕조 시기인 15세기경, 과거 '꽌스(Quán Sứ)'였던 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Sứ)'였던) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🔵 LOW | `title` | Chùa Quán Sứ - Hà Nội \| Deep Culture | 꽌스 사원 - 하노이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
