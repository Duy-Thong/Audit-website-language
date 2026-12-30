# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/le-hoi-ruong-bac-thang-mien-doi-ban-sac-van-hoa-muong-trong-ngay-hoi-com-moi`

- **Route:** `/van-hoa/le-hoi-ruong-bac-thang-mien-doi-ban-sac-van-hoa-muong-trong-ngay-hoi-com-moi`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/le-hoi-ruong-bac-thang-mien-doi-ban-sac-van-hoa-muong-trong-ngay-hoi-com-moi
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__le-hoi-ruong-bac-thang-mien-doi-ban-sac-van-hoa-muong-trong-ngay-hoi-com-moi.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/le-hoi-ruong-bac-thang-mien-doi-ban-sac-van-hoa-muong-trong-ngay-hoi-com-moi | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/le-hoi-ruong-bac-thang-mien-doi-ban-sac-van-hoa-muong-trong-ngay-hoi-com-moi | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/le-hoi-ruong-bac-thang-mien-doi-ban-sac-van-hoa-muong-trong-ngay-hoi-com-moi | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/le-hoi-ruong-bac-thang-mien-doi-ban-sac-van-hoa-muong-trong-ngay-hoi-com-moi | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/le-hoi-ruong-bac-thang-mien-doi-ban-sac-van-hoa-muong-trong-ngay-hoi-com-moi | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/le-hoi-ruong-bac-thang-mien-doi-ban-sac-van-hoa-muong-trong-ngay-hoi-com-moi | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/le-hoi-ruong-bac-thang-mien-doi-ban-sac-van-hoa-muong-trong-ngay-hoi-com-moi | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `headings` | headings[0]: Lễ hội Ruộng bậc thang Miền Đồi... (4 phần tử) | headings[0]: Lễ hội...; headings[1]: Miền Đồi Terraced Field... (5 phần tử) | `array_mismatch` | Sót h1 tiếng Việt chưa dịch ở headings[0] và lặp tiêu đề tiếng Anh ở headings[1] (blocks[2] và blocks[4] tương tự). | Xóa phần tử h1 tiếng Việt dư ở headings[0] và blocks[2], chỉ giữ bản dịch. |
| `ja` | 🟡 MEDIUM | `headings` | headings[0]: Lễ hội Ruộng bậc thang Miền Đồi... (4 phần tử) | headings[0]: Lễ hội...; headings[1]: ミエン・ドイ棚田祭り... (5 phần tử) | `array_mismatch` | Sót h1 tiếng Việt chưa dịch ở headings[0] và lặp tiêu đề tiếng Nhật ở headings[1] (blocks[2] và blocks[4] tương tự). | Xóa phần tử h1 tiếng Việt dư ở headings[0] và blocks[2], chỉ giữ bản dịch. |
| `ko` | 🟡 MEDIUM | `blocks[22]` | gạo nếp trứng khe Miền Đồi | 미엔도이 계곡의 찹쌀 | `mistranslation` | Dịch nhầm tên giống lúa 'nếp trứng khe' thành '계곡의 찹쌀' (gạo nếp của thung lũng/khe). | Dịch là '미엔도이 쯩케(trứng khe) 찹쌀'. |
| `ko` | 🟡 MEDIUM | `headings` | headings[0]: Lễ hội Ruộng bậc thang Miền Đồi... (4 phần tử) | headings[0]: Lễ hội...; headings[1]: 미엔 도이 계단식 논 축제... (5 phần tử) | `array_mismatch` | Sót h1 tiếng Việt chưa dịch ở headings[0] và lặp tiêu đề tiếng Hàn ở headings[1] (blocks[2] và blocks[4] tương tự). | Xóa phần tử h1 tiếng Việt dư ở headings[0] và blocks[2], chỉ giữ bản dịch. |
| `zh` | 🟡 MEDIUM | `blocks[22]` | hạt dổi Chí Đạo | Chí Đạo的草果 | `mistranslation` | Dịch nhầm 'hạt dổi' thành '草果' (thảo quả); đây là hai loại gia vị khác nhau. | Dịch là 'Chí Đạo的野花椒籽（hạt dổi）' hoặc '木姜子/土沉香籽（hạt dổi）'. |
| `zh` | 🟡 MEDIUM | `headings` | headings[0]: Lễ hội Ruộng bậc thang Miền Đồi... (4 phần tử) | headings[0]: Lễ hội...; headings[1]: Miền Đồi 梯田节... (5 phần tử) | `array_mismatch` | Sót h1 tiếng Việt chưa dịch ở headings[0] và lặp tiêu đề tiếng Trung ở headings[1] (blocks[2] và blocks[4] tương tự). | Xóa phần tử h1 tiếng Việt dư ở headings[0] và blocks[2], chỉ giữ bản dịch. |
| `en` | 🔵 LOW | `blocks[14]` | Bên cạnh thịt gà, thịt lợn, xôi, bánh và rượu cần | Besides chicken, pork, sticky rice, cakes, and rượu cần | `untranslated_term` | Từ tiếng Việt 'rượu cần' sót nguyên giữa câu tiếng Anh không giải thích (lặp lại ở blocks[22]). | Dịch hoặc chú thích thành 'rượu cần (fermented rice wine drunk through bamboo straws)'. |
| `ja` | 🔵 LOW | `blocks[22]` | gạo nếp trứng khe Miền Đồi | ミエン・ドイのケー・ミエン・ドイ産もち米 | `mistranslation` | Dịch 'nếp trứng khe' (tên giống lúa nếp) thành 'ケー・ミエン・ドイ産もち米' (sót chữ 'trứng' và lặp 'Miền Đồi'). | Dịch là 'ミエン・ドイのチュンケーもち米（nếp trứng khe）'. |
