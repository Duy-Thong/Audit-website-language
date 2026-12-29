# Tổng hợp Audit Đa ngôn ngữ Toàn Website (Gemini API)

- **Model chain**: `gemini-3.5-flash-lite, gemini-3.1-flash-lite`
- **Cập nhật lúc**: 2026-12-29 14:04:38 +07
- **Tổng số mục đã kiểm tra**: `8` (UI i18n: `7` nhóm / `13` lỗi | Trang chức năng: `1` trang / `3` lỗi | Bài viết: `0` bài / `0` lỗi)

| # | Loại | Route / Nhóm | Tiêu đề (VI) | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi | Model | Báo cáo chi tiết |
| :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| 1 | `i18n` | `i18n:vanHoa` | UI i18n `vanHoa` (162 keys) | 0 | 3 | 7 | 0 | **10** | `gemini-3.5-flash-lite` | [i18n/vanHoa.md](./i18n/vanHoa.md) |
| 2 | `i18n` | `i18n:restore` | UI i18n `restore` (159 keys) | 0 | 3 | 0 | 0 | **3** | `gemini-3.5-flash-lite` | [i18n/restore.md](./i18n/restore.md) |
| 3 | `i18n` | `i18n:chatbot` | UI i18n `chatbot` (94 keys) | 0 | 0 | 0 | 0 | **0** | `gemini-3.5-flash-lite` | [i18n/chatbot.md](./i18n/chatbot.md) |
| 4 | `i18n` | `i18n:common` | UI i18n `common` (171 keys) | 0 | 0 | 0 | 0 | **0** | `gemini-3.5-flash-lite` | [i18n/common.md](./i18n/common.md) |
| 5 | `i18n` | `i18n:heritage` | UI i18n `heritage` (18 keys) | 0 | 0 | 0 | 0 | **0** | `gemini-3.5-flash-lite` | [i18n/heritage.md](./i18n/heritage.md) |
| 6 | `i18n` | `i18n:home` | UI i18n `home` (75 keys) | 0 | 0 | 0 | 0 | **0** | `gemini-3.5-flash-lite` | [i18n/home.md](./i18n/home.md) |
| 7 | `i18n` | `i18n:keChuyen` | UI i18n `keChuyen` (44 keys) | 0 | 0 | 0 | 0 | **0** | `gemini-3.5-flash-lite` | [i18n/keChuyen.md](./i18n/keChuyen.md) |
| 8 | `functional` | `/chat` | Trợ lý Deep Culture \| Deep Culture | 0 | 3 | 0 | 0 | **3** | `gemini-3.5-flash-lite` | [functional/chat.md](./functional/chat.md) |
