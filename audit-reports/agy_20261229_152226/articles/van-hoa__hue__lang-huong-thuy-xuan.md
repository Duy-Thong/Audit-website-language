# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hue/lang-huong-thuy-xuan`

- **Route:** `/van-hoa/hue/lang-huong-thuy-xuan`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hue/lang-huong-thuy-xuan
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hue__lang-huong-thuy-xuan.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hue/lang-huong-thuy-xuan | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hue/lang-huong-thuy-xuan | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hue/lang-huong-thuy-xuan | 🟠 HIGH | 2 | 1 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hue/lang-huong-thuy-xuan | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hue/lang-huong-thuy-xuan | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hue/lang-huong-thuy-xuan | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hue/lang-huong-thuy-xuan | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[5]` | được UBND tỉnh Thừa Thiên Huế công nhận là nghề truyền thống | 티엔후에성 인민위원회로부터 전통 직업으로 인정받았습니다. | `proper_noun_error` | Thiếu chữ 'Thừa' (트어) trong tên tỉnh 'Thừa Thiên Huế', viết thành '티엔후에성'. | 트어티엔후에성 인민위원회로부터 |
| `de` | 🟡 MEDIUM | `blocks[13]` | Thủy Xuân đem đến một góc Huế vừa truyền thống, vừa sống động | bietet Thủy Xuân einen Eck von Huế, der zugleich traditionell und lebendig ist | `grammar_error` | Sai giống danh từ tiếng Đức: 'Eck' không dùng mạo từ giống đực 'einen' (phải là 'eine Ecke von Huế, die...'). | bietet Thủy Xuân eine Ecke von Huế, die zugleich traditionell und lebendig ist |
| `es` | 🟡 MEDIUM | `blocks[6]` | nhang vòng, nụ trầm và nhiều sản phẩm khác | incienso en espiral, varillas de agar y otros productos | `mistranslation` | Dịch sai 'nụ trầm' (hương nụ hình nón) thành 'varillas de agar' (nhang que). | incienso en espiral, conos de agar y otros productos |
| `ja` | 🔵 LOW | `blocks[4], blocks[13]` | Nằm trên đường Huyền Trân Công Chúa... khám phá Cố đô hôm nay. | 「フエ市トゥイスアン街区のフエン・チャン・コン・チュア通り...架け橋となっています。」 | `formatting_artifact` | Toàn bộ thân bài tiếng Nhật bị bọc trong cặp dấu ngoặc kép thừa 「...」 ở blocks[4] và blocks[13]. | Xóa dấu 「 ở đầu blocks[4] và dấu 」 ở cuối blocks[13]. |
| `ko` | 🔵 LOW | `blocks[4]` | kết nối hành trình với đồi Vọng Cảnh | 관광객들은 보응깐 언덕 | `proper_noun_error` | Phiên âm 'Vọng Cảnh' thành '보응깐' không tự nhiên và sai âm 'Vọng' (nên là 봉깐). | 봉깐 언덕 |
