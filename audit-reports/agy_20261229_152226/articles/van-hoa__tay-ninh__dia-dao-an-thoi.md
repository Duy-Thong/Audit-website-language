# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/tay-ninh/dia-dao-an-thoi`

- **Route:** `/van-hoa/tay-ninh/dia-dao-an-thoi`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/tay-ninh/dia-dao-an-thoi
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__tay-ninh__dia-dao-an-thoi.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/tay-ninh/dia-dao-an-thoi | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/tay-ninh/dia-dao-an-thoi | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/tay-ninh/dia-dao-an-thoi | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/tay-ninh/dia-dao-an-thoi | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/tay-ninh/dia-dao-an-thoi | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/tay-ninh/dia-dao-an-thoi | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/tay-ninh/dia-dao-an-thoi | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[8], blocks[11]` | những hàng tre gai, tầm vông | 竹の棘、タムボン（カラスザンショウ） | `mistranslation` | Chú thích sai 'tầm vông' (một loài tre đặc ruột) thành 'カラスザンショウ' (cây muồng truổng/hoàng mộc). | Sửa thành 'タムボン（竹の一種）' hoặc 'タムボン竹'. |
| `ko` | 🟠 HIGH | `blocks[8], blocks[9]` | hệ thống công sự, giao thông hào | 그 위에는 토치, 교통호, 전투 위치가 있었습니다. | `mistranslation` | Dịch 'công sự' thành '토치' (ngọn đuốc/đèn khò), có thể do viết thiếu từ '토치카' (lô cốt) hoặc dùng sai từ. | Sửa '토치' thành '방어 진지' hoặc '진지'. |
| `ja` | 🟡 MEDIUM | `headings[7,10,11], blocks[15,18,19]` | Chùa Long An / Chùa Hiệp Long / Chùa Bảo Pháp | Long An寺 / Hiệp Long寺 / Bảo Pháp寺 | `mixed_script_untranslated` | Tên các chùa trộn chữ Latin tiếng Việt (có dấu ở Hiệp Long, Bảo Pháp) với chữ Hán Nhật '寺'. | Phiên âm katakana đồng nhất: ロンアン寺, ヒエップロン寺, バオファップ寺. |
| `ko` | 🟡 MEDIUM | `headings[7,10,11], blocks[15,18,19]` | Chùa Long An / Chùa Hiệp Long / Chùa Bảo Pháp | Long An 사찰 / Hiệp Long 사찰 / Bảo Pháp 사찰 | `mixed_script_untranslated` | Tên các chùa trộn chữ Latin tiếng Việt (có dấu ở Hiệp Long, Bảo Pháp) với tiếng Hàn '사찰'. | Phiên âm tiếng Hàn đồng nhất: 롱안 사찰, 히엡롱 사찰, 바오팝 사찰. |
| `zh` | 🟡 MEDIUM | `headings[7,10,11], blocks[15,18,19]` | Chùa Long An / Chùa Hiệp Long / Chùa Bảo Pháp | Long An寺 / Hiệp Long寺 / Bảo Pháp寺 | `mixed_script_untranslated` | Tên các chùa trộn chữ Latin tiếng Việt (có dấu ở Hiệp Long, Bảo Pháp) với chữ Hán '寺'. | Dịch sang tiếng Trung đồng nhất: 隆安寺, 协隆寺, 宝法寺. |
| `de` | 🔵 LOW | `blocks[12]` | Ngày 23/7/1993, Địa đạo An Thới được Bộ Văn hóa – Thông tin xếp hạng | Am 23.7.1993 wurde die An-Thới-Tunnel vom Ministerium für Kultur und Information... | `grammar_error` | Sai hòa hợp số nhiều-ít trong tiếng Đức: 'die An-Thới-Tunnel' là số nhiều nhưng chia động từ 'wurde' (số ít). | Sửa 'wurde' thành 'wurden'. |
