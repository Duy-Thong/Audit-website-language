# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ram-banh-muot-ha-tinh-gion-va-mem-trong-mot-mieng-que`

- **Route:** `/van-hoa/ram-banh-muot-ha-tinh-gion-va-mem-trong-mot-mieng-que`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ram-banh-muot-ha-tinh-gion-va-mem-trong-mot-mieng-que
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ram-banh-muot-ha-tinh-gion-va-mem-trong-mot-mieng-que.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ram-banh-muot-ha-tinh-gion-va-mem-trong-mot-mieng-que | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ram-banh-muot-ha-tinh-gion-va-mem-trong-mot-mieng-que | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ram-banh-muot-ha-tinh-gion-va-mem-trong-mot-mieng-que | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ram-banh-muot-ha-tinh-gion-va-mem-trong-mot-mieng-que | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ram-banh-muot-ha-tinh-gion-va-mem-trong-mot-mieng-que | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ram-banh-muot-ha-tinh-gion-va-mem-trong-mot-mieng-que | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ram-banh-muot-ha-tinh-gion-va-mem-trong-mot-mieng-que | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `title, h1, headings[0], blocks[2]` | Ram bánh mướt Hà Tĩnh – giòn và mềm trong một miếng quê | 하띤 쌀국수 롤 – 한 입 안에 바삭함과 부드러움이 담긴 고향의 맛 | `wrong_cultural_term` | Dịch sai tên món 'Ram bánh mướt' thành '쌀국수 롤' (cuốn phở/bún), không khớp với '람 바인 므엇' dùng trong toàn bộ thân bài. | 하띤 람 바인 므엇 – 한 입 안에 바삭함과 부드러움이 담긴 고향의 맛 |
| `en` | 🟡 MEDIUM | `blocks[6], blocks[13], blocks[15], blocks[19], blocks[21]` | bánh gạo mềm dẻo / để bánh chín / độ mềm của bánh gạo | soft, chewy rice bánh / waits for the bánh to cook / softness of the rice bánh | `leftover_vietnamese_word` | Sót từ tiếng Việt 'bánh' đứng đơn lẻ giữa câu tiếng Anh thay vì dùng 'rice sheet' hoặc 'rice cake'. | rice sheet / rice cake |
| `zh` | 🟡 MEDIUM | `blocks[11], blocks[20]` | phường Thành Sen | thành Sen 坊 | `mixed_script_leftover_vi` | Sót chữ Latin tiếng Việt có dấu viết thường ('thành Sen') trộn với chữ Hán. | 成莲坊 |
| `zh` | 🟡 MEDIUM | `blocks[9]` | Trong phương ngữ Hà Tĩnh, ram là cuốn nem rán nhỏ gọn, còn bánh mướt là loại bánh tráng mỏng làm từ bột gạo - món mà nhi | 在河静方言中，ram 指小巧的炸春卷，而 bánh mướt 则是由米粉制成的薄米皮——其他许多地区称之为卷粉或蒸粉。尽管尚无历史资料确切判定这两种食物结合的时间，河静省卷米皮的形成与水稻耕作生活及农村现成的原料来源密切相关。 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: mướt | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `zh` | 🔵 LOW | `blocks[20]` | đường Nguyễn Công Trứ, ngõ 318 Nguyễn Du hay khu Trung Tiết | Nguyễn Công Trứ 街、Nguyễn Du 巷 318 号或 Trung Tiết 区 | `mixed_script_leftover_vi` | Để nguyên tên đường/khu vực tiếng Việt có dấu trong câu tiếng Trung. | 阮公著街、阮攸318巷或忠节区 |
