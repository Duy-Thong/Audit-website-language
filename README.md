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
- `audit-reports/` — Thư mục riêng chứa các đợt báo cáo audit sâu bằng LLM theo thời gian chạy (`gemini_YYYYMMDD_HHMMSS/`, `ollama_YYYYMMDD_HHMMSS/`).
- `scripts/` — Bộ script Python & Notebook Colab 1-click ([xem hướng dẫn](./scripts/README.md)).

## Chạy Audit sâu trên Google Colab (1-Click, bấm Run all)

- **Gemini Flash-Lite (CPU thường, khuyên dùng):** [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Duy-Thong/Audit-website-language/blob/main/scripts/colab_audit_gemini.ipynb)
- **Ollama Local LLM (GPU T4 / L4 / A100):** [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Duy-Thong/Audit-website-language/blob/main/scripts/colab_audit_ollama.ipynb)
