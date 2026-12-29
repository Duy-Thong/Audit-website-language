# Báo cáo Quét Lọc Cứng Toàn Bộ 668 Bài Viết (Giai đoạn 3a)

- **Phạm vi:** `668` bài viết (`data/articles/by-slug/*.json`) × `7` ngôn ngữ (`en`, `ja`, `ko`, `zh`, `fr`, `de`, `es`)
- **Phương pháp:** Kiểm tra đối chiếu trực tiếp cấu trúc trang, metadata (`title`, `description`, `h1`) và các đoạn nội dung tiếng Việt (`>= 35` ký tự có từ khóa tiếng Việt, loại trừ tên riêng ngắn/địa danh lân cận).

## 1. Tổng hợp số lượng bài viết có lỗi cứng

| Nhóm lỗi | Số bài viết | Mức độ | Mô tả |
|---|---:|---|---|
| **1. Thiếu trang dịch / Redirect về `/van-hoa`** | **1** | 🔴 CRITICAL | Trang ngoại ngữ bị redirect `307` về danh mục, mất toàn bộ bài viết (`0` blocks) |
| **2. Chưa dịch nội dung bài viết (toàn bộ hoặc >= 5 đoạn)** | **72** | 🔴 CRITICAL | Nhiều bài vẫn giữ nguyên văn tiếng Việt (đặc biệt `fr`, `de`, `es` và 7 bài `/ke-chuyen`) |
| **3. Đã dịch thân bài nhưng sót `h1` / `title` / `description`** | **78** | 🔴 CRITICAL | Tiêu đề `h1` hoặc mô tả SEO vẫn còn nguyên tiếng Việt |
| **4. Sót 1–4 đoạn nội dung tiếng Việt trong bài** | **51** | 🟠 HIGH | Phần lớn bài đã dịch nhưng còn sót 1–4 đoạn tiếng Việt |

### Phân bố lỗi nặng (Nhóm 1 + 2 + 3) theo từng ngôn ngữ

| Ngôn ngữ | Thiếu trang (`307`/`0` blocks) | Chưa dịch thân bài | Chỉ sót `h1`/`title`/`desc` |
|---|---:|---:|---:|
| `en` | 1 | 7 | 69 |
| `ja` | 1 | 8 | 69 |
| `ko` | 1 | 9 | 68 |
| `zh` | 1 | 8 | 69 |
| `fr` | 1 | 70 | 48 |
| `de` | 1 | 71 | 46 |
| `es` | 1 | 70 | 46 |

## 2. Chi tiết Nhóm 1 — Thiếu trang dịch / Redirect (`CRITICAL`)

| Route | Tiêu đề gốc (`vi`) | Ngôn ngữ bị lỗi |
|---|---|---|
| `/van-hoa/dan-ca-quan-ho-bac-ninh-tieng-hat-giao-duyen-lam-nen-hon-cot-kinh-bac` | Dân ca Quan họ Bắc Ninh - Tiếng hát giao duyên làm nên hồn cốt Kinh Bắc - Bắc Ninh \| Deep Culture | `en`, `ja`, `ko`, `zh`, `fr`, `de`, `es` |

## 3. Chi tiết Nhóm 2 — Bài viết chưa dịch nội dung (72 bài, `CRITICAL`)

