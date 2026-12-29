# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-nai/den-tho-nguyen-huu-canh`

- **Route:** `/van-hoa/dong-nai/den-tho-nguyen-huu-canh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-nai/den-tho-nguyen-huu-canh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-nai__den-tho-nguyen-huu-canh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/den-tho-nguyen-huu-canh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-nai/den-tho-nguyen-huu-canh | 🟡 MEDIUM | 4 | 0 | 2 | 2 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-nai/den-tho-nguyen-huu-canh | 🟡 MEDIUM | 3 | 0 | 1 | 2 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-nai/den-tho-nguyen-huu-canh | 🟠 HIGH | 2 | 1 | 0 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/den-tho-nguyen-huu-canh | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-nai/den-tho-nguyen-huu-canh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-nai/den-tho-nguyen-huu-canh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `blocks[5]` | danh tướng thời chúa Nguyễn | 他是阮主时期的名称 | `mistranslation` | Dịch sai nghĩa/nhầm chữ Hán: "danh tướng" (名将) bị viết nhầm thành "名称" (tên gọi). | 他是阮主时期的名将 |
| `ja` | 🟡 MEDIUM | `blocks[8]` | nền lát gạch tàu | 床はタウ砖が敷かれ | `mixed_script` | Dùng chữ Hán giản thể tiếng Trung "砖" lẫn trong câu tiếng Nhật. | 床はタウ煉瓦が敷かれ |
| `ja` | 🟡 MEDIUM | `blocks[8]` | hoành phi, liễn đối, bao lam và hương án | 横額、対聯、 bao lam、香案があります | `untranslated_word` | Sót cụm từ tiếng Việt "bao lam" giữa câu tiếng Nhật. | 横額、対聯、透かし彫りの欄間（バオラム）、香案があります |
| `ko` | 🟡 MEDIUM | `blocks[8]` | Kiến trúc hiện tồn của đền theo dạng chữ Nhị. Chánh điện có hình vuông, tường xây bằng gạch, nền lát gạch tàu và mái lợp | 현존하는 사당의 건축은 '이(二)'자 형태이다. 정전은 정사각형으로 벽은 벽돌로 쌓았고 바닥은 타우 타일을 깔았으며 지붕은 기와로 덮었다. 내부에는 목재 기둥과 전통 건축 양식으로 조각된 현판, 주련, 보람, 향안이 | `hanzi_in_ko` | Lẫn chữ Hán (二) trong văn bản tiếng Hàn. | Chuyển chữ Hán (二) sang Hangul tương ứng. |
| `fr` | 🔵 LOW | `blocks[13]` | học sinh, sinh viên và người dân | d'élèves, d'étudiants et de habitants | `grammar_error` | Lỗi ngữ pháp tiếng Pháp: "de habitants" phải viết lược âm thành "d'habitants". | d'élèves, d'étudiants et d'habitants |
| `ja` | 🔵 LOW | `headings[7..9]` | Chùa Ông... / Chùa Đại Giác / Chùa Thanh Lương | Ông - Thất Phủ Cổ Miếu寺 / Đại Giác寺 / Thanh Lương寺 | `mixed_script` | Trộn ký tự Latin có dấu tiếng Việt với chữ Hán (寺) trong mục địa điểm gần đây. | オング寺 - 七府古廟 / ダイギアック寺 / タインレオン寺 |
| `ja` | 🔵 LOW | `title` | Đền thờ Nguyễn Hữu Cảnh - Đồng Nai \| Deep Culture | グエン・フー・カイン廟 - ドンナイ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `headings[7..9]` | Chùa Ông... / Chùa Đại Giác / Chùa Thanh Lương | Ông - Thất Phủ Cổ Miếu 사찰 / Đại Giác 사찰 / Thanh Lương 사찰 | `mixed_script` | Trộn ký tự Latin có dấu tiếng Việt với chữ Hangul (사찰) trong mục địa điểm gần đây. | 오공사 - 칠부고묘 / 다이각 사원 / 타인르엉 사원 |
| `ko` | 🔵 LOW | `title` | Đền thờ Nguyễn Hữu Cảnh - Đồng Nai \| Deep Culture | 응우옌 흐우 까인 사당 - 동나이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `zh` | 🔵 LOW | `headings[7..9]` | Chùa Ông... / Chùa Đại Giác / Chùa Thanh Lương | Ông - Thất Phủ Cổ Miếu寺 / Đại Giác寺 / Thanh Lương寺 | `mixed_script` | Trộn ký tự Latin có dấu tiếng Việt với chữ Hán (寺) trong mục địa điểm gần đây. | 翁寺 - 七府古庙 / 大觉寺 / 清凉寺 |
