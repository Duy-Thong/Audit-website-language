# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/nghe-an/chua-trang-an`

- **Route:** `/van-hoa/nghe-an/chua-trang-an`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/nghe-an/chua-trang-an
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__nghe-an__chua-trang-an.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/chua-trang-an | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/nghe-an/chua-trang-an | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/nghe-an/chua-trang-an | 🟠 HIGH | 3 | 2 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/nghe-an/chua-trang-an | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/chua-trang-an | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/nghe-an/chua-trang-an | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/nghe-an/chua-trang-an | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[14]` | ...giúp mỗi người có thêm khoảng thời gian tĩnh tâm và hướng về những giá trị tốt đẹp. | ...차분한 느낌을 만들어내어每个人이 잠시 마음을 가라앉히고 좋은 가치를 향해 나아갈 시간을 갖게 합니다. | `mixed_script` | Chữ Hán giản thể '每个人' (mỗi người) bị lẫn trực tiếp vào giữa câu tiếng Hàn. | Thay '每个人이' bằng '각자가' hoặc '모든 사람이'. |
| `ko` | 🟠 HIGH | `blocks[14]` | Không gian thanh tĩnh của chùa mang đến cho người dân và phật tử một nơi tìm về sau những bộn bề của cuộc sống. Tiếng ch | 사원의 고요한 공간은 주민과 불자들에게 삶의 번잡함 뒤에 돌아갈 곳을 제공합니다. 종소리, 향 연기, 장엄한 예배 공간은 차분한 느낌을 만들어내어每个人이 잠시 마음을 가라앉히고 좋은 가치를 향해 나아갈 시간을 갖게 | `hanzi_in_ko` | Sót chữ Hán ngoài ngoặc (个人每) trong thân bài tiếng Hàn | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | Chùa Tràng An thuộc * phường Quỳnh Mai *, tỉnh Nghệ An. | 쭈아 짱안은 응에안성 * 꾸인마이坊 *에 속해 있습니다. | `mixed_script` | Từ 'phường' bị dịch thành chữ Hán '坊' trộn lẫn trong câu tiếng Hàn. | Sửa '꾸인마이坊' thành '꾸인마이동' hoặc '꾸인마이 프엉'. |