| # | Route | Tiêu đề gốc (`vi`) | Ngôn ngữ & số đoạn chưa dịch |
|---:|---|---|---|
| 1 | `/ke-chuyen/bai-viet/di-le-dau-nam-net-dep-tam-linh-trong-doi-song-nguoi-viet` | Đi lễ đầu năm: Nét đẹp tâm linh trong đời sống người Việt \| Deep Culture | `en` (15/15 đoạn), `ja` (15/15 đoạn), `ko` (15/15 đoạn), `zh` (15/15 đoạn), `fr` (15/15 đoạn), `de` (15/15 đoạn), `es` (15/15 đoạn) |
| 2 | `/ke-chuyen/bai-viet/mua-nao-thuc-nay-nep-an-thuan-theo-nhip-dat-troi` | Mùa nào thức nấy: Nếp ăn thuận theo nhịp đất trời \| Deep Culture | `en` (23/23 đoạn), `ja` (23/23 đoạn), `ko` (23/23 đoạn), `zh` (23/23 đoạn), `fr` (23/23 đoạn), `de` (23/23 đoạn), `es` (23/23 đoạn) |
| 3 | `/ke-chuyen/bai-viet/phong-tuc-cuoi-hoi-cua-nguoi-viet` | Phong tục cưới hỏi của người Việt \| Deep Culture | `en` (29/29 đoạn), `ja` (29/29 đoạn), `ko` (29/29 đoạn), `zh` (29/29 đoạn), `fr` (29/29 đoạn), `de` (29/29 đoạn), `es` (29/29 đoạn) |
| 4 | `/ke-chuyen/bai-viet/phong-tuc-dot-vang-ma-trong-doi-song-van-hoa-viet-nam` | Phong tục đốt vàng mã trong đời sống văn hóa Việt Nam \| Deep Culture | `en` (21/21 đoạn), `ja` (21/21 đoạn), `ko` (21/21 đoạn), `zh` (21/21 đoạn), `fr` (21/21 đoạn), `de` (21/21 đoạn), `es` (21/21 đoạn) |
| 5 | `/ke-chuyen/bai-viet/quan-niem-ve-an-cu-lac-nghiep` | Quan niệm về “An cư lạc nghiệp” \| Deep Culture | `en` (22/22 đoạn), `ja` (22/22 đoạn), `ko` (22/22 đoạn), `zh` (22/22 đoạn), `fr` (22/22 đoạn), `de` (22/22 đoạn), `es` (22/22 đoạn) |
| 6 | `/ke-chuyen/bai-viet/tu-mai-dinh-den-tinh-lang-o-mien-que-bac-bo` | Từ mái đình đến tình làng ở miền quê Bắc Bộ \| Deep Culture | `en` (18/18 đoạn), `ja` (18/18 đoạn), `ko` (18/18 đoạn), `zh` (18/18 đoạn), `fr` (18/18 đoạn), `de` (18/18 đoạn), `es` (18/18 đoạn) |
| 7 | `/ke-chuyen/bai-viet/van-hoa-viet-nam-di-len-tu-nen-nong-nghiep-lua-nuoc-ngan-doi` | Văn hóa Việt Nam - Đi lên từ nền nông nghiệp lúa nước ngàn đời \| Deep Culture | `en` (33/33 đoạn), `ja` (33/33 đoạn), `ko` (33/33 đoạn), `zh` (33/33 đoạn), `fr` (33/33 đoạn), `de` (33/33 đoạn), `es` (33/33 đoạn) |
| 8 | `/van-hoa/5-diem-den-mua-thu-de-kham-pha-ban-sac-van-hoa-viet-nam` | 5 điểm đến mùa thu để khám phá bản sắc văn hóa Việt Nam - Toàn quốc \| Deep Cultu | `fr` (13/13 đoạn), `de` (13/13 đoạn), `es` (13/13 đoạn) |
| 9 | `/van-hoa/72-nam-ngay-bac-ho-ve-phu-chu-tich-gin-giu-di-san-cua-nguoi` | 72 năm ngày Bác Hồ về Phủ Chủ tịch: Gìn giữ di sản của Người - Toàn quốc \| Deep  | `fr` (25/25 đoạn), `de` (25/25 đoạn), `es` (25/25 đoạn) |
| 10 | `/van-hoa/bac-dien-va-nhung-trang-sach-cu-tren-pho-hoang-hoa-tham` | Bác Điền và những trang sách cũ trên phố Hoàng Hoa Thám - Toàn quốc \| Deep Cultu | `fr` (16/16 đoạn), `de` (16/16 đoạn), `es` (16/16 đoạn) |
| 11 | `/van-hoa/banh-da-cua-hai-phong-sac-do-dam-da-cua-dat-cang` | Bánh đa cua Hải Phòng – sắc đỏ đậm đà của đất Cảng - Hải Phòng \| Deep Culture | `fr` (14/14 đoạn), `de` (14/14 đoạn), `es` (14/14 đoạn) |
| 12 | `/van-hoa/banh-dau-xanh-hai-duong-vi-ngot-xu-dong-ben-chen-tra` | Bánh đậu xanh Hải Dương – vị ngọt xứ Đông bên chén trà - Hải Phòng \| Deep Cultur | `fr` (13/13 đoạn), `de` (13/13 đoạn), `es` (13/13 đoạn) |
| 13 | `/van-hoa/bun-bo-hue-tinh-hoa-am-thuc-dat-co-do` | Bún bò Huế - Tinh hoa ẩm thực đất cố đô - Huế \| Deep Culture | `fr` (17/17 đoạn), `de` (17/17 đoạn), `es` (17/17 đoạn) |
| 14 | `/van-hoa/bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den` | Bún Đỏ Buôn Ma Thuột - Sắc Ấm Của Phố Núi Lúc Lên Đèn - Đắk Lắk \| Deep Culture | `fr` (27/27 đoạn), `de` (27/27 đoạn), `es` (27/27 đoạn) |
| 15 | `/van-hoa/cao-bang/banh-cuon-canh-cao-bang-huong-vi-am-nong-cua-mien-non-nuoc` | BÁNH CUỐN CANH CAO BẰNG - HƯƠNG VỊ ẤM NỒNG CỦA MIỀN NON NƯỚC - Cao Bằng \| Deep C | `fr` (20/20 đoạn), `de` (20/20 đoạn), `es` (20/20 đoạn) |
| 16 | `/van-hoa/cha-muc-ha-long-tieng-chay-gia-nen-huong-vi-vung-bien-quang-ninh` | Chả mực Hạ Long – tiếng chày giã nên hương vị vùng biển Quảng Ninh - Quảng Ninh  | `fr` (18/18 đoạn), `de` (18/18 đoạn), `es` (18/18 đoạn) |
| 17 | `/van-hoa/com-me-tri-sac-xanh-thanh-tao-giua-long-thu-do` | Cốm Mễ Trì - Sắc xanh thanh tao giữa lòng thủ đô - Hà Nội \| Deep Culture | `fr` (19/19 đoạn), `de` (19/19 đoạn), `es` (19/19 đoạn) |
| 18 | `/van-hoa/com-tu-le-yen-bai-huong-nep-non-duoi-chan-deo-khau-pha` | Cốm Tú Lệ Yên Bái - Hương Nếp Non Dưới Chân Đèo Khau Phạ - Lào Cai \| Deep Cultur | `fr` (23/23 đoạn), `de` (23/23 đoạn), `es` (23/23 đoạn) |
| 19 | `/van-hoa/da-nang/nguoiii-co-tu-nhung-dau-an-van-hoa-giua-dai-ngan-truong-son` | Người Cơ Tu - Dấu ấn văn hóa giữa đại ngàn Trường Sơn - Đà Nẵng \| Deep Culture | `fr` (30/30 đoạn), `de` (30/30 đoạn), `es` (30/30 đoạn) |
| 20 | `/van-hoa/dan-ca-vi-giam-nghe-tinh-net-duyen-trong-loi-hat-dan-gian` | Dân ca ví, giặm Nghệ Tĩnh: Nét duyên trong lời hát dân gian - Hà Tĩnh, Nghệ An \| | `fr` (20/20 đoạn), `de` (20/20 đoạn), `es` (20/20 đoạn) |
| 21 | `/van-hoa/dan-toc-chut-gin-giu-ban-sac-van-hoa-giua-dai-ngan-truong-son` | Dân tộc Chứt - gìn giữ bản sắc văn hóa giữa đại ngàn Trường Sơn - Hà Tĩnh, Quảng | `fr` (40/41 đoạn), `de` (40/41 đoạn), `es` (40/41 đoạn) |
| 22 | `/van-hoa/dieu-xoe-duoi-mua-ban-trang-net-duyen-ben-bi-cua-nguoi-thai` | Điệu xòe dưới mùa ban trắng - Nét duyên bền bỉ của người Thái - Toàn quốc \| Deep | `ja` (33/33 đoạn), `ko` (33/33 đoạn), `zh` (33/33 đoạn) |
| 23 | `/van-hoa/duc-dong-van-diem-tinh-hoa-nghe-co-900-nam-dat-thanh-nam` | Đúc đồng Vạn Điểm - tinh hoa nghề cổ 900 năm đất Thành Nam - Ninh Bình \| Deep Cu | `fr` (17/17 đoạn), `de` (17/17 đoạn), `es` (17/17 đoạn) |
| 24 | `/van-hoa/gap-go-ba-mien-huong-vi-trong-hanh-trinh-kham-pha-van-hoa-am-thuc-ninh-binh` | Gặp gỡ ba miền hương vị trong hành trình khám phá văn hoá ẩm thực Ninh Bình - Ni | `fr` (14/14 đoạn), `de` (14/14 đoạn), `es` (14/14 đoạn) |
| 25 | `/van-hoa/gio-to-hung-vuong-huong-ve-coi-nguon-dan-toc-viet-nam` | Giỗ Tổ Hùng Vương - Hướng về cội nguồn dân tộc Việt Nam - Phú Thọ \| Deep Culture | `fr` (21/21 đoạn), `de` (21/21 đoạn), `es` (21/21 đoạn) |
| 26 | `/van-hoa/giu-lua-lang-nghe-duc-dong-long-thuong` | Giữ lửa làng nghề đúc đồng Lộng Thượng - Hưng Yên \| Deep Culture | `fr` (16/16 đoạn), `de` (16/16 đoạn), `es` (16/16 đoạn) |
| 27 | `/van-hoa/go-my-nghe-dong-ky-tinh-hoa-cham-khac-tu-vung-que-kinh-bac` | Gỗ mỹ nghệ Đồng Kỵ - tinh hoa chạm khắc từ vùng quê Kinh Bắc - Bắc Ninh \| Deep C | `fr` (18/18 đoạn), `de` (18/18 đoạn), `es` (18/18 đoạn) |
| 28 | `/van-hoa/ha-noi-tp-hcm-vao-top-50-thanh-pho-tot-nhat-nam-2026` | Hà Nội, TP.HCM vào top 50 thành phố tốt nhất năm 2026 - Toàn quốc \| Deep Culture | `fr` (16/16 đoạn), `de` (16/16 đoạn), `es` (16/16 đoạn) |
| 29 | `/van-hoa/hat-gheo-phu-tho-loi-giao-duyen-tu-tuc-nuoc-nghia` | Hát ghẹo Phú Thọ: Lối giao duyên từ tục nước nghĩa - Phú Thọ \| Deep Culture | `ko` (20/20 đoạn), `fr` (20/20 đoạn), `de` (20/20 đoạn), `es` (20/20 đoạn) |
| 30 | `/van-hoa/hoi-giong-phu-dong-kich-truong-dan-gian-ben-bo-song-duong` | Hội Gióng Phù Đổng - Kịch trường dân gian bên bờ sông Đuống - Hà Nội \| Deep Cult | `fr` (16/16 đoạn), `de` (16/16 đoạn), `es` (16/16 đoạn) |
| 31 | `/van-hoa/hoi-khan-hoa-mau-don-chua-phat-tich-nep-xuan-thanh-nha-vung-kinh-bac` | Hội Khán hoa mẫu đơn chùa Phật Tích-nếp xuân thanh nhã vùng Kinh Bắc - Bắc Ninh  | `fr` (17/17 đoạn), `de` (17/17 đoạn), `es` (17/17 đoạn) |
| 32 | `/van-hoa/hoi-lim-am-vang-cau-hat-quan-ho-giua-mien-kinh-bac` | Lễ hội Đền Hai Bà Trưng - Giữ hào khí nữ anh hùng đất Việt - Hà Nội \| Deep Cultu | `fr` (16/16 đoạn), `de` (16/16 đoạn), `es` (16/16 đoạn) |
| 33 | `/van-hoa/hoi-lim-am-vang-cau-hat-quan-ho-giua-vung-kinh-bac` | Hội Lim - Âm vang câu hát Quan họ giữa vùng Kinh Bắc - Bắc Ninh \| Deep Culture | `fr` (22/22 đoạn), `de` (22/22 đoạn), `es` (22/22 đoạn) |
| 34 | `/van-hoa/lang-lua-van-phuc-net-dep-nghe-det-truyen-thong-giua-long-ha-noi` | Làng lụa Vạn Phúc - nét đẹp nghề dệt truyền thống giữa lòng Hà Nội - Hà Nội \| De | `fr` (16/16 đoạn), `de` (16/16 đoạn), `es` (16/16 đoạn) |
| 35 | `/van-hoa/lang-nghe-bat-trang` | Nghề gốm Bát Tràng - Hà Nội \| Deep Culture | `fr` (19/19 đoạn), `de` (19/19 đoạn), `es` (19/19 đoạn) |
| 36 | `/van-hoa/lang-nghe-cham-khac-bac-dong-xam` | Nghề chạm khắc bạc Đồng Xâm - Hưng Yên \| Deep Culture | `fr` (18/18 đoạn), `de` (18/18 đoạn), `es` (18/18 đoạn) |
| 37 | `/van-hoa/lang-nghe-det-chieu-coi-nga-son-net-son-van-hoa-xu-thanh` | Nghề dệt chiếu cói Nga Sơn: nét son văn hóa xứ Thanh - Thanh Hóa \| Deep Culture | `fr` (18/18 đoạn), `de` (18/18 đoạn), `es` (18/18 đoạn) |
| 38 | `/van-hoa/lang-son/ssac-cham-noi-bien-vien-nguoc-dong-kham-pha-dan-toc-nung` | Sắc chàm nơi biên viễn - Ngược dòng khám phá vẻ đẹp dân tộc Nùng - Lạng Sơn \| De | `fr` (23/23 đoạn), `de` (23/23 đoạn), `es` (23/23 đoạn) |
| 39 | `/van-hoa/le-don-tieng-sam-dau-nam-cua-dan-toc-o-du-tap-quan-dac-trung-noi-thuong-nguon-xu-nghe` | Lễ đón tiếng sấm đầu năm của dân tộc Ơ Đu - Tập quán đặc trưng nơi thượng nguồn  | `fr` (19/19 đoạn), `de` (19/19 đoạn), `es` (19/19 đoạn) |
| 40 | `/van-hoa/le-hoi-choi-trau-do-son-bieu-tuong-tinh-than-thuong-vo-cua-nguoi-dan-hai-phong` | Lễ hội chọi trâu Đồ Sơn - biểu tượng tinh thần thượng võ của người dân Hải Phòng | `fr` (14/14 đoạn), `de` (14/14 đoạn), `es` (14/14 đoạn) |
| 41 | `/van-hoa/le-hoi-chu-dong-tu-tien-dung-dau-an-van-hoa-doi-bo-song-hong` | Lễ hội Chử Đồng Tử - Tiên Dung: Dấu ấn văn hóa đôi bờ sông Hồng - Hưng Yên \| Dee | `fr` (20/20 đoạn), `de` (20/20 đoạn), `es` (20/20 đoạn) |
| 42 | `/van-hoa/le-hoi-chua-keo-net-van-hoa-nghin-nam-tren-dat-vu-tien` | Lễ hội Chùa Keo-nét văn hóa nghìn năm trên đất Vũ Tiên - Hưng Yên \| Deep Culture | `fr` (17/17 đoạn), `de` (17/17 đoạn), `es` (17/17 đoạn) |
| 43 | `/van-hoa/le-hoi-co-loa-dau-an-lich-su-va-tin-nguong-tren-dat-kinh-do-au-lac` | Lễ hội Cổ Loa-dấu ấn lịch sử và tín ngưỡng trên đất Kinh đô Âu Lạc - Hà Nội \| De | `fr` (19/19 đoạn), `de` (19/19 đoạn), `es` (19/19 đoạn) |
| 44 | `/van-hoa/le-hoi-da-cau-cuop-phet-ban-gian-net-dep-thuong-vo-xu-doai` | Lễ hội Đả cầu, cướp phết Bàn Giản - Nét đẹp thượng võ xứ Đoài - Phú Thọ \| Deep C | `fr` (15/15 đoạn), `de` (15/15 đoạn), `es` (15/15 đoạn) |
| 45 | `/van-hoa/le-hoi-den-suoi-mo-khuc-tri-an-vi-thanh-mau-mo-mach-nguon-song` | Lễ hội đền Suối Mỡ-khúc tri ân vị thánh mẫu mở mạch nguồn sống - Bắc Ninh \| Deep | `fr` (15/15 đoạn), `de` (15/15 đoạn), `es` (15/15 đoạn) |
| 46 | `/van-hoa/le-hoi-den-tho-le-hoan-dau-an-tien-le-tren-dat-xuan-lap` | Lễ hội đền thờ Lê Hoàn - dấu ấn tiền lê trên đất Xuân Lập - Thanh Hóa \| Deep Cul | `fr` (16/16 đoạn), `de` (16/16 đoạn), `es` (16/16 đoạn) |
| 47 | `/van-hoa/le-hoi-den-tien-la-hon-thieng-nu-tuong-vung-dong-bac-bo` | Lễ hội đền Tiên La-hồn thiêng nữ tướng vùng Đông Bắc Bộ - Hưng Yên \| Deep Cultur | `fr` (18/18 đoạn), `de` (18/18 đoạn), `es` (18/18 đoạn) |
| 48 | `/van-hoa/le-hoi-ok-om-bok-va-duong-dua-ghe-ngo-cua-nguoi-khmer-nam-bo-khi-ca-dong-song-ho-reo` | Lễ hội Ok Om Bok và đường đua ghe Ngo của người Khmer Nam Bộ - Khi cả dòng sông  | `fr` (17/17 đoạn), `de` (17/17 đoạn), `es` (17/17 đoạn) |
| 49 | `/van-hoa/le-hoi-ruong-bac-thang-mien-doi-ban-sac-van-hoa-muong-trong-ngay-hoi-com-moi` | Lễ hội Ruộng bậc thang Miền Đồi - Bản sắc văn hóa Mường trong ngày hội cơm mới - | `fr` (20/20 đoạn), `de` (20/20 đoạn), `es` (20/20 đoạn) |
| 50 | `/van-hoa/le-hoi-song-son-ba-doi-dau-an-tin-nguong-va-lich-su-xu-thanh` | Lễ hội Sòng Sơn - Ba Dội: dấu ấn tín ngường và lịch sử xứ Thanh - Thanh Hóa \| De | `fr` (17/17 đoạn), `de` (17/17 đoạn), `es` (17/17 đoạn) |
| 51 | `/van-hoa/lua-tan-chau-sac-den-ong-muot-tu-trai-mac-nua` | Lụa Tân Châu - sắc đen óng mượt từ trái Mặc Nưa - An Giang \| Deep Culture | `fr` (17/17 đoạn), `de` (17/17 đoạn), `es` (17/17 đoạn) |
| 52 | `/van-hoa/lung-ta-le-hoi-goi-dau-tien-nam-cu-cua-nguoi-thai-trang-o-quynh-nhai-son-la` | Lúng Ta - Lễ hội gội đầu tiễn năm cũ của người Thái Trắng ở Quỳnh Nhai, Sơn La - | `fr` (18/18 đoạn), `de` (18/18 đoạn), `es` (18/18 đoạn) |
| 53 | `/van-hoa/may-tre-dan-phu-vinh-tinh-hoa-ban-tay-lua-vung-xu-doai` | Mây tre đan Phú Vinh - tinh hoa bàn tay lụa vùng xứ Đoài - Hà Nội \| Deep Culture | `fr` (14/14 đoạn), `de` (14/14 đoạn), `es` (14/14 đoạn) |
| 54 | `/van-hoa/mi-quang-hon-dat-xu-quang-tren-soi-mi-gao` | Mì Quảng - Hồn đất xứ Quảng trên sợi mì gạo - Đà Nẵng \| Deep Culture | `fr` (16/16 đoạn), `de` (16/16 đoạn), `es` (16/16 đoạn) |
| 55 | `/van-hoa/nem-chua-thanh-hoa-vi-chua-cay-goi-trong-la-xanh` | Nem chua Thanh Hóa – vị chua cay gói trong lá xanh - Thanh Hóa \| Deep Culture | `fr` (17/17 đoạn), `de` (17/17 đoạn), `es` (17/17 đoạn) |
| 56 | `/van-hoa/ngay-van-hoa-viet-nam-tu-ngay-hoi-den-nep-song-dep` | Ngày Văn hóa Việt Nam: Từ ngày hội đến nếp sống đẹp - Toàn quốc \| Deep Culture | `fr` (18/18 đoạn), `de` (18/18 đoạn), `es` (18/18 đoạn) |
| 57 | `/van-hoa/nghe-dan-do-thu-sy-net-tinh-xao-tu-nhung-nan-tre-vung-dong-bang` | Nghề đan đó Thủ Sỹ - Nét tinh xảo từ những nan tre vùng đồng Bằng - Hưng Yên \| D | `fr` (19/19 đoạn), `de` (19/19 đoạn), `es` (19/19 đoạn) |
| 58 | `/van-hoa/non-la-lang-chuong-net-duyen-tu-nghe-thu-cong-truyen-thong` | Nón lá làng Chuông - nét duyên từ nghề thủ công truyền thống - Hà Nội \| Deep Cul | `fr` (20/20 đoạn), `de` (20/20 đoạn), `es` (20/20 đoạn) |
| 59 | `/van-hoa/ram-banh-muot-ha-tinh-gion-va-mem-trong-mot-mieng-que` | Ram bánh mướt Hà Tĩnh – giòn và mềm trong một miếng quê - Hà Tĩnh \| Deep Culture | `fr` (18/18 đoạn), `de` (18/18 đoạn), `es` (18/18 đoạn) |
| 60 | `/van-hoa/sac-mau-kho-mu-ban-hoa-ca-noi-bien-cuong-tay-bac` | Sắc màu Khơ Mú - Bản hòa ca nơi biên cương Tây Bắc - Toàn quốc \| Deep Culture | `de` (29/29 đoạn) |
| 61 | `/van-hoa/sac-mau-van-hoa-khmer-nhip-trong-chhay-dam-ben-dong-cuu-long` | Sắc màu văn hóa Khmer – Nhịp trống Chhay-dăm bên dòng Cửu Long - Toàn quốc \| Dee | `fr` (34/34 đoạn), `de` (34/34 đoạn), `es` (34/34 đoạn) |
| 62 | `/van-hoa/tay-ninh/chua-quan-am` | Chùa Quan Âm - Tây Ninh \| Deep Culture | `fr` (7/7 đoạn), `de` (7/7 đoạn), `es` (7/7 đoạn) |
| 63 | `/van-hoa/theo-dau-nghe-ve-tranh-truyen-than-giua-long-ha-noi` | Theo dấu nghề vẽ tranh truyền thần giữa lòng Hà Nội - Toàn quốc \| Deep Culture | `fr` (19/19 đoạn), `de` (19/19 đoạn), `es` (19/19 đoạn) |
| 64 | `/van-hoa/thit-chua-thanh-son-phu-tho-dau-an-am-thuc-cua-nguoi-muong` | THỊT CHUA THANH SƠN PHÚ THỌ - DẤU ẤN ẨM THỰC CỦA NGƯỜI MƯỜNG - Phú Thọ \| Deep Cu | `fr` (29/30 đoạn), `de` (29/30 đoạn), `es` (29/30 đoạn) |
| 65 | `/van-hoa/tho-cam-hoa-tien-sac-mau-dai-ngan-trong-tung-soi-chi-cua-dong-bao-dan-toc-thai-xu-nghe` | Thổ cẩm Hoa Tiến - Sắc màu đại ngàn trong từng sợi chỉ của đồng bào dân tộc Thái | `fr` (18/18 đoạn), `de` (18/18 đoạn), `es` (18/18 đoạn) |
| 66 | `/van-hoa/thom-lung-vit-quay-xu-lang-mon-ngon-gay-thuong-nho` | Thơm lừng vịt quay xứ Lạng - món ngon gây thương nhớ - Lạng Sơn \| Deep Culture | `fr` (9/9 đoạn), `de` (9/9 đoạn), `es` (9/9 đoạn) |
| 67 | `/van-hoa/trang-an-trong-danh-sach-100-di-san-dia-chat-cua-iugs` | Tràng An trong danh sách 100 di sản địa chất của IUGS - Ninh Bình \| Deep Culture | `fr` (16/17 đoạn), `de` (16/17 đoạn), `es` (16/17 đoạn) |
| 68 | `/van-hoa/tranh-dong-ho-sac-mau-dan-gian-tu-lang-que-kinh-bac` | Tranh Đông Hồ - sắc màu dân gian từ làng quê Kinh Bắc - Bắc Ninh \| Deep Culture | `fr` (19/19 đoạn), `de` (19/19 đoạn), `es` (19/19 đoạn) |
| 69 | `/van-hoa/truyen-thong-va-hien-dai-trong-doi-song-van-hoa-viet-nam` | Truyền thống và hiện đại trong đời sống văn hóa Việt Nam - Toàn quốc \| Deep Cult | `fr` (24/24 đoạn), `de` (24/24 đoạn), `es` (24/24 đoạn) |
| 70 | `/van-hoa/van-hoa-dan-toc-mong-sac-mau-ban-sac-giua-dai-ngan` | Văn hóa dân tộc Mông: Sắc màu bản sắc giữa đại ngàn - Toàn quốc \| Deep Culture | `fr` (38/38 đoạn), `de` (38/38 đoạn), `es` (38/38 đoạn) |
| 71 | `/van-hoa/viet-nam-dat-muc-tieu-them-it-nhat-5-di-san-the-gioi-truoc-nam-2030` | Việt Nam đặt mục tiêu thêm ít nhất 5 di sản thế giới trước năm 2030 - Toàn quốc  | `fr` (15/15 đoạn), `de` (15/15 đoạn), `es` (15/15 đoạn) |
| 72 | `/van-hoa/vu-yen-thang-long-khi-di-san-tro-thanh-trai-nghiem` | Vũ Yến Thăng Long: Khi di sản trở thành trải nghiệm - Toàn quốc \| Deep Culture | `fr` (19/19 đoạn), `de` (19/19 đoạn), `es` (19/19 đoạn) |

