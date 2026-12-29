# Deep Culture (`v3-deepculture.vercel.app`) — i18n & Full-Site Language Audit

Lưu trữ toàn bộ dữ liệu trích xuất (không thao tác trình duyệt) và báo cáo kiểm thử ngôn ngữ cho **8 ngôn ngữ** (`vi`, `en`, `ja`, `ko`, `zh`, `fr`, `de`, `es`) của `https://v3-deepculture.vercel.app/`.

## Cấu trúc thư mục

- `data/i18n/` — 8 file JSON từ điển i18n (`messages`) trích xuất từ `LanguageProvider` (`723` keys/ngôn ngữ).
- `data/pages/<locale>/` — Toàn bộ `675` routes × `8` locales = `5.400` file HTML riêng biệt (gồm `16` trang chức năng/bài viết và `659` trang `/van-hoa/*` từ `sitemap.xml`).
- `data/chunks/` — `30` file JS chunks tĩnh từ `/_next/static/chunks/`.
- `data/routes.json` — Danh sách `675` routes duy nhất đã khám phá.
- `data/hardcoded_js_strings.json` — Danh sách chuỗi tiếng Việt hardcode trong JS chunks.
- `data/download_manifest.json` — Thống kê HTTP status khi tải `5.400` trang.
- `reports/` — Báo cáo Markdown tổng hợp ([summary.md](./reports/summary.md)) và báo cáo chi tiết cho từng ngôn ngữ (`vi.md`, `en.md`, `ja.md`, `ko.md`, `zh.md`, `fr.md`, `de.md`, `es.md`).
- `scripts/` — Bộ script Python tự động hóa trích xuất, tải trang và kiểm thử ngôn ngữ.
