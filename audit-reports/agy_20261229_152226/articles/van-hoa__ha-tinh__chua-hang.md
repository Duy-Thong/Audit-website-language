# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-tinh/chua-hang`

- **Route:** `/van-hoa/ha-tinh/chua-hang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-tinh/chua-hang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-tinh__chua-hang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-hang | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-tinh/chua-hang | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-tinh/chua-hang | 🟡 MEDIUM | 6 | 0 | 5 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-tinh/chua-hang | 🟠 HIGH | 6 | 2 | 3 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-hang | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-tinh/chua-hang | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-tinh/chua-hang | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `blocks[11]` | lễ hội khai hạ đầu xuân | 下田节 | `mistranslation` | Dịch sai thuật ngữ văn hóa: "lễ hội khai hạ" bị dịch nhầm thành "下田节" (lễ hội xuống đồng). | 开贺节 |
| `zh` | 🟠 HIGH | `title, h1, headings, blocks` | Chùa Hang | 香寺 | `mistranslation` | Dịch sai hoàn toàn tên chùa: "Chùa Hang" (Hang = động đá) bị dịch thành "香寺" (Chùa Hương), gây nhầm lẫn. | 洞寺 |
| `en` | 🟡 MEDIUM | `blocks[15]` | Chùa Đá (Thạch Động Tự) | Đá (Thach Dong Tu) Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Đá (Thạch Động Tự)' \| Thực tế='Đá (Thach Dong Tu) Pagoda' \| Chuẩn H1='Stone Pagoda (Thach Dong Tu)' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Chùa Đá (Thạch Động Tự) | Đá 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đá) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Chùa Đá (Thạch Động Tự) | Đá 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Đá (Thạch Động Tự)' \| Thực tế='Đá 사찰' \| Chuẩn H1='석굴사 (석동사)' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Đại Hùng | Đại Hùng 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đại) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Đại Hùng | Đại Hùng 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Đại Hùng' \| Thực tế='Đại Hùng 사찰' \| Chuẩn H1='대웅사' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[2]` | Chùa Hang | 추아 항 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hang' \| Thực tế='추아 항' \| Chuẩn H1='축항 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Đền Cả - Dinh Đô Quan Hoàng Mười | 大庙-黄十官祠 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Cả - Dinh Đô Quan Hoàng Mười' \| Thực tế='大庙-黄十官祠' \| Chuẩn H1='大庙 - 十皇爷都城' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[21]` | Chùa Thanh Lương | 清良寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Lương' \| Thực tế='清良寺' \| Chuẩn H1='清凉寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[5]` | Nằm trên sườn Tây núi Mồng Gà thuộc dãy Hồng Lĩnh, phường Bắc Hồng Lĩnh, tỉnh Hà Tĩnh, Chùa Hang là một trong những ngôi | 香寺位于河静省北鸿岭坊鸿岭山脉鸡冠山（Mồng Gà）西侧山腰，是鸿蓝地区拥有独特空间的寺庙之一。该寺历史可追溯至后黎朝十七世纪，由一处天然岩洞形成，历经诸多变迁，直至1990年被发现并重建。岩洞、松林与礼佛空间的结合，赋予了香寺独特的风貌 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (香寺位于河静省北鸿岭坊鸿岭山脉鸡冠山（Mồng) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `ja` | 🔵 LOW | `headings[7..8], blocks[15..16]` | Chùa Đá (Thạch Động Tự), Chùa Đại Hùng | Đá寺, Đại Hùng寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán ("寺"). | 石寺（石洞寺）、大雄寺 |
| `ko` | 🔵 LOW | `title` | Chùa Hang - Hà Tĩnh \| Deep Culture | 추아 항 - 하띤 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `zh` | 🔵 LOW | `headings[7..8], blocks[15..16]` | Chùa Đá (Thạch Động Tự), Chùa Đại Hùng | Đá寺, Đại Hùng寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán ("寺"). | 石寺（石洞寺）、大雄寺 |