## 4. Chi tiết Nhóm 3 — Đã dịch thân bài nhưng sót `h1` / `title` / `description` (78 bài, `CRITICAL`)

| # | Route | Tiêu đề gốc (`vi`) | Ngôn ngữ & trường bị sót |
|---:|---|---|---|
| 1 | `/van-hoa/5-diem-den-mua-thu-de-kham-pha-ban-sac-van-hoa-viet-nam` | 5 điểm đến mùa thu để khám phá bản sắc văn hóa Việt Nam - Toàn quốc \| Deep Cultu | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1) |
| 2 | `/van-hoa/72-nam-ngay-bac-ho-ve-phu-chu-tich-gin-giu-di-san-cua-nguoi` | 72 năm ngày Bác Hồ về Phủ Chủ tịch: Gìn giữ di sản của Người - Toàn quốc \| Deep  | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1) |
| 3 | `/van-hoa/bac-dien-va-nhung-trang-sach-cu-tren-pho-hoang-hoa-tham` | Bác Điền và những trang sách cũ trên phố Hoàng Hoa Thám - Toàn quốc \| Deep Cultu | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1) |
| 4 | `/van-hoa/banh-pia-soc-trang-goi-duyen-trieu-chau-trong-vi-ngot-mien-tay` | Bánh pía Sóc Trăng: Gói duyên Triều Châu trong vị ngọt miền Tây - Toàn quốc \| De | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1), `fr` (h1), `de` (h1), `es` (h1) |
| 5 | `/van-hoa/ca-hue-net-thanh-tao-trong-tieng-dan-giong-ca-dat-co-do` | Ca Huế: Nét thanh tao trong tiếng đàn, giọng ca đất cố đô - Huế \| Deep Culture | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1), `fr` (h1), `de` (h1), `es` (h1) |
| 6 | `/van-hoa/ca-tru-nghe-thuat-hat-tho-dac-sac-cua-nguoi-viet` | Ca trù: Nghệ thuật hát thơ đặc sắc của người Việt - Toàn quốc \| Deep Culture | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1), `fr` (h1), `de` (h1), `es` (h1) |
| 7 | `/van-hoa/cai-luong-san-khau-ke-chuyen-doi-bang-cau-vong-co` | Cải lương: Sân khấu kể chuyện đời bằng câu vọng cổ - Toàn quốc \| Deep Culture | `ja` (h1), `ko` (h1), `zh` (h1), `fr` (h1), `de` (h1), `es` (h1) |
| 8 | `/van-hoa/da-nang/nguoiii-co-tu-nhung-dau-an-van-hoa-giua-dai-ngan-truong-son` | Người Cơ Tu - Dấu ấn văn hóa giữa đại ngàn Trường Sơn - Đà Nẵng \| Deep Culture | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1) |
| 9 | `/van-hoa/da-nang/thien-vien-bo-de` | Thiền Viện Bồ Đề - Đà Nẵng \| Deep Culture | `fr` (h1) |
| 10 | `/van-hoa/dan-ca-quan-ho-bac-ninh-loi-hat-doi-dap-cua-vung-kinh-bac` | Dân ca quan họ Bắc Ninh: Lối hát đối đáp của vùng Kinh Bắc - Bắc Ninh \| Deep Cul | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1), `fr` (h1), `de` (h1), `es` (h1) |
| 11 | `/van-hoa/dan-ca-vi-giam-nghe-tinh-net-duyen-trong-loi-hat-dan-gian` | Dân ca ví, giặm Nghệ Tĩnh: Nét duyên trong lời hát dân gian - Hà Tĩnh, Nghệ An \| | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1) |
| 12 | `/van-hoa/dan-toc-chut-gin-giu-ban-sac-van-hoa-giua-dai-ngan-truong-son` | Dân tộc Chứt - gìn giữ bản sắc văn hóa giữa đại ngàn Trường Sơn - Hà Tĩnh, Quảng | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1) |
| 13 | `/van-hoa/dan-toc-e-de-nhung-con-thuyen-go-dai-neo-giua-dai-ngan-tay-nguyen` | Dân tộc Ê Đê - Những con thuyền gỗ dài neo giữa đại ngàn Tây Nguyên - Toàn quốc  | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1), `fr` (h1), `de` (h1), `es` (h1) |
| 14 | `/van-hoa/dan-toc-kinh-dau-an-van-hoa-tu-lang-que-viet` | Dân tộc Kinh – Dấu ấn văn hóa từ làng quê Việt - Toàn quốc \| Deep Culture | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1), `fr` (h1), `de` (h1), `es` (h1) |
| 15 | `/van-hoa/dan-toc-la-ha-ban-sac-van-hoa-giua-dai-ngan-tay-bac` | DÂN TỘC LA HA – BẢN SẮC VĂN HÓA GIỮA ĐẠI NGÀN TÂY BẮC - Sơn La \| Deep Culture | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1), `fr` (h1), `de` (h1), `es` (h1) |
| 16 | `/van-hoa/dan-toc-lao-sac-mau-van-hoa-ben-dong-suoi-tay-bac` | Dân tộc Lào – Sắc màu văn hóa bên dòng suối Tây Bắc - Toàn quốc \| Deep Culture | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1), `fr` (h1), `de` (h1), `es` (h1) |
| 17 | `/van-hoa/dan-toc-muong-net-van-hoa-dac-sac-giua-vung-trung-du-va-mien-nui-bac-bo` | DÂN TỘC MƯỜNG - NÉT VĂN HÓA ĐẶC SẮC GIỮA VÙNG TRUNG DU VÀ MIỀN NÚI BẮC BỘ - Phú  | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1), `fr` (h1), `de` (h1), `es` (h1) |
| 18 | `/van-hoa/dieu-xoe-duoi-mua-ban-trang-net-duyen-ben-bi-cua-nguoi-thai` | Điệu xòe dưới mùa ban trắng - Nét duyên bền bỉ của người Thái - Toàn quốc \| Deep | `en` (h1), `fr` (h1), `de` (h1), `es` (h1) |
| 19 | `/van-hoa/dong-nai/thien-vien-truc-lam-tri-duc` | Thiền viện Trúc Lâm Trí Đức - Đồng Nai \| Deep Culture | `fr` (h1) |
| 20 | `/van-hoa/dong-thap/to-dinh-phuoc-lam` | Tổ đình Phước Lâm - Đồng Tháp \| Deep Culture | `fr` (h1) |
| 21 | `/van-hoa/du-ke-nghe-thuat-san-khau-kich-hat-cua-nguoi-khmer-nam-bo` | Dù kê: Nghệ thuật sân khấu kịch hát của người Khmer Nam Bộ - Toàn quốc \| Deep Cu | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1), `fr` (h1), `de` (h1), `es` (h1) |
| 22 | `/van-hoa/gio-to-hung-vuong-huong-ve-coi-nguon-dan-toc-viet-nam` | Giỗ Tổ Hùng Vương - Hướng về cội nguồn dân tộc Việt Nam - Phú Thọ \| Deep Culture | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1) |
| 23 | `/van-hoa/ha-noi-tp-hcm-vao-top-50-thanh-pho-tot-nhat-nam-2026` | Hà Nội, TP.HCM vào top 50 thành phố tốt nhất năm 2026 - Toàn quốc \| Deep Culture | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1) |
| 24 | `/van-hoa/hai-phong/tu-luong-xam` | Từ Lương Xâm - Hải Phòng \| Deep Culture | `fr` (h1), `de` (h1), `es` (h1) |
| 25 | `/van-hoa/hat-chau-van-loi-hat-nghi-le-trong-tin-nguong-tho-mau` | Hát chầu văn: lối hát nghi lễ trong tín ngưỡng thờ Mẫu - Toàn quốc \| Deep Cultur | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1), `fr` (h1), `de` (h1), `es` (h1) |
| 26 | `/van-hoa/hat-do-liep-tuyet-loi-ca-linh-thieng-cua-vung-dat-xu-doai` | Hát dô Liệp Tuyết: Lời ca linh thiêng của vùng đất xứ Đoài - Hà Nội \| Deep Cultu | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1), `fr` (h1), `de` (h1), `es` (h1) |
| 27 | `/van-hoa/hat-gheo-phu-tho-loi-giao-duyen-tu-tuc-nuoc-nghia` | Hát ghẹo Phú Thọ: Lối giao duyên từ tục nước nghĩa - Phú Thọ \| Deep Culture | `en` (h1), `ja` (h1), `zh` (h1) |
| 28 | `/van-hoa/hat-then-va-dan-tinh-nghe-thuat-dien-xuong-truyen-thong-cua-nguoi-tay-nung-thai` | Hát then và đàn tính: Nghệ thuật diễn xướng truyền thống của người Tày, Nùng, Th | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1), `fr` (h1), `de` (h1), `es` (h1) |
| 29 | `/van-hoa/hat-trong-quan-loi-hat-doi-dap-cua-dong-bang-bac-bo` | Hát trống quân: lối hát đối đáp của đồng bằng Bắc Bộ - Toàn quốc \| Deep Culture | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1), `fr` (h1), `de` (h1), `es` (h1) |
| 30 | `/van-hoa/hat-xam-ninh-binh-loi-hat-ke-chuyen-cua-nguoi-viet-mien-bac` | Hát xẩm Ninh Bình: Lối hát kể chuyện của người Việt miền Bắc - Toàn quốc \| Deep  | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1), `fr` (h1), `de` (h1), `es` (h1) |
| 31 | `/van-hoa/hat-xoan-phu-tho-nghe-thuat-dien-xuong-gan-voi-tin-nguong-tho-hung-vuong` | Hát xoan Phú Thọ: Nghệ thuật diễn xướng gắn với tín ngưỡng thờ Hùng Vương - Phú  | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1), `fr` (h1), `de` (h1), `es` (h1) |
| 32 | `/van-hoa/ho-chi-minh/nam-thien-nhat-tru` | Nam Thiên Nhất Trụ - Hồ Chí Minh \| Deep Culture | `fr` (h1), `de` (h1), `es` (h1) |
| 33 | `/van-hoa/hoi-giong-phu-dong-kich-truong-dan-gian-ben-bo-song-duong` | Hội Gióng Phù Đổng - Kịch trường dân gian bên bờ sông Đuống - Hà Nội \| Deep Cult | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1) |
| 34 | `/van-hoa/hoi-lim-am-vang-cau-hat-quan-ho-giua-mien-kinh-bac` | Lễ hội Đền Hai Bà Trưng - Giữ hào khí nữ anh hùng đất Việt - Hà Nội \| Deep Cultu | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1) |
| 35 | `/van-hoa/hoi-lim-am-vang-cau-hat-quan-ho-giua-vung-kinh-bac` | Hội Lim - Âm vang câu hát Quan họ giữa vùng Kinh Bắc - Bắc Ninh \| Deep Culture | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1) |
| 36 | `/van-hoa/lai-chau/nguoi-cong-nhung-dau-an-van-hoa-noi-bien-vien-tay-bac` | Người Cống - Những dấu ấn văn hóa nơi biên viễn Tây Bắc - Lai Châu \| Deep Cultur | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1), `fr` (description), `de` (description), `es` (description) |
| 37 | `/van-hoa/lam-dong/chu-ru-sac-mau-van-hoa-o-giua-dai-ngan-tay-nguyen` | Chu Ru - Sắc màu văn hóa ở giữa đại ngàn Tây Nguyên - Lâm Đồng \| Deep Culture | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1), `fr` (h1), `de` (h1), `es` (h1) |
| 38 | `/van-hoa/lam-dong/co-ho-sac-mau-van-hoa-ban-dia-giua-dai-ngan-tay-nguyen` | Cơ Ho - Sắc màu văn hóa bản địa giữa đại ngàn Tây Nguyên - Lâm Đồng \| Deep Cultu | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1), `fr` (h1), `de` (h1), `es` (h1) |
| 39 | `/van-hoa/lang-son/ssac-cham-noi-bien-vien-nguoc-dong-kham-pha-dan-toc-nung` | Sắc chàm nơi biên viễn - Ngược dòng khám phá vẻ đẹp dân tộc Nùng - Lạng Sơn \| De | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1) |
| 40 | `/van-hoa/le-don-tieng-sam-dau-nam-cua-dan-toc-o-du-tap-quan-dac-trung-noi-thuong-nguon-xu-nghe` | Lễ đón tiếng sấm đầu năm của dân tộc Ơ Đu - Tập quán đặc trưng nơi thượng nguồn  | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1) |
| 41 | `/van-hoa/le-hoi-chu-dong-tu-tien-dung-dau-an-van-hoa-doi-bo-song-hong` | Lễ hội Chử Đồng Tử - Tiên Dung: Dấu ấn văn hóa đôi bờ sông Hồng - Hưng Yên \| Dee | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1) |
| 42 | `/van-hoa/le-hoi-da-cau-cuop-phet-ban-gian-net-dep-thuong-vo-xu-doai` | Lễ hội Đả cầu, cướp phết Bàn Giản - Nét đẹp thượng võ xứ Đoài - Phú Thọ \| Deep C | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1) |
| 43 | `/van-hoa/le-hoi-hoa-ban-dien-bien-sac-trang-nui-rung-va-ban-sac-van-hoa-tay-bac` | Lễ hội Hoa Ban Điện Biên - Sắc trắng núi rừng và bản sắc văn hóa Tây Bắc - Điện  | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1), `fr` (h1), `de` (h1), `es` (h1) |
| 44 | `/van-hoa/le-hoi-ok-om-bok-va-duong-dua-ghe-ngo-cua-nguoi-khmer-nam-bo-khi-ca-dong-song-ho-reo` | Lễ hội Ok Om Bok và đường đua ghe Ngo của người Khmer Nam Bộ - Khi cả dòng sông  | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1) |
| 45 | `/van-hoa/le-hoi-ruong-bac-thang-mien-doi-ban-sac-van-hoa-muong-trong-ngay-hoi-com-moi` | Lễ hội Ruộng bậc thang Miền Đồi - Bản sắc văn hóa Mường trong ngày hội cơm mới - | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1) |
| 46 | `/van-hoa/le-hoi-vat-cau-nuoc-lang-van-net-dep-thuong-vo-trong-tin-nguong-cau-mua` | Lễ hội vật cầu nước làng Vân - Nét đẹp thượng võ trong tín ngưỡng cầu mùa - Bắc  | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1), `fr` (h1), `de` (h1), `es` (h1) |
| 47 | `/van-hoa/lon-cap-nach-lai-chau-huong-vi-am-thuc-vung-cao` | Lợn Cắp Nách Lai Châu – Hương Vị Ẩm Thực Vùng Cao - Toàn quốc \| Deep Culture | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1), `fr` (h1), `de` (h1), `es` (h1) |
| 48 | `/van-hoa/lung-ta-le-hoi-goi-dau-tien-nam-cu-cua-nguoi-thai-trang-o-quynh-nhai-son-la` | Lúng Ta - Lễ hội gội đầu tiễn năm cũ của người Thái Trắng ở Quỳnh Nhai, Sơn La - | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1) |
| 49 | `/van-hoa/mam-com-tet-mien-bac-huong-vi-cua-nep-nha-va-ngay-doan-vien` | Mâm Cơm Tết Miền Bắc: Hương Vị Của Nếp Nhà Và Ngày Đoàn Viên - Bắc Ninh, Cao Bằn | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1), `fr` (h1), `de` (h1), `es` (h1) |
| 50 | `/van-hoa/mua-roi-viet-nam-nghe-thuat-ke-chuyen-bang-nhung-con-roi` | Múa rối Việt Nam: Nghệ thuật kể chuyện bằng những con rối - Toàn quốc \| Deep Cul | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1), `fr` (h1), `de` (h1), `es` (h1) |
| 51 | `/van-hoa/net-dep-van-hoa-dan-toc-la-hu-sac-mau-khan-len-giua-dai-ngan-tay-bac` | NÉT ĐẸP VĂN HÓA DÂN TỘC LA HỦ – SẮC MÀU KHĂN LEN GIỮA ĐẠI NGÀN TÂY BẮC - Lai Châ | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1), `fr` (h1), `de` (h1), `es` (h1) |
| 52 | `/van-hoa/ngay-van-hoa-viet-nam-tu-ngay-hoi-den-nep-song-dep` | Ngày Văn hóa Việt Nam: Từ ngày hội đến nếp sống đẹp - Toàn quốc \| Deep Culture | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1) |
| 53 | `/van-hoa/nghe-thuat-bai-choi-chuyen-ke-tu-nhung-quan-bai-dan-gian` | Nghệ thuật bài chòi: Chuyện kể từ những quân bài dân gian - Toàn quốc \| Deep Cul | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1), `fr` (h1), `de` (h1), `es` (h1) |
| 54 | `/van-hoa/nghe-thuat-ke-chuyen-dan-gian-cua-cu-dan-bac-bo` | Chèo: Nghệ thuật kể chuyện dân gian của cư dân Bắc Bộ - Toàn quốc \| Deep Culture | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1), `fr` (h1), `de` (h1), `es` (h1) |
| 55 | `/van-hoa/nguoc-dong-kham-pha-mau-sac-dan-toc-pu-peo` | NGƯỢC DÒNG KHÁM PHÁ MÀU SẮC DÂN TỘC PU PÉO - Toàn quốc \| Deep Culture | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1), `fr` (h1), `de` (h1), `es` (h1) |
| 56 | `/van-hoa/nha-nhac-cung-dinh-hue-am-nhac-trong-nghi-le-trieu-nguyen` | Nhã nhạc cung đình Huế: Âm nhạc trong nghi lễ triều Nguyễn - Huế \| Deep Culture | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1), `fr` (h1), `de` (h1), `es` (h1) |
| 57 | `/van-hoa/pa-pinh-top-son-la-dau-an-am-thuc-cua-nguoi-thai-vung-tay-bac` | Pa pỉnh tộp Sơn La – Dấu ấn ẩm thực của người Thái vùng Tây Bắc - Toàn quốc \| De | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1), `fr` (h1), `de` (h1), `es` (h1) |
| 58 | `/van-hoa/quang-ngai/dien-tho-phat-mau-ly-son` | Điện Thờ Phật Mẫu Lý Sơn - Quảng Ngãi \| Deep Culture | `de` (h1) |
| 59 | `/van-hoa/quang-ngai/sac-mau-van-hoa-brau-tieng-chieng-tha-noi-nga-ba-bien-gioi` | Sắc màu văn hóa Brâu - Tiếng chiêng Tha nơi ngã ba biên giới - Quảng Ngãi \| Deep | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1), `fr` (h1), `de` (h1), `es` (h1) |
| 60 | `/van-hoa/ro-bam-nghe-thuat-kich-mua-co-dien-cua-nguoi-khmer-nam-bo` | Rô băm: Nghệ thuật kịch múa cổ điển của người Khmer Nam Bộ - Toàn quốc \| Deep Cu | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1), `fr` (h1), `de` (h1), `es` (h1) |
| 61 | `/van-hoa/sac-cham-la-chi-di-san-van-hoa-giua-nhung-trien-ruong-bac-thang-dong-bac` | Sắc chàm La Chí – Di sản văn hóa giữa những triền ruộng bậc thang Đông Bắc - Toà | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1), `fr` (h1), `de` (h1), `es` (h1) |
| 62 | `/van-hoa/sac-mau-kho-mu-ban-hoa-ca-noi-bien-cuong-tay-bac` | Sắc màu Khơ Mú - Bản hòa ca nơi biên cương Tây Bắc - Toàn quốc \| Deep Culture | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1), `fr` (h1), `es` (h1) |
| 63 | `/van-hoa/sac-mau-van-hoa-khmer-nhip-trong-chhay-dam-ben-dong-cuu-long` | Sắc màu văn hóa Khmer – Nhịp trống Chhay-dăm bên dòng Cửu Long - Toàn quốc \| Dee | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1) |
| 64 | `/van-hoa/son-la/linh-son-thuy-tu` | Linh Sơn Thủy Từ - Sơn La \| Deep Culture | `fr` (h1), `de` (h1), `es` (h1) |
| 65 | `/van-hoa/tay-ninh/linh-son-phuoc-trung-tu` | Linh Sơn Phước Trung Tự - Tây Ninh \| Deep Culture | `de` (h1), `es` (h1) |
| 66 | `/van-hoa/theo-dau-nghe-ve-tranh-truyen-than-giua-long-ha-noi` | Theo dấu nghề vẽ tranh truyền thần giữa lòng Hà Nội - Toàn quốc \| Deep Culture | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1) |
| 67 | `/van-hoa/thit-chua-thanh-son-dau-an-am-thuc-cua-nguoi-muong` | Thịt Chua Thanh Sơn – Dấu Ấn Ẩm Thực Của Người Mường - Toàn quốc \| Deep Culture | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1), `fr` (h1), `de` (h1), `es` (h1) |
| 68 | `/van-hoa/thit-chua-thanh-son-phu-tho-dau-an-am-thuc-cua-nguoi-muong` | THỊT CHUA THANH SƠN PHÚ THỌ - DẤU ẤN ẨM THỰC CỦA NGƯỜI MƯỜNG - Phú Thọ \| Deep Cu | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1) |
| 69 | `/van-hoa/tieng-trong-dong-giua-dai-ngan-hanh-trinh-kham-pha-dan-toc-lo-lo` | Tiếng trống đồng giữa đại ngàn: Hành trình khám phá dân tộc Lô Lô - Toàn quốc \|  | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1), `fr` (h1), `de` (h1), `es` (h1) |
| 70 | `/van-hoa/tim-hieu-sac-mau-van-hoa-dan-toc-ba-na-thanh-am-dai-ngan-va-hon-lang-tay-nguyen` | Tìm hiểu sắc màu văn hóa dân tộc Ba Na – Thanh âm đại ngàn và hồn làng Tây Nguyê | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1), `fr` (h1), `de` (h1), `es` (h1) |
| 71 | `/van-hoa/trang-an-trong-danh-sach-100-di-san-dia-chat-cua-iugs` | Tràng An trong danh sách 100 di sản địa chất của IUGS - Ninh Bình \| Deep Culture | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1) |
| 72 | `/van-hoa/truyen-thong-va-hien-dai-trong-doi-song-van-hoa-viet-nam` | Truyền thống và hiện đại trong đời sống văn hóa Việt Nam - Toàn quốc \| Deep Cult | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1) |
| 73 | `/van-hoa/tuong-nghe-thuat-san-khau-uoc-le-qua-loi-ca-va-hoa-trang` | Tuồng: Nghệ thuật sân khấu ước lệ qua lời ca và hóa trang - Gia Lai \| Deep Cultu | `en` (title, h1), `ja` (h1), `ko` (h1), `zh` (h1), `fr` (title, h1), `de` (title, h1), `es` (title, h1) |
| 74 | `/van-hoa/van-hoa-dan-toc-mong-sac-mau-ban-sac-giua-dai-ngan` | Văn hóa dân tộc Mông: Sắc màu bản sắc giữa đại ngàn - Toàn quốc \| Deep Culture | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1) |
| 75 | `/van-hoa/van-hoa-dan-toc-tay-mach-nguon-ben-bi-vung-dong-bac` | VĂN HÓA DÂN TỘC TÀY: MẠCH NGUỒN BỀN BỈ VÙNG ĐÔNG BẮC - Lạng Sơn \| Deep Culture | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1), `fr` (h1), `de` (h1), `es` (h1) |
| 76 | `/van-hoa/viet-nam-dat-muc-tieu-them-it-nhat-5-di-san-the-gioi-truoc-nam-2030` | Việt Nam đặt mục tiêu thêm ít nhất 5 di sản thế giới trước năm 2030 - Toàn quốc  | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1) |
| 77 | `/van-hoa/vu-yen-thang-long-khi-di-san-tro-thanh-trai-nghiem` | Vũ Yến Thăng Long: Khi di sản trở thành trải nghiệm - Toàn quốc \| Deep Culture | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1) |
| 78 | `/van-hoa/xoi-nep-nuong-dien-bien-huong-lua-moi-trong-nep-nha-san` | Xôi Nếp Nương Điện Biên – Hương Lúa Mới Trong Nếp Nhà Sàn - Điện Biên \| Deep Cul | `en` (h1), `ja` (h1), `ko` (h1), `zh` (h1), `fr` (h1), `de` (h1), `es` (h1) |

