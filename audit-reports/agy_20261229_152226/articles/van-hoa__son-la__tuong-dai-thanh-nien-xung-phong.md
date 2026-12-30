# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/son-la/tuong-dai-thanh-nien-xung-phong`

- **Route:** `/van-hoa/son-la/tuong-dai-thanh-nien-xung-phong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/son-la/tuong-dai-thanh-nien-xung-phong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__son-la__tuong-dai-thanh-nien-xung-phong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/son-la/tuong-dai-thanh-nien-xung-phong | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/son-la/tuong-dai-thanh-nien-xung-phong | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/son-la/tuong-dai-thanh-nien-xung-phong | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/son-la/tuong-dai-thanh-nien-xung-phong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/son-la/tuong-dai-thanh-nien-xung-phong | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/son-la/tuong-dai-thanh-nien-xung-phong | 🔵 LOW | 2 | 0 | 0 | 2 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/son-la/tuong-dai-thanh-nien-xung-phong | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[11]` | Ngày nay, Ngã ba Cò Nòi là điểm dừng trong hành trình tìm hiểu Chiến dịch Điện Biên Phủ | 오늘날 꼬노이 삼거리는 디엔비엔푸 전역을 알아보는 여정의 들러리이며 | `mistranslation` | Dịch sai hoàn toàn 'điểm dừng' (điểm dừng chân) thành '들러리' (người làm nền, vai phụ). | 들르는 곳 / 방문지 |
| `zh` | 🟡 MEDIUM | `description, blocks[5]` | xã Mai Sơn, tỉnh Sơn La | 山罗省梅山县 | `mistranslation` | Dịch sai cấp hành chính: 'xã Mai Sơn' bị dịch thành '梅山县' (huyện Mai Sơn). | 山罗省梅山社 |
| `de` | 🔵 LOW | `blocks[7]` | một trong những “tọa độ lửa” | zu einem der „Feuerkoordinaten“ | `grammar` | Sai giống/cách tiếng Đức: 'Koordinate' là giống cái, phải là 'einer der „Feuerkoordinaten“' chứ không phải 'einem'. | zu einer der „Feuerkoordinaten“ |
| `de` | 🔵 LOW | `blocks[7]` | thanh niên xung phong, bộ đội | die Freiwilligen Jugend, Soldaten | `grammar` | Chia sai đuôi tính từ số ít giống cái: phải là 'die Freiwillige Jugend' (không có -n). | die Freiwillige Jugend |
