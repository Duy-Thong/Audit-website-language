# Deep Culture (`v3-deepculture.vercel.app`) — i18n & Full-Site Language Audit

Lưu trữ toàn bộ dữ liệu trích xuất (không thao tác trình duyệt) và báo cáo kiểm thử ngôn ngữ cho **8 ngôn ngữ** (`vi`, `en`, `ja`, `ko`, `zh`, `fr`, `de`, `es`) của `https://v3-deepculture.vercel.app/`.

## Cấu trúc thư mục

- `data/i18n/` — 8 file JSON từ điển i18n (`messages`) trích xuất từ `LanguageProvider` (`723` keys/ngôn ngữ).
- `data/functional/by-slug/` — 9 trang chức năng chính đã bóc tách sạch trên cả 8 ngôn ngữ.
- `data/articles/by-slug/` — 666 bài viết (`/van-hoa/*` và `/ke-chuyen/bai-viet/*`) đã bóc tách sạch trên cả 8 ngôn ngữ.
- `data/pages/<locale>/` — Toàn bộ `675` routes × `8` locales = `5.400` file HTML gốc.
- `data/chunks/` — `30` file JS chunks tĩnh từ `/_next/static/chunks/`.
- `data/routes.json` — Danh sách `675` routes duy nhất đã khám phá.
- `data/hardcoded_js_strings.json` — Danh sách chuỗi tiếng Việt hardcode trong JS chunks.
- `data/download_manifest.json` — Thống kê HTTP status khi tải `5.400` trang.
- `reports/` — Báo cáo Markdown tổng hợp ([summary.md](./reports/summary.md)), báo cáo chi tiết 8 ngôn ngữ (`vi.md`..`es.md`) và bảng chuỗi JS hardcode ([hardcoded_js_strings.md](./reports/hardcoded_js_strings.md)).
- `audit-reports/` — Thư mục riêng chứa các đợt báo cáo audit sâu bằng AI theo thời gian chạy (`gemini_YYYYMMDD_HHMMSS/`, `ollama_YYYYMMDD_HHMMSS/`).
- `scripts/` — Bộ script cào/extract dữ liệu và 2 script AI Audit độc lập ([xem hướng dẫn](./scripts/README.md)).
