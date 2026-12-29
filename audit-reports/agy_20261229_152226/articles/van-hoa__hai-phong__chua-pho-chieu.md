# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hai-phong/chua-pho-chieu`

- **Route:** `/van-hoa/hai-phong/chua-pho-chieu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hai-phong/chua-pho-chieu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hai-phong__chua-pho-chieu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/chua-pho-chieu | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hai-phong/chua-pho-chieu | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hai-phong/chua-pho-chieu | 🟠 HIGH | 6 | 1 | 4 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hai-phong/chua-pho-chieu | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/chua-pho-chieu | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hai-phong/chua-pho-chieu | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hai-phong/chua-pho-chieu | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `blocks[10]` | Chính điện được thiết kế theo kiểu chữ Công với năm gian tiền đường, ba gian ống muống và ba gian hậu cung. | The main hall is designed in the shape of the character Công, with five front halls, three tube houses, and three rear | `mistranslation` | Dịch sai thuật ngữ kiến trúc chùa "ba gian ống muống" thành "three tube houses" (ba nhà ống). | with five front bays, three connecting corridor bays (ống muống), and three rear sanctuary bays. |
| `ko` | 🟠 HIGH | `blocks[11]` | khuôn viên còn có một công trình mô phỏng Chùa Một Cột giữa hồ sen | 경내에는 연못 가운데 일주문을 모방한 구조물이 있으며 | `mistranslation` | Dịch sai "Chùa Một Cột" (일주사) thành "일주문" (cổng Nhất Trụ Môn ở chùa Hàn Quốc). | 연못 가운데 일주사(한 기둥 사원)를 모방한 구조물이 있으며 |
| `zh` | 🟠 HIGH | `blocks[10]` | nổi bật trên mái là một nậm rượu lớn cùng năm bầu rượu nhỏ ở mỗi bên đầu hồi | 屋顶上突出的是一个大酒壶，两侧山墙各有一个小酒壶 | `number_mismatch` | Sai số lượng: bản Việt ghi "năm bầu rượu nhỏ" (5 bầu), bản Trung dịch thành "一个小酒壶" (1 bầu). | 两侧山墙各有五个小酒壶 |
| `en` | 🟡 MEDIUM | `blocks[18]` | Đình Hàng Kênh | Hàng Kênh Communal House | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đình Hàng Kênh' \| Thực tế='Hàng Kênh Communal House' \| Chuẩn H1='Hang Kenh Communal House' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `en` | 🟡 MEDIUM | `blocks[19]` | Chùa Nam Hải | Nam Hải Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Nam Hải' \| Thực tế='Nam Hải Pagoda' \| Chuẩn H1='Nam Hai Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `headings[3], blocks[6]` | Từ Tam Giáo đường đến địa chỉ đỏ kháng chiến | 三教堂から抵抗戦争の赤い地址へ | `unnatural_loanword` | Dùng từ tiếng Trung "地址" (địa chỉ) không tự nhiên trong tiếng Nhật. | 三教堂から抗戦の革命史跡へ |
| `ja` | 🟡 MEDIUM | `headings[8..10], blocks[17..19]` | Chùa Dư Hàng / Đình Hàng Kênh / Chùa Nam Hải | Dư Hàng寺 / Hàng Kênh亭 / Nam Hải寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán (寺, 亭). | ズーハン寺 / ハンケン亭 / ナムハイ寺 |
| `ko` | 🟡 MEDIUM | `blocks[10]` | ba gian ống muống và ba gian hậu cung. | 통무옹 3칸, 후궁 3칸으로 이루어져 있다. | `untranslated_term` | Phiên âm sai lệch và không dịch nghĩa "ống muống" thành "통무옹" (không có nghĩa trong tiếng Hàn). | 연결 회랑 3칸, 후궁 3칸으로 이루어져 있다. |
| `ko` | 🟡 MEDIUM | `blocks[10]` | Điểm nhấn thu hút du khách khi đến Chùa Phổ Chiếu là sự kết hợp giữa nét truyền thống và những sáng tạo kiến trúc riêng | 포찌에우 사원을 찾는 방문객들을 끄는 점은 전통과 독특한 건축적 창의성의 결합이다. 전당은 정교하게 지어졌으며, 지붕 위에는 큰 술병과 양쪽 박공 끝에 각각 다섯 개의 작은 술병이 있어 불교, 유교, 도교 세 종교의 | `hanzi_in_ko` | Lẫn chữ Hán (工) trong văn bản tiếng Hàn. | Chuyển chữ Hán (工) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | tọa lạc tại phường Lê Chân, thành phố Hải Phòng. | 하이퐁시 레쩐坊에 위치해 있다. | `mixed_script` | Trộn chữ Hán (坊) vào giữa câu tiếng Hàn. | 하이퐁시 레쩐구에 위치해 있다. |
| `ko` | 🟡 MEDIUM | `headings[8..10], blocks[17..19]` | Chùa Dư Hàng / Đình Hàng Kênh / Chùa Nam Hải | Dư Hàng 사찰 / Hàng Kênh 정자 / Nam Hải 사찰 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với Hangul. | 즈항 사원 / 항껜 정자 / 남하이 사원 |
| `zh` | 🟡 MEDIUM | `headings[8..10], blocks[17..19]` | Chùa Dư Hàng / Đình Hàng Kênh / Chùa Nam Hải | Dư Hàng寺 / Hàng Kênh古亭 / Nam Hải寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán. | 余杭寺 / 行渠古亭 / 南海寺 |
| `ko` | 🔵 LOW | `title` | Chùa Phổ Chiếu - Hải Phòng \| Deep Culture | 포찌에우 사원 - 하이퐁 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
