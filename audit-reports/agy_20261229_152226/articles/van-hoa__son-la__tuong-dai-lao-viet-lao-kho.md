# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/son-la/tuong-dai-lao-viet-lao-kho`

- **Route:** `/van-hoa/son-la/tuong-dai-lao-viet-lao-kho`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/son-la/tuong-dai-lao-viet-lao-kho
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__son-la__tuong-dai-lao-viet-lao-kho.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/son-la/tuong-dai-lao-viet-lao-kho | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/son-la/tuong-dai-lao-viet-lao-kho | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/son-la/tuong-dai-lao-viet-lao-kho | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/son-la/tuong-dai-lao-viet-lao-kho | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/son-la/tuong-dai-lao-viet-lao-kho | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/son-la/tuong-dai-lao-viet-lao-kho | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/son-la/tuong-dai-lao-viet-lao-kho | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟡 MEDIUM | `description` | Đây là một “địa chỉ đỏ” | Este es un "dirección... | `grammar` | Sai giống danh từ tiếng Tây Ban Nha: 'dirección' là giống cái nhưng dùng mạo từ giống đực 'Este es un'. | Esta es una "dirección... |
| `ja` | 🟡 MEDIUM | `description` | Đây là một “địa chỉ đỏ” | 「赤い地址」である。 | `mistranslation` | Dùng từ Hán-Trung '地址' (địa chỉ) không tự nhiên và sai ngữ cảnh tiếng Nhật. | 「赤い史跡」である。 |
| `ja` | 🟡 MEDIUM | `headings[8], blocks[16]` | Bản Vặt | Vặt村 | `mixed_script` | Trộn chữ Latinh có dấu tiếng Việt (Vặt) với chữ Hán/Nhật (村) trong mục Địa điểm gần đây. | ヴァット村 |
| `ko` | 🟡 MEDIUM | `headings[12], blocks[20]` | Khu du lịch Đồi Thông Bản Áng | 동이 통 반안 관광지 | `mistranslation` | Phiên âm sai 'Đồi Thông' thành '동이 통' (Dong-i Tong) thay vì dịch nghĩa 'Đồi Thông' (소나무 언덕) hoặc phiên âm đúng '도이 통'. | 반앙 소나무 언덕 관광지 |
| `ko` | 🟡 MEDIUM | `headings[8], blocks[16]` | Bản Vặt | Vặt 마을 | `mixed_script` | Trộn chữ Latinh có dấu tiếng Việt (Vặt) với chữ Hàn (마을) trong mục Địa điểm gần đây. | 반밧 / 밧 마을 |
| `zh` | 🟡 MEDIUM | `headings[4], blocks[9]` | Từ căn cứ Phiêng Sa đến Khu di tích Lao Khô | 从Phiêng Sa根据地的Lao Khô遗迹区 | `mistranslation` | Dịch 'đến' thành '的' (của), làm sai cấu trúc 'Từ A đến B' thành 'Lao Khô của căn cứ Phiêng Sa'. | 从Phiêng Sa根据地到Lao Khô遗迹区 |
| `zh` | 🟡 MEDIUM | `headings[8], blocks[16]` | Bản Vặt | Vặt村 | `mixed_script` | Trộn chữ Latinh có dấu tiếng Việt (Vặt) với chữ Hán (村) trong mục Địa điểm gần đây. | Vặt村 -> 瓦特村 (或 班瓦村) |
| `de` | 🔵 LOW | `blocks[11]` | Di tích quốc gia đặc biệt | nationales Sondendenkmal | `typo` | Sai chính tả tiếng Đức 'Sondendenkmal' (thiếu chữ 'r' trong 'Sonder-'). | nationales Sonderdenkmal |
