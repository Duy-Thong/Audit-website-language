# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-nai/chua-ong-that-phu-co-mieu`

- **Route:** `/van-hoa/dong-nai/chua-ong-that-phu-co-mieu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-nai/chua-ong-that-phu-co-mieu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-nai__chua-ong-that-phu-co-mieu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/chua-ong-that-phu-co-mieu | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-nai/chua-ong-that-phu-co-mieu | 🟡 MEDIUM | 7 | 0 | 6 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-nai/chua-ong-that-phu-co-mieu | 🟡 MEDIUM | 8 | 0 | 7 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-nai/chua-ong-that-phu-co-mieu | 🟠 HIGH | 9 | 1 | 8 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/chua-ong-that-phu-co-mieu | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-nai/chua-ong-that-phu-co-mieu | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-nai/chua-ong-that-phu-co-mieu | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `blocks[12]` | trong đó phần tiền sảnh bằng đá xanh Bửu Long là một trong những đặc điểm nổi bật | 其中宝玉（Bửu Long）青石建造的前厅是该建筑的突出特点之一。 | `wrong_name` | Dịch sai tên địa danh: 'Bửu Long' (Bảo Long / 宝龙) bị dịch nhầm thành '宝玉' (Bửu Ngọc). | 宝龙（Bửu Long）青石 |
| `en` | 🟡 MEDIUM | `blocks[16]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh Temple | `leftover_vi` | Sót từ tiếng Việt 'thờ' trong tên địa danh tiếng Anh khi thay 'Đền' bằng 'Temple'. | Nguyễn Hữu Cảnh Temple |
| `en` | 🟡 MEDIUM | `blocks[5]` | nằm tại khu vực Cù lao Phố, phường Trấn Biên, tỉnh Đồng Nai. | is located in the Cù lao Phố area, phường Trấn Biên, tỉnh Đồng Nai. | `leftover_vi` | Sót từ hành chính tiếng Việt 'phường' và 'tỉnh' chưa dịch giữa câu tiếng Anh. | Trấn Biên Ward, Đồng Nai Province |
| `en` | 🟡 MEDIUM | `headings[7]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh Temple | `leftover_vi` | Sót từ tiếng Việt 'thờ' trong tên địa danh tiếng Anh khi thay 'Đền' bằng 'Temple'. | Nguyễn Hữu Cảnh Temple |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh祠 | `leftover_vi` | Sót từ tiếng Việt 'thờ' trước tên nhân vật khi dịch 'Đền' thành '祠'. | グエン・フー・カイン祠 |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Đại Giác | Đại Giác寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đại) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Đại Giác | Đại Giác寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Đại Giác' \| Thực tế='Đại Giác寺' \| Chuẩn H1='ダイギアック寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[18]` | Chùa Thanh Lương | Thanh Lương寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Lương寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[18]` | Chùa Thanh Lương | Thanh Lương寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Lương' \| Thực tế='Thanh Lương寺' \| Chuẩn H1='タインレオン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `headings[7]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh祠 | `leftover_vi` | Sót từ tiếng Việt 'thờ' trước tên nhân vật khi dịch 'Đền' thành '祠'. | グエン・フー・カイン祠 |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh 사당 | `leftover_vi` | Sót từ tiếng Việt 'thờ' trước tên nhân vật khi dịch 'Đền' thành '사당'. | 응우옌 흐우 까인 사당 |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Đại Giác | Đại Giác 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đại) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Đại Giác | Đại Giác 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Đại Giác' \| Thực tế='Đại Giác 사찰' \| Chuẩn H1='다이각 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Chùa Thanh Lương | Thanh Lương 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Lương) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Chùa Thanh Lương | Thanh Lương 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Lương' \| Thực tế='Thanh Lương 사찰' \| Chuẩn H1='타인르엉 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | nằm tại khu vực Cù lao Phố, phường Trấn Biên, tỉnh Đồng Nai. | 동나이성 쩐비엔坊 꾸라오포 지역에 위치해 있습니다. | `mixed_script` | Trộn chữ Hán (坊) trực tiếp vào từ tiếng Hàn (쩐비엔坊) thay vì dịch/phiên âm thống nhất sang Hangul. | 쩐비엔 프엉 |
| `ko` | 🟡 MEDIUM | `headings[7]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh 사당 | `leftover_vi` | Sót từ tiếng Việt 'thờ' trước tên nhân vật khi dịch 'Đền' thành '사당'. | 응우옌 흐우 까인 사당 |
| `zh` | 🟡 MEDIUM | `blocks[12]` | Các yếu tố đá, gỗ và gốm được sử dụng trong kiến trúc và trang trí, trong đó phần tiền sảnh bằng đá xanh Bửu Long là một | 建筑和装饰中使用了石材、木材和陶瓷等元素，其中宝玉（Bửu Long）青石建造的前厅是该建筑的突出特点之一。匾额、对联、包栏及装饰细节系统也共同塑造了这座同奈河畔古庙的独特面貌。 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (建筑和装饰中使用了石材、木材和陶瓷等元素，其中宝玉（Bửu) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh庙 | `leftover_vi` | Sót từ tiếng Việt 'thờ' trước tên nhân vật khi dịch 'Đền' thành '庙'. | 阮有镜庙 |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Đại Giác | Đại Giác寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đại) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Đại Giác | Đại Giác寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Đại Giác' \| Thực tế='Đại Giác寺' \| Chuẩn H1='大觉寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[18]` | Chùa Thanh Lương | Thanh Lương寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Lương寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[18]` | Chùa Thanh Lương | Thanh Lương寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Lương' \| Thực tế='Thanh Lương寺' \| Chuẩn H1='清凉寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[4]` | Chùa Ông – Thất Phủ Cổ Miếu, dấu ấn cộng đồng người Hoa trên đất Cù lao Phố | 翁寺 – 七府古庙，华人社区在铺洲（Cù lao Phố）的印记 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phố）的印记) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `headings[7]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh庙 | `leftover_vi` | Sót từ tiếng Việt 'thờ' trước tên nhân vật khi dịch 'Đền' thành '庙'. | 阮有镜庙 |
| `ja` | 🔵 LOW | `title` | Chùa Ông - Thất Phủ Cổ Miếu - Đồng Nai \| Deep Culture | オング寺 - 七府古廟 - ドンナイ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Ông - Thất Phủ Cổ Miếu - Đồng Nai \| Deep Culture | 오공사 - 칠부고묘 - 동나이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
