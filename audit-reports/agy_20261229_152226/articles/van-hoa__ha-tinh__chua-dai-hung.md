# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-tinh/chua-dai-hung`

- **Route:** `/van-hoa/ha-tinh/chua-dai-hung`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-tinh/chua-dai-hung
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-tinh__chua-dai-hung.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-dai-hung | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-tinh/chua-dai-hung | 🟠 HIGH | 3 | 1 | 1 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-tinh/chua-dai-hung | 🟠 HIGH | 5 | 1 | 3 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-tinh/chua-dai-hung | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-dai-hung | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-tinh/chua-dai-hung | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-tinh/chua-dai-hung | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[8], blocks[9]` | Thủy tổ Kinh Dương Vương | 水祖京陽王 | `mistranslation` | Dịch sai từ Hán-Việt "Thủy tổ" (始祖 - tổ tiên đầu tiên) thành "水祖" (Thủy = nước). | 始祖京陽王 |
| `ko` | 🟠 HIGH | `blocks[8], blocks[9]` | Thủy tổ Kinh Dương Vương | 수조 경양왕 | `mistranslation` | Dịch sai từ Hán-Việt "Thủy tổ" (始祖 - tổ tiên đầu tiên) thành "수조" (水祖 = tổ nước); tiếng Hàn đúng là "시조". | 시조 경양왕 |
| `en` | 🟡 MEDIUM | `blocks[17]` | Chùa Đá (Thạch Động Tự) | Đá (Thach Dong Tu) Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Đá (Thạch Động Tự)' \| Thực tế='Đá (Thach Dong Tu) Pagoda' \| Chuẩn H1='Stone Pagoda (Thach Dong Tu)' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `en` | 🟡 MEDIUM | `blocks[8], blocks[9]` | Thủy tổ Kinh Dương Vương | Temple of Thủy tổ Kinh Dương Vương | `untranslated_term` | Sót danh từ chung tiếng Việt "Thủy tổ" chưa dịch trong câu tiếng Anh. | Founding Ancestor Kinh Dương Vương |
| `ja` | 🟡 MEDIUM | `blocks[18]` | Chùa Hang | ハン寺（洞窟寺院） | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hang' \| Thực tế='ハン寺（洞窟寺院）' \| Chuẩn H1='ハン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Đá (Thạch Động Tự) | Đá 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đá) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Đá (Thạch Động Tự) | Đá 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Đá (Thạch Động Tự)' \| Thực tế='Đá 사찰' \| Chuẩn H1='석굴사 (석동사)' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Chùa Hang | 항 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hang' \| Thực tế='항 사찰' \| Chuẩn H1='축항 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[19]` | Đền Cả - Dinh Đô Quan Hoàng Mười | 大庙-黄十官祠 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Cả - Dinh Đô Quan Hoàng Mười' \| Thực tế='大庙-黄十官祠' \| Chuẩn H1='大庙 - 十皇爷都城' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🔵 LOW | `headings[7], blocks[17]` | Chùa Đá (Thạch Động Tự) | Đá寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt ("Đá") với chữ Hán ("寺"), không nhất quán với "石寺（石洞寺）". | 石寺（石洞寺） |
| `ko` | 🔵 LOW | `title` | Chùa Đại Hùng - Hà Tĩnh \| Deep Culture | 대웅사 - 하띤 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `zh` | 🔵 LOW | `headings[7], blocks[17]` | Chùa Đá (Thạch Động Tự) | Đá寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt ("Đá") với chữ Hán ("寺"), không nhất quán với "石寺（石洞寺）". | 石寺（石洞寺） |
