# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-thap/chua-sac-tu-linh-thuu`

- **Route:** `/van-hoa/dong-thap/chua-sac-tu-linh-thuu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-thap/chua-sac-tu-linh-thuu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-thap__chua-sac-tu-linh-thuu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/chua-sac-tu-linh-thuu | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-thap/chua-sac-tu-linh-thuu | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-thap/chua-sac-tu-linh-thuu | 🟠 HIGH | 4 | 1 | 2 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-thap/chua-sac-tu-linh-thuu | 🟡 MEDIUM | 4 | 0 | 4 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/chua-sac-tu-linh-thuu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-thap/chua-sac-tu-linh-thuu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-thap/chua-sac-tu-linh-thuu | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `h1` | Chùa Sắc Tứ Linh Thứu | 삭뜨린흐우 사찰 | `sai tên địa danh` | 'Linh Thứu' bị phiên âm sai thành '린흐우' (Linh Hữu) thay vì '린뜨우'; lặp lại ở title, description, headings và blocks. | Sửa '삭뜨린흐우' thành '삭뜨린뜨우'. |
| `de` | 🟡 MEDIUM | `blocks[7]` | dựa trên quan niệm phong thủy về vùng đất có long mạch. | basierend auf der Feng-Shui-Vorstellung eines Landes mit einem long mạch. | `từ tiếng Việt sót` | Thuật ngữ 'long mạch' bị giữ nguyên tiếng Việt giữa câu tiếng Đức. | Dịch thành 'Drachenader'. |
| `en` | 🟡 MEDIUM | `blocks[10]` | Quần thể gồm tam quan, chánh điện, nhà Tổ cùng hệ thống cột gỗ lớn | The complex includes a three-entrance gate, the main hall, the Tổ house, and a system of large wooden columns | `từ tiếng Việt sót` | Từ 'Tổ' trong 'nhà Tổ' bị giữ nguyên tiếng Việt giữa câu tiếng Anh. | Sửa 'the Tổ house' thành 'the Patriarchs' Hall' hoặc 'the Ancestral Hall'. |
| `fr` | 🟡 MEDIUM | `blocks[7]` | dựa trên quan niệm phong thủy về vùng đất có long mạch. | en se fondant sur la conception feng shui d'une terre dotée d'un long mạch. | `từ tiếng Việt sót` | Thuật ngữ 'long mạch' bị giữ nguyên tiếng Việt giữa câu tiếng Pháp. | Dịch thành 'veine du dragon'. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Khu Di tích Chiến thắng Ấp Bắc | Khu Di tích Chiến thắng Ấp Bắc | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Chiến, thắng, Ấp, Bắc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Chùa Linh Quang | Linh Quang寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Linh Quang' \| Thực tế='Linh Quang寺' \| Chuẩn H1='リン・クアン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Khu Di tích Chiến thắng Ấp Bắc | Khu Di tích Chiến thắng Ấp Bắc | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Chiến, thắng, Ấp, Bắc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Linh Quang | Linh Quang 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Linh Quang' \| Thực tế='Linh Quang 사찰' \| Chuẩn H1='린광 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Khu Di tích Chiến thắng Ấp Bắc | Khu Di tích Chiến thắng Ấp Bắc | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Chiến, thắng, Bắc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Chùa Linh Quang | Linh Quang寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Linh Quang' \| Thực tế='Linh Quang寺' \| Chuẩn H1='灵光寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[5]` | Chùa Sắc Tứ Linh Thứu tọa lạc tại ấp Chợ, xã Long Hưng, tỉnh Đồng Tháp | 敕赐灵鹫寺坐落于同塔省Long Hưng乡Ấp Chợ | `trộn ký tự lạ` | Tên địa danh 'Long Hưng' và 'Ấp Chợ' giữ nguyên chữ Latin có dấu giữa câu tiếng Trung. | Chuyển sang chữ Hán hoặc phiên âm tiếng Trung, ví dụ '隆兴社市邑'. |
| `zh` | 🟡 MEDIUM | `blocks[5]` | Chùa Sắc Tứ Linh Thứu tọa lạc tại ấp Chợ, xã Long Hưng, tỉnh Đồng Tháp, là một trong những ngôi chùa cổ nổi bật của vùng | 敕赐灵鹫寺坐落于同塔省Long Hưng乡Ấp Chợ，是昔日美湫—周城地区著名的古寺之一。该寺源于龙泉寺，约形成于18世纪，至今已有近三个世纪的历史。寺中不仅保存了许多建筑、造像和古物价值，还与阮福映（后来的嘉隆帝）在流亡期间曾来此避难的 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Chợ，是昔日美湫—周城地区著名的古寺之一。该寺源于龙泉寺，约形成于18世纪，至今已有近三个世纪的历史。寺中不仅保存了许多建筑、造像和古物价值，还与阮福映（后来的嘉隆帝）在流亡期间曾来此避难的传统说法相关联。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `en` | 🔵 LOW | `headings[3]` | Long Tuyền Tự: ngôi chùa được ban sắc tứ | Long Tuyền Tự: the pagoda that was granted a sắc tứ | `từ tiếng Việt sót` | Thuật ngữ 'sắc tứ' để nguyên tiếng Việt không có chú giải giữa câu tiếng Anh; lặp lại ở blocks[6], blocks[8]. | Dịch hoặc chú giải thành 'a royal decree (sắc tứ)'. |
| `ja` | 🔵 LOW | `title` | Chùa Sắc Tứ Linh Thứu - Đồng Tháp \| Deep Culture | サク・トゥ・リン・トゥ寺院 - ドンタップ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Sắc Tứ Linh Thứu - Đồng Tháp \| Deep Culture | 삭뜨린흐우 사찰 - 동탑 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
