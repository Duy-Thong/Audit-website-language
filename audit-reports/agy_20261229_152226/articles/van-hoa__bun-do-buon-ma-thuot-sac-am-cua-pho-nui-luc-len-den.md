# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den`

- **Route:** `/van-hoa/bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[17]` | Bí quyết tạo màu nằm ở những hạt điều màu được đun cùng dầu ăn | 色をつける秘訣は、食用油とともに煮るクチナシの実にある | `cultural_term_error` | Dịch nhầm 'hạt điều màu' thành 'クチナシの実' (hạt dành dành). **→ Gợi ý:** 色をつける秘訣は、食用油とともに煮るアナトー（ベニノキ）の実にある |
| `ko` | 🟠 HIGH | `blocks[26]` | mới cảm nhận hết vị ngọt của cua đồng | 논우렁이의 단맛, 메추리알의 고소함 | `mistranslated` | Dịch nhầm 'cua đồng' thành '논우렁이' (ốc bươu/ốc ruộng). **→ Gợi ý:** 민물게(논게)의 단맛, 메추리알의 고소함 |
| `ja` | 🟡 MEDIUM | `blocks[28]` | những hàng bún ven đường mới lục tục dọn hàng | 道端のブン屋台がようやくのろのろと店を出し | `mistranslated` | Hiểu nhầm 'lục tục' thành 'のろのろと' (chậm chạp). **→ Gợi ý:** 道端のブン屋台が次々と店を出し始め |
