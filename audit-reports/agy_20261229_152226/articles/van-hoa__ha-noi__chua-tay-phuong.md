# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/chua-tay-phuong`

- **Route:** `/van-hoa/ha-noi/chua-tay-phuong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/chua-tay-phuong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__chua-tay-phuong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/chua-tay-phuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/chua-tay-phuong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/chua-tay-phuong | 🟠 HIGH | 4 | 2 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/chua-tay-phuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/chua-tay-phuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-noi/chua-tay-phuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-noi/chua-tay-phuong | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[5]` | với kết cấu khung gỗ lim, mái ngói mũi hài nhiều tầng cong vút | 자단나무 골조 구조, 여러 층으로 굽이치는 처마의 응와 지붕 | `mistranslation` | Dịch sai "gỗ lim" thành "자단나무" (gỗ trắc/đàn hương) và phiên âm bừa "ngói" thành "응와". | 철목(림 나무) 골조 구조, 여러 층으로 굽이치는 기와 지붕 |
| `ko` | 🟠 HIGH | `blocks[6]` | Ngoài ra, chùa còn lưu giữ nhiều tượng Phật | 此外, 사원에는 여러 시대에 걸친 베트남 불교 예술의 발전을 반영하는 | `mixed_script` | Trộn chữ Hán "此外" (Ngoài ra) vào giữa văn bản tiếng Hàn. | 이 외에도 사원에는 |
| `ja` | 🟡 MEDIUM | `blocks[4]` | thuộc xã Thạch Xá, thành phố Hà Nội. | ハノイ市タイクサ社のカウラウ山の頂に位置しています。 | `mistranslated_proper_noun` | Phiên âm sai tên xã "Thạch Xá" thành "タイクサ" (giống Tây Xá). | ハノイ市タックサ社のカウラウ山の頂に位置しています。 |
| `ko` | 🟡 MEDIUM | `blocks[6]` | Giá trị nổi bật nhất của Chùa Tây Phương là bộ sưu tập 62 tượng Phật bằng gỗ được tạc chủ yếu vào thế kỷ XVIII. Trong đó | 떠이프엉 사원의 가장 뛰어난 가치는 주로 18세기에 조성된 62구의 목조 불상 컬렉션입니다. 그중 가장 유명한 것은 18구의 나한상으로, 생동감 있는 형태, 사실적인 표현, 각 인물의 내면 상태를 깊이 있게 묘사한 | `hanzi_in_ko` | Lẫn chữ Hán (外此) trong văn bản tiếng Hàn. | Chuyển chữ Hán (外此) sang Hangul tương ứng. |
| `ko` | 🔵 LOW | `title` | Chùa Tây Phương - Hà Nội \| Deep Culture | 떠이프엉 사원 - 하노이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
