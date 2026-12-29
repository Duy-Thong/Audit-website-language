# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-nai/chua-dai-phuoc`

- **Route:** `/van-hoa/dong-nai/chua-dai-phuoc`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-nai/chua-dai-phuoc
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-nai__chua-dai-phuoc.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/chua-dai-phuoc | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-nai/chua-dai-phuoc | 🟠 HIGH | 12 | 6 | 5 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-nai/chua-dai-phuoc | 🟡 MEDIUM | 7 | 0 | 6 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-nai/chua-dai-phuoc | 🟡 MEDIUM | 5 | 0 | 5 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/chua-dai-phuoc | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-nai/chua-dai-phuoc | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-nai/chua-dai-phuoc | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[5]` | qua tên gọi dân gian “chùa Ông Tám” | また「オンバット寺」という通称で仏教活動の場として親しまれ | `wrong_name` | Dịch sai tên dân gian 'Ông Tám' thành 'オンバット' (Ông Bát). | オンタム寺 |
| `ja` | 🟠 HIGH | `blocks[6]` | Câu chuyện phía sau tên gọi “chùa Ông Tám” | 「オンバット寺」という名称の背景にある物語 | `wrong_name` | Dịch sai tên dân gian 'Ông Tám' thành 'オンバット' (Ông Bát). | 「オンタム寺」という名称の背景にある物語 |
| `ja` | 🟠 HIGH | `blocks[8]` | quen gọi đây là chùa Ông Tám... từ đó tên gọi “Ông Tám” được dùng để gọi ngôi chùa. | この寺をオンバット寺と呼び慣れています... 「オンバット」という名称が寺を指すのに使われるようになりました。 | `wrong_name` | Dịch sai tên dân gian 'Ông Tám' thành 'オンバット' (Ông Bát). | オンタム寺 / 「オンタム」 |
| `ja` | 🟠 HIGH | `blocks[9]` | cái tên chùa Ông Tám vẫn được người dân sử dụng | オンバット寺という名称は正式名称と並行して人々に使われ続け | `wrong_name` | Dịch sai tên dân gian 'Ông Tám' thành 'オンバット' (Ông Bát). | オンタム寺 |
| `ja` | 🟠 HIGH | `description` | Chùa Đại Phước (chùa Ông Tám) ... phần mộ của quan Khâm sai đại thần Võ Quốc công | ダイフオック寺（オンバット寺）... 欽差大臣ヴォ・クアン公の墓所遺跡と深く結びついています。 | `wrong_name` | Dịch sai hai tên riêng: 'Ông Tám' bị dịch thành 'オンバット' (Ông Bát) và 'Võ Quốc công' bị dịch thành 'ヴォ・クアン公' (Võ Quang). | オンタム寺 / ヴォ・クオック公 |
| `ja` | 🟠 HIGH | `headings[3]` | Câu chuyện phía sau tên gọi “chùa Ông Tám” | 「オンバット寺」という名称の背景にある物語 | `wrong_name` | Dịch sai tên dân gian 'Ông Tám' thành 'オンバット' (Ông Bát - đọc âm Hán-Việt của số 8 'Bát' thay vì 'Tám'). | 「オンタム寺」という名称の背景にある物語 |
| `en` | 🟡 MEDIUM | `blocks[17]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh Temple | `leftover_vi` | Sót từ tiếng Việt 'thờ' trong tên địa danh tiếng Anh khi thay 'Đền' bằng 'Temple'. | Nguyễn Hữu Cảnh Temple |
| `en` | 🟡 MEDIUM | `headings[9]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh Temple | `leftover_vi` | Sót từ tiếng Việt 'thờ' trong tên địa danh tiếng Anh khi thay 'Đền' bằng 'Temple'. | Nguyễn Hữu Cảnh Temple |
| `es` | 🟡 MEDIUM | `blocks[19]` | Chùa Thanh Lương | Pagoda Thanh Lương | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Lương' \| Thực tế='Pagoda Thanh Lương' \| Chuẩn H1='Pagoda Thanh Luong' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Hoàng Ân Cổ Tự | Hoàng Ân Cổ Tự | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cổ, Tự) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Chùa Đại Giác | Đại Giác寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đại) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Chùa Đại Giác | Đại Giác寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Đại Giác' \| Thực tế='Đại Giác寺' \| Chuẩn H1='ダイギアック寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh祠 | `leftover_vi` | Sót từ tiếng Việt 'thờ' trước tên nhân vật khi dịch 'Đền' thành '祠'. | グエン・フー・カイン祠 |
| `ja` | 🟡 MEDIUM | `headings[9]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh祠 | `leftover_vi` | Sót từ tiếng Việt 'thờ' trước tên nhân vật khi dịch 'Đền' thành '祠'. | グエン・フー・カイン祠 |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Hoàng Ân Cổ Tự | Hoàng Ân Cổ Tự | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cổ, Tự) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Đại Giác | Đại Giác 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đại) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Đại Giác | Đại Giác 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Đại Giác' \| Thực tế='Đại Giác 사찰' \| Chuẩn H1='다이각 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh 사당 | `leftover_vi` | Sót từ tiếng Việt 'thờ' trước tên nhân vật khi dịch 'Đền' thành '사당'. | 응우옌 흐우 까인 사당 |
| `ko` | 🟡 MEDIUM | `blocks[7]` | Chùa Đại Phước được khai sơn vào năm 1930 bởi cố Hòa thượng Thích Thiện Trạch, theo thông tin được công bố trên trang Ph | 다이프억 사원은 동나이 불교 페이지에 공개된 정보에 따르면, 고(故) 틱티엔짝 스님이 1930년에 개산하였습니다. 다이프억이라는 이름은 비엔호아에 이 사원이 형성된 땅과 과정과도 연결되어 있습니다. | `hanzi_in_ko` | Lẫn chữ Hán (故) trong văn bản tiếng Hàn. | Chuyển chữ Hán (故) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `headings[9]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh 사당 | `leftover_vi` | Sót từ tiếng Việt 'thờ' trước tên nhân vật khi dịch 'Đền' thành '사당'. | 응우옌 흐우 까인 사당 |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Hoàng Ân Cổ Tự | Hoàng Ân Cổ Tự | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cổ, Tự) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Chùa Đại Giác | Đại Giác寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đại) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Chùa Đại Giác | Đại Giác寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Đại Giác' \| Thực tế='Đại Giác寺' \| Chuẩn H1='大觉寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh庙 | `leftover_vi` | Sót từ tiếng Việt 'thờ' trước tên nhân vật khi dịch 'Đền' thành '庙'. | 阮有镜庙 |
| `zh` | 🟡 MEDIUM | `headings[9]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh庙 | `leftover_vi` | Sót từ tiếng Việt 'thờ' trước tên nhân vật khi dịch 'Đền' thành '庙'. | 阮有镜庙 |
| `ja` | 🔵 LOW | `title` | Chùa Đại Phước - Đồng Nai \| Deep Culture | ダイフオック寺 - ドンナイ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Đại Phước - Đồng Nai \| Deep Culture | 다이프억 사원 - 동나이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
