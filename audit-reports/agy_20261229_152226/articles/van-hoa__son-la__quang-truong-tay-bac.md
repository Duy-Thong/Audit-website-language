# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/son-la/quang-truong-tay-bac`

- **Route:** `/van-hoa/son-la/quang-truong-tay-bac`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/son-la/quang-truong-tay-bac
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__son-la__quang-truong-tay-bac.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/son-la/quang-truong-tay-bac | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/son-la/quang-truong-tay-bac | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/son-la/quang-truong-tay-bac | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/son-la/quang-truong-tay-bac | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/son-la/quang-truong-tay-bac | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/son-la/quang-truong-tay-bac | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/son-la/quang-truong-tay-bac | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `headings[3], blocks[6], blocks[8]` | hoa ban | Bananenblüte | `cultural_term` | Dịch sai 'hoa ban' (loài hoa biểu tượng vùng Tây Bắc) thành 'Bananenblüte' (hoa chuối). | Ban-Blüte |
| `fr` | 🟡 MEDIUM | `headings[3], blocks[6], blocks[8]` | hoa ban | fleur de banian | `cultural_term` | Dịch sai 'hoa ban' (loài hoa biểu tượng vùng Tây Bắc) thành 'fleur de banian' (hoa cây đa). | fleur de ban |
| `zh` | 🟡 MEDIUM | `blocks[5]` | phường Chiềng Cơi | Chiềng Cơi坊 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu (Chiềng Cơi) với chữ Hán (坊) trong câu tiếng Trung. | 呈柯坊 |
| `zh` | 🟡 MEDIUM | `blocks[5]` | Giữa không gian đô thị miền núi, Quảng trường Tây Bắc nổi bật với Tượng đài “Bác Hồ với đồng bào các dân tộc Tây Bắc” và | 在山区城市空间中，西北广场以“胡伯伯与西北各族人民”雕像群和富有高山区历史文化印记的景观群而著称。广场位于山罗省苏孝坊和Chiềng Cơi坊区域，是大型公共空间，也是全省政治、文化和社区活动举办的场所。 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: 在山区城市空间中，西北广场以“胡伯伯与西北各族人民”雕像群和富有高山区历史文化印记的景观群而著称。广场位于山罗省苏孝坊和Chiềng, Cơi坊区域，是大型公共空间，也是全省政治、文化和社区活动举办的场所。 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
