# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/an-giang/tay-an-co-tu`

- **Route:** `/van-hoa/an-giang/tay-an-co-tu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/tay-an-co-tu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__an-giang__tay-an-co-tu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/an-giang/tay-an-co-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/an-giang/tay-an-co-tu | 🟠 HIGH | 3 | 2 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/an-giang/tay-an-co-tu | 🟠 HIGH | 3 | 1 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/an-giang/tay-an-co-tu | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/tay-an-co-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/an-giang/tay-an-co-tu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/an-giang/tay-an-co-tu | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟠 HIGH | `blocks[7]` | Hòa thượng Hoàng Ân sửa sang khu hậu tổ và chánh điện | el venerable Hoàng Ân reparó el área del patio trasero y la sala principal | `cultural_term_error` | Dịch sai 'khu hậu tổ' thành 'patio trasero' (sân sau). | el área de culto a los patriarcas (Hậu Tổ) y la sala principal |
| `ja` | 🟠 HIGH | `blocks[7]` | vào năm 1847 dưới thời vua Thiệu Trị | 1847年、嗣徳帝の治世下で建立されました | `mistranslated` | Nhầm lẫn lịch sử: dịch vua Thiệu Trị thành 嗣徳帝 (vua Tự Đức). | 1847年、紹治帝の治世下で建立されました |
| `ja` | 🟠 HIGH | `title` | Tây An Cổ Tự - An Giang \| Deep Culture | 西山古寺 - アンザン省 \| Deep Culture | `mistranslated` | Dịch sai tên chùa Tây An Cổ Tự thành 西山古寺 (Tây Sơn). | 西安古寺 - アンザン省 \| Deep Culture |
| `ko` | 🟠 HIGH | `description` | nằm dưới chân núi Sam | 사우산 기슭에 위치한 | `mistranslated` | Phiên âm sai tên Núi Sam thành '사우산'. | 삼산 기슭에 위치한 |
| `zh` | 🟠 HIGH | `blocks[7]` | vào năm 1847 dưới thời vua Thiệu Trị | 建于1847年嗣德帝时期 | `mistranslated` | Nhầm lẫn lịch sử: dịch vua Thiệu Trị thành 嗣德帝 (vua Tự Đức). | 建于1847年绍治帝时期 |
| `zh` | 🟠 HIGH | `blocks[7]` | chùa do Tổng đốc An Hà Doãn Uẩn cho xây dựng | 该寺由安河总督阮文知在出差后主持修建 | `mistranslated` | Sai nghiêm trọng nhân vật lịch sử: biến Tổng đốc Doãn Uẩn thành 阮文知 (Nguyễn Văn Tri). | 该寺由安河总督尹蕴（Doãn Uẩn）主持修建 |
| `de` | 🟡 MEDIUM | `blocks[10]` | còn phía Tây là nhà khói và khu thờ Quan Âm | während sich im Westen das Rauchhaus und der Quan-Am-Verehrungsbereich befinden | `cultural_term_error` | Dịch nghĩa đen 'nhà khói' (nhà bếp) thành 'Rauchhaus' (nhà hun khói). | die traditionelle Klosterküche (Nhà khói) |
| `ko` | 🟡 MEDIUM | `blocks[5]` | Tây An Cổ tự tọa lạc tại phường Vĩnh Tế, tỉnh An Giang, dưới chân Núi Sam, là một trong những ngôi chùa cổ nổi tiếng của | 떠이안 고사는 안장성 빈테坊, 사우산 기슭에 위치해 있으며, 쩌우독 지역의 유명한 고대 사찰 중 하나입니다. 불교 활동의 장소일 뿐만 아니라, 베트남 전통과 인도 건축의 영향을 결합한 건축 양식으로 인상을 주며, 사 | `hanzi_in_ko` | Lẫn chữ Hán (坊) trong văn bản tiếng Hàn. | Chuyển chữ Hán (坊) sang Hangul tương ứng. |
| `ja` | 🔵 LOW | `title` | Tây An Cổ Tự - An Giang \| Deep Culture | 西山古寺 - アンザン省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Tây An Cổ Tự - An Giang \| Deep Culture | 떠이안 고사 - 안장 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
