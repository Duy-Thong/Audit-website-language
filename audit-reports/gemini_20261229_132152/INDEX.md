# Tổng hợp Audit Đa ngôn ngữ Toàn Website (Gemini API)

- **Model chain**: `gemini-3.5-flash-lite, gemini-3.1-flash-lite`
- **Cập nhật lúc**: 2026-12-29 13:25:32 +07
- **Tổng số mục đã kiểm tra**: `20` (UI i18n: `7` nhóm / `33` lỗi | Trang chức năng: `9` trang / `222` lỗi | Bài viết: `4` bài / `28` lỗi)

| # | Loại | Route / Nhóm | Tiêu đề (VI) | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi | Model | Báo cáo chi tiết |
| :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| 1 | `i18n` | `i18n:vanHoa` | UI i18n `vanHoa` (162 keys) | 1 | 3 | 0 | 7 | **11** | `gemini-3.5-flash-lite` | [i18n/vanHoa.md](./i18n/vanHoa.md) |
| 2 | `i18n` | `i18n:restore` | UI i18n `restore` (159 keys) | 0 | 15 | 7 | 0 | **22** | `gemini-3.5-flash-lite` | [i18n/restore.md](./i18n/restore.md) |
| 3 | `i18n` | `i18n:chatbot` | UI i18n `chatbot` (94 keys) | 0 | 0 | 0 | 0 | **0** | `gemini-3.5-flash-lite` | [i18n/chatbot.md](./i18n/chatbot.md) |
| 4 | `i18n` | `i18n:common` | UI i18n `common` (171 keys) | 0 | 0 | 0 | 0 | **0** | `gemini-3.5-flash-lite` | [i18n/common.md](./i18n/common.md) |
| 5 | `i18n` | `i18n:heritage` | UI i18n `heritage` (18 keys) | 0 | 0 | 0 | 0 | **0** | `gemini-3.5-flash-lite` | [i18n/heritage.md](./i18n/heritage.md) |
| 6 | `i18n` | `i18n:home` | UI i18n `home` (75 keys) | 0 | 0 | 0 | 0 | **0** | `gemini-3.5-flash-lite` | [i18n/home.md](./i18n/home.md) |
| 7 | `i18n` | `i18n:keChuyen` | UI i18n `keChuyen` (44 keys) | 0 | 0 | 0 | 0 | **0** | `gemini-3.5-flash-lite` | [i18n/keChuyen.md](./i18n/keChuyen.md) |
| 8 | `functional` | `/cong-dong` | Cộng đồng \| Deep Culture | 99 | 18 | 0 | 0 | **117** | `gemini-3.5-flash-lite` | [functional/cong-dong.md](./functional/cong-dong.md) |
| 9 | `functional` | `/` | Deep Culture - Nền tảng Di sản Văn hóa Việt Nam | 25 | 0 | 0 | 0 | **25** | `gemini-3.5-flash-lite` | [functional/home.md](./functional/home.md) |
| 10 | `functional` | `/dong-chay-thoi-gian` | Dòng chảy thời gian - Di sản xưa và nay \| Deep Culture | 21 | 21 | 0 | 0 | **42** | `gemini-3.5-flash-lite` | [functional/dong-chay-thoi-gian.md](./functional/dong-chay-thoi-gian.md) |
| 11 | `functional` | `/cong-dong/khoanh-khac` | Tất cả khoảnh khắc \| Cộng đồng \| Deep Culture | 14 | 0 | 0 | 0 | **14** | `gemini-3.5-flash-lite` | [functional/cong-dong__khoanh-khac.md](./functional/cong-dong__khoanh-khac.md) |
| 12 | `functional` | `/hoc-tieng-viet` | Học tiếng Việt \| Deep Culture | 7 | 0 | 0 | 0 | **7** | `rule-only (0 API call)` | [functional/hoc-tieng-viet.md](./functional/hoc-tieng-viet.md) |
| 13 | `functional` | `/ke-chuyen` | Kể chuyện văn hóa \| Deep Culture | 7 | 0 | 0 | 0 | **7** | `rule-only (0 API call)` | [functional/ke-chuyen.md](./functional/ke-chuyen.md) |
| 14 | `functional` | `/tet-viet-2027` | Tết Việt 2027 \| Deep Culture | 7 | 0 | 0 | 0 | **7** | `rule-only (0 API call)` | [functional/tet-viet-2027.md](./functional/tet-viet-2027.md) |
| 15 | `functional` | `/chat` | Trợ lý Deep Culture \| Deep Culture | 0 | 3 | 0 | 0 | **3** | `gemini-3.5-flash-lite` | [functional/chat.md](./functional/chat.md) |
| 16 | `functional` | `/van-hoa` | Chủ đề văn hóa Việt Nam \| Deep Culture | 0 | 0 | 0 | 0 | **0** | `gemini-3.5-flash-lite` | [functional/van-hoa.md](./functional/van-hoa.md) |
| 17 | `articles` | `/ke-chuyen/bai-viet/di-le-dau-nam-net-dep-tam-linh-trong-doi-song-nguoi-viet` | Đi lễ đầu năm: Nét đẹp tâm linh trong đời sống người V… | 7 | 0 | 0 | 0 | **7** | `rule-only (0 API call)` | [articles/ke-chuyen__bai-viet__di-le-dau-nam-net-dep-tam-linh-trong-doi-song-nguoi-viet.md](./articles/ke-chuyen__bai-viet__di-le-dau-nam-net-dep-tam-linh-trong-doi-song-nguoi-viet.md) |
| 18 | `articles` | `/ke-chuyen/bai-viet/mua-nao-thuc-nay-nep-an-thuan-theo-nhip-dat-troi` | Mùa nào thức nấy: Nếp ăn thuận theo nhịp đất trời \| De… | 7 | 0 | 0 | 0 | **7** | `rule-only (0 API call)` | [articles/ke-chuyen__bai-viet__mua-nao-thuc-nay-nep-an-thuan-theo-nhip-dat-troi.md](./articles/ke-chuyen__bai-viet__mua-nao-thuc-nay-nep-an-thuan-theo-nhip-dat-troi.md) |
| 19 | `articles` | `/ke-chuyen/bai-viet/phong-tuc-cuoi-hoi-cua-nguoi-viet` | Phong tục cưới hỏi của người Việt \| Deep Culture | 7 | 0 | 0 | 0 | **7** | `rule-only (0 API call)` | [articles/ke-chuyen__bai-viet__phong-tuc-cuoi-hoi-cua-nguoi-viet.md](./articles/ke-chuyen__bai-viet__phong-tuc-cuoi-hoi-cua-nguoi-viet.md) |
| 20 | `articles` | `/ke-chuyen/bai-viet/phong-tuc-dot-vang-ma-trong-doi-song-van-hoa-viet-nam` | Phong tục đốt vàng mã trong đời sống văn hóa Việt Nam … | 7 | 0 | 0 | 0 | **7** | `rule-only (0 API call)` | [articles/ke-chuyen__bai-viet__phong-tuc-dot-vang-ma-trong-doi-song-van-hoa-viet-nam.md](./articles/ke-chuyen__bai-viet__phong-tuc-dot-vang-ma-trong-doi-song-van-hoa-viet-nam.md) |