## 5. Chi tiết Nhóm 4 — Sót 1–4 đoạn nội dung (51 bài, `HIGH`)

| # | Route | Tiêu đề gốc (`vi`) | Ngôn ngữ bị sót |
|---:|---|---|---|
| 1 | `/van-hoa/bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den` | Bún Đỏ Buôn Ma Thuột - Sắc Ấm Của Phố Núi Lúc Lên Đèn - Đắk Lắk \| Deep Culture | `en` (1 đoạn), `ja` (1 đoạn), `ko` (1 đoạn), `zh` (1 đoạn) |
| 2 | `/van-hoa/dien-bien/ban-long` | Bản Lồng - Điện Biên \| Deep Culture | `en` (2 đoạn), `ja` (2 đoạn), `ko` (2 đoạn), `zh` (2 đoạn), `fr` (2 đoạn), `de` (2 đoạn), `es` (2 đoạn) |
| 3 | `/van-hoa/dien-bien/ban-men` | Bản Mển - Điện Biên \| Deep Culture | `en` (2 đoạn), `ja` (2 đoạn), `ko` (2 đoạn), `zh` (2 đoạn), `fr` (2 đoạn), `de` (2 đoạn), `es` (2 đoạn) |
| 4 | `/van-hoa/dien-bien/ban-van-hoa-du-lich-phieng-loi` | Bản Văn hóa Du lịch Phiêng Lơi - Điện Biên \| Deep Culture | `en` (2 đoạn), `ja` (2 đoạn), `ko` (2 đoạn), `zh` (2 đoạn), `fr` (2 đoạn), `de` (2 đoạn), `es` (2 đoạn) |
| 5 | `/van-hoa/dien-bien/doi-a1` | Đồi A1 - Điện Biên \| Deep Culture | `fr` (1 đoạn), `de` (1 đoạn), `es` (1 đoạn) |
| 6 | `/van-hoa/dien-bien/doi-d1` | Đồi D1 - Điện Biên \| Deep Culture | `fr` (1 đoạn), `de` (1 đoạn), `es` (1 đoạn) |
| 7 | `/van-hoa/dien-bien/doi-him-lam` | Đồi Him Lam - Điện Biên \| Deep Culture | `fr` (1 đoạn), `de` (1 đoạn), `es` (1 đoạn) |
| 8 | `/van-hoa/dien-bien/nghia-trang-liet-si` | Nghĩa trang Liệt sĩ - Điện Biên \| Deep Culture | `fr` (1 đoạn), `de` (1 đoạn), `es` (1 đoạn) |
| 9 | `/van-hoa/dien-bien/trung-tam-de-khang-him-lam` | Trung tâm Đề kháng Him Lam - Điện Biên \| Deep Culture | `fr` (1 đoạn), `de` (1 đoạn), `es` (1 đoạn) |
| 10 | `/van-hoa/dong-thap/chua-sac-tu-long-an` | Chùa Sắc Tứ Long An - Đồng Tháp \| Deep Culture | `en` (1 đoạn), `ja` (1 đoạn), `ko` (1 đoạn), `zh` (1 đoạn), `fr` (1 đoạn), `de` (1 đoạn), `es` (1 đoạn) |
| 11 | `/van-hoa/ha-tinh/den-ca-dinh-do-quan-hoang-muoi` | Đền Cả - Dinh Đô Quan Hoàng Mười - Hà Tĩnh \| Deep Culture | `ko` (4 đoạn) |
| 12 | `/van-hoa/ho-chi-minh/chua-dieu-phap` | Chùa Diệu Pháp - Hồ Chí Minh \| Deep Culture | `fr` (1 đoạn), `de` (1 đoạn), `es` (1 đoạn) |
| 13 | `/van-hoa/ho-chi-minh/lang-ong-ba-chieu` | Lăng Ông Bà Chiểu - Hồ Chí Minh \| Deep Culture | `fr` (1 đoạn), `de` (1 đoạn), `es` (1 đoạn) |
| 14 | `/van-hoa/ho-chi-minh/phap-vien-minh-dang-quang` | Pháp viện Minh Đăng Quang - Hồ Chí Minh \| Deep Culture | `fr` (1 đoạn), `de` (1 đoạn), `es` (1 đoạn) |
| 15 | `/van-hoa/hue/bao-tang-co-vat-cung-dinh` | Bảo tàng Cổ vật Cung đình - Huế \| Deep Culture | `en` (1 đoạn), `ja` (1 đoạn), `ko` (1 đoạn), `zh` (1 đoạn), `fr` (1 đoạn), `de` (1 đoạn), `es` (1 đoạn) |
| 16 | `/van-hoa/hue/dai-noi-hue-ngo-mon-ky-dai-dien-thai-hoa-dai-cung-mon-cung-dien-tho-phu-noi-vu-phu-van-lau` | Đại nội Huế (Ngọ môn, Kỳ đài, Điện Thái Hòa, Đại Cung Môn, Cung Diên Thọ, Phủ Nộ | `en` (1 đoạn), `ja` (1 đoạn), `ko` (1 đoạn), `zh` (1 đoạn), `fr` (1 đoạn), `de` (1 đoạn), `es` (1 đoạn) |
| 17 | `/van-hoa/hue/lang-hoa-giay-thanh-tien` | Làng hoa giấy Thanh Tiên - Huế \| Deep Culture | `en` (1 đoạn), `ja` (1 đoạn), `ko` (1 đoạn), `zh` (1 đoạn), `fr` (1 đoạn), `de` (1 đoạn), `es` (1 đoạn) |
| 18 | `/van-hoa/hue/lang-sinh` | Làng Sình - Huế \| Deep Culture | `en` (1 đoạn), `ja` (1 đoạn), `ko` (1 đoạn), `zh` (1 đoạn), `fr` (1 đoạn), `de` (1 đoạn), `es` (1 đoạn) |
| 19 | `/van-hoa/hung-yen/chua-keo-thai-binh` | Chùa Keo (Thái Bình) - Hưng Yên \| Deep Culture | `fr` (1 đoạn), `de` (1 đoạn), `es` (1 đoạn) |
| 20 | `/van-hoa/hung-yen/den-het` | Đền Hét - Hưng Yên \| Deep Culture | `fr` (1 đoạn), `de` (1 đoạn), `es` (1 đoạn) |
| 21 | `/van-hoa/hung-yen/quan-the-dinh-den-chua-binh-cach` | Quần thể Đình – Đền – Chùa Bình Cách - Hưng Yên \| Deep Culture | `fr` (1 đoạn), `de` (1 đoạn), `es` (1 đoạn) |
| 22 | `/van-hoa/lai-chau/ban-gia-khau-1` | Bản Gia Khâu 1 - Lai Châu \| Deep Culture | `en` (2 đoạn), `ja` (2 đoạn), `ko` (2 đoạn), `zh` (2 đoạn), `fr` (2 đoạn), `de` (2 đoạn), `es` (2 đoạn) |
| 23 | `/van-hoa/lai-chau/ban-hon` | Bản Hon - Lai Châu \| Deep Culture | `en` (2 đoạn), `ja` (2 đoạn), `ko` (2 đoạn), `zh` (2 đoạn), `fr` (2 đoạn), `de` (2 đoạn), `es` (2 đoạn) |
| 24 | `/van-hoa/lai-chau/ban-lao-ty-phung` | Bản Lao Tỷ Phùng - Lai Châu \| Deep Culture | `en` (3 đoạn), `ja` (3 đoạn), `ko` (3 đoạn), `zh` (3 đoạn), `fr` (3 đoạn), `de` (3 đoạn), `es` (3 đoạn) |
| 25 | `/van-hoa/lai-chau/ban-san-thang` | Bản San Thàng - Lai Châu \| Deep Culture | `en` (1 đoạn), `ja` (1 đoạn), `ko` (1 đoạn), `zh` (1 đoạn), `fr` (1 đoạn), `de` (1 đoạn), `es` (1 đoạn) |
| 26 | `/van-hoa/lai-chau/ban-tham` | Bản Thẳm - Lai Châu \| Deep Culture | `en` (2 đoạn), `ja` (2 đoạn), `ko` (2 đoạn), `zh` (2 đoạn), `fr` (2 đoạn), `de` (2 đoạn), `es` (2 đoạn) |
| 27 | `/van-hoa/lai-chau/ban-then` | Bản Thèn - Lai Châu \| Deep Culture | `en` (3 đoạn), `ja` (3 đoạn), `ko` (3 đoạn), `zh` (3 đoạn), `fr` (3 đoạn), `de` (3 đoạn), `es` (3 đoạn) |
| 28 | `/van-hoa/lai-chau/bao-tang-tinh-lai-chau` | Bảo tàng tỉnh Lai Châu - Lai Châu \| Deep Culture | `en` (1 đoạn), `ja` (1 đoạn), `ko` (1 đoạn), `zh` (1 đoạn), `fr` (1 đoạn), `de` (1 đoạn), `es` (1 đoạn) |
| 29 | `/van-hoa/lai-chau/cau-kinh` | Cầu Kính - Lai Châu \| Deep Culture | `en` (2 đoạn), `ja` (2 đoạn), `ko` (2 đoạn), `zh` (2 đoạn), `fr` (2 đoạn), `de` (2 đoạn), `es` (2 đoạn) |
| 30 | `/van-hoa/lai-chau/chua-linh-son` | Chùa Linh Sơn - Lai Châu \| Deep Culture | `en` (1 đoạn), `ja` (1 đoạn), `ko` (1 đoạn), `zh` (1 đoạn), `fr` (1 đoạn), `de` (1 đoạn), `es` (1 đoạn) |
| 31 | `/van-hoa/lai-chau/chua-linh-ung-lai-chau` | Chùa Linh Ứng Lai Châu - Lai Châu \| Deep Culture | `en` (1 đoạn), `ja` (1 đoạn), `ko` (1 đoạn), `zh` (1 đoạn), `fr` (1 đoạn), `de` (1 đoạn), `es` (1 đoạn) |
| 32 | `/van-hoa/lai-chau/den-tho-vua-le-loi` | Đền thờ Vua Lê Lợi - Lai Châu \| Deep Culture | `en` (1 đoạn), `ja` (1 đoạn), `ko` (1 đoạn), `zh` (1 đoạn), `fr` (1 đoạn), `de` (1 đoạn), `es` (1 đoạn) |
| 33 | `/van-hoa/lai-chau/si-thau-chai` | Sì Thâu Chải - Lai Châu \| Deep Culture | `en` (2 đoạn), `ja` (2 đoạn), `ko` (2 đoạn), `zh` (2 đoạn), `fr` (2 đoạn), `de` (2 đoạn), `es` (2 đoạn) |
| 34 | `/van-hoa/mi-quang-hon-dat-xu-quang-tren-soi-mi-gao` | Mì Quảng - Hồn đất xứ Quảng trên sợi mì gạo - Đà Nẵng \| Deep Culture | `en` (1 đoạn), `ja` (1 đoạn), `ko` (1 đoạn), `zh` (1 đoạn) |
| 35 | `/van-hoa/ninh-binh/chua-bai-dinh` | Chùa Bái Đính - Ninh Bình \| Deep Culture | `en` (1 đoạn), `ja` (1 đoạn), `ko` (1 đoạn), `zh` (1 đoạn), `fr` (1 đoạn), `de` (1 đoạn), `es` (1 đoạn) |
| 36 | `/van-hoa/ninh-binh/chua-non-nuoc` | Chùa Non Nước - Ninh Bình \| Deep Culture | `en` (1 đoạn), `ja` (1 đoạn), `ko` (1 đoạn), `zh` (1 đoạn), `fr` (1 đoạn), `de` (1 đoạn), `es` (1 đoạn) |
| 37 | `/van-hoa/ninh-binh/den-tho-truong-han-sieu` | Đền Thờ Trương Hán Siêu - Ninh Bình \| Deep Culture | `en` (1 đoạn), `ja` (1 đoạn), `ko` (1 đoạn), `zh` (1 đoạn), `fr` (1 đoạn), `de` (1 đoạn), `es` (1 đoạn) |
| 38 | `/van-hoa/ninh-binh/quan-the-danh-thang-trang-an` | Quần thể danh thắng Tràng An - Ninh Bình \| Deep Culture | `en` (1 đoạn), `ja` (1 đoạn), `ko` (1 đoạn), `zh` (1 đoạn), `fr` (1 đoạn), `de` (1 đoạn), `es` (1 đoạn) |
| 39 | `/van-hoa/son-la/ban-hua-tat` | Bản Hua Tạt - Sơn La \| Deep Culture | `en` (2 đoạn), `ja` (2 đoạn), `ko` (2 đoạn), `zh` (2 đoạn), `fr` (2 đoạn), `de` (2 đoạn), `es` (2 đoạn) |
| 40 | `/van-hoa/son-la/ban-vat` | Bản Vặt - Sơn La \| Deep Culture | `en` (2 đoạn), `ja` (2 đoạn), `ko` (2 đoạn), `zh` (2 đoạn), `fr` (2 đoạn), `de` (2 đoạn), `es` (2 đoạn) |
| 41 | `/van-hoa/son-la/cho-dem-moc-chau` | Chợ đêm Mộc Châu - Sơn La \| Deep Culture | `en` (2 đoạn), `ja` (2 đoạn), `ko` (2 đoạn), `zh` (2 đoạn), `fr` (2 đoạn), `de` (2 đoạn), `es` (2 đoạn) |
| 42 | `/van-hoa/tay-ninh/tinh-xa-truc-lam` | Tịnh xá Trúc Lâm - Tây Ninh \| Deep Culture | `en` (1 đoạn), `ja` (1 đoạn), `ko` (1 đoạn), `zh` (1 đoạn), `fr` (1 đoạn), `de` (1 đoạn), `es` (1 đoạn) |
| 43 | `/van-hoa/thai-nguyen/bao-tang-van-hoa-cac-dan-toc-viet-nam` | Bảo tàng Văn hóa các Dân tộc Việt Nam - Thái Nguyên \| Deep Culture | `en` (1 đoạn), `ja` (1 đoạn), `ko` (1 đoạn), `zh` (1 đoạn), `fr` (1 đoạn), `de` (1 đoạn), `es` (1 đoạn) |
| 44 | `/van-hoa/thai-nguyen/chua-hang` | Chùa Hang - Thái Nguyên \| Deep Culture | `en` (1 đoạn), `ja` (1 đoạn), `ko` (1 đoạn), `zh` (1 đoạn), `fr` (2 đoạn), `de` (2 đoạn), `es` (2 đoạn) |
| 45 | `/van-hoa/thai-nguyen/chua-onghong-long-tu` | Chùa Ông(Hồng Long Tự) - Thái Nguyên \| Deep Culture | `en` (1 đoạn), `ja` (1 đoạn), `ko` (1 đoạn), `zh` (1 đoạn), `fr` (2 đoạn), `de` (2 đoạn), `es` (2 đoạn) |
| 46 | `/van-hoa/thai-nguyen/den-duom` | Đền Đuổm - Thái Nguyên \| Deep Culture | `fr` (1 đoạn), `de` (1 đoạn), `es` (1 đoạn) |
| 47 | `/van-hoa/thai-nguyen/den-luu-nhan-chu` | Đền Lưu Nhân Chú - Thái Nguyên \| Deep Culture | `fr` (1 đoạn), `de` (1 đoạn), `es` (1 đoạn) |
| 48 | `/van-hoa/thai-nguyen/doi-che-tan-cuong` | Đồi chè Tân Cương - Thái Nguyên \| Deep Culture | `en` (1 đoạn), `ja` (1 đoạn), `ko` (1 đoạn), `zh` (1 đoạn), `fr` (2 đoạn), `de` (2 đoạn), `es` (2 đoạn) |
| 49 | `/van-hoa/thai-nguyen/khu-di-tich-27-7` | Khu Di tích 27-7 - Thái Nguyên \| Deep Culture | `fr` (1 đoạn), `de` (1 đoạn), `es` (1 đoạn) |
| 50 | `/van-hoa/thai-nguyen/khu-di-tich-lich-su-quoc-gia-60-liet-si-tnxp-dai-doi-915-doi-91-bac-thai` | Khu di tích lịch sử quốc gia 60 liệt sĩ TNXP Đại đội 915, Đội 91 Bắc Thái. - Thá | `fr` (1 đoạn), `de` (1 đoạn), `es` (1 đoạn) |
| 51 | `/van-hoa/thai-nguyen/lang-nghe-truyen-thong-banh-chung-bo-dau` | Làng nghề truyền thống bánh chưng Bờ Đậu - Thái Nguyên \| Deep Culture | `fr` (1 đoạn), `de` (1 đoạn), `es` (1 đoạn) |
