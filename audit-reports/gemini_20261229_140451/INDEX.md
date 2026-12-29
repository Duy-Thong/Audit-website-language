# Tổng hợp Audit Đa ngôn ngữ Toàn Website (Gemini API)

- **Model chain**: `gemini-3.1-flash-lite, gemini-3.5-flash-lite`
- **Cập nhật lúc**: 2026-12-29 14:27:37 +07
- **Tổng số mục đã kiểm tra**: `3` (UI i18n: `3` nhóm / `37` lỗi | Trang chức năng: `0` trang / `0` lỗi | Bài viết: `0` bài / `0` lỗi)

| # | Loại | Route / Nhóm | Tiêu đề (VI) | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi | Model | Báo cáo chi tiết |
| :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| 1 | `i18n` | `i18n:common` | UI i18n `common` (171 keys) | 1 | 7 | 1 | 0 | **9** | `gemini-3.1-flash-lite` | [i18n/common.md](./i18n/common.md) |
| 2 | `i18n` | `i18n:vanHoa` | UI i18n `vanHoa` (162 keys) | 1 | 0 | 11 | 4 | **16** | `gemini-3.1-flash-lite` | [i18n/vanHoa.md](./i18n/vanHoa.md) |
| 3 | `i18n` | `i18n:home` | UI i18n `home` (75 keys) | 0 | 12 | 0 | 0 | **12** | `gemini-3.1-flash-lite` | [i18n/home.md](./i18n/home.md) |
