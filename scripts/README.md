# Hướng dẫn Sử dụng Bộ Script Audit Ngôn ngữ (`scripts/`)

Thư mục này chứa toàn bộ các script Python phục vụ việc trinh sát, thu thập dữ liệu, bóc tách nội dung và kiểm thử ngôn ngữ tự động cho `https://v3-deepculture.vercel.app/` (không cần thao tác trình duyệt).

> **Yêu cầu môi trường**: Python 3.10+ (chỉ dùng thư viện chuẩn và `urllib3` cho tải song song tốc độ cao). Chạy tất cả lệnh từ thư mục gốc của repo.

---

## Thứ tự chạy toàn bộ Pipeline

```bash
python3 scripts/extract_i18n.py
python3 scripts/discover_and_chunks.py
python3 scripts/download_all_pages.py
python3 scripts/scan_js_chunks.py
python3 scripts/extract_articles.py
python3 scripts/audit_languages.py
```

---

## Chi tiết từng Script

| # | Script | Mục đích | Đầu vào | Đầu ra |
|---|---|---|---|---|
| 1 | `extract_i18n.py` | Fetch HTML của 8 locale (`/vi`, `/en`, `/ja`, `/ko`, `/zh`, `/fr`, `/de`, `/es`), parse luồng RSC `self.__next_f.push(...)` truyền vào `LanguageProvider` để tách bộ từ điển `messages` JSON. | `https://v3-deepculture.vercel.app/<locale>` | `data/i18n/<locale>.json` (8 files, `723` keys/file) |
| 2 | `discover_and_chunks.py` | Đọc `sitemap.xml`, crawl các liên kết nội bộ từ các trang chức năng chính, tổng hợp danh sách toàn bộ route duy nhất và tải các file JS chunks tĩnh (`/_next/static/chunks/*.js`). | `sitemap.xml` + HTML các trang chức năng | `data/routes.json`, `data/chunks/*.js` |
| 3 | `download_all_pages.py` | Tải toàn bộ `675` routes × `8` locales = `5.400` trang HTML bằng `urllib3` connection pooling (hỗ trợ resume nếu file đã tồn tại). | `data/routes.json` | `data/pages/<locale>/**/*.html`, `data/download_manifest.json` |
| 4 | `scan_js_chunks.py` | Quét toàn bộ JS chunks để tìm các chuỗi tiếng Việt bị **hardcode** trực tiếp trong code frontend mà không đi qua `messages` JSON. | `data/chunks/*.js`, `data/i18n/vi.json` | `data/hardcoded_js_strings.json` |
| 5 | `extract_articles.py` | Bóc tách nội dung sạch (`url`, `title`, `description`, `h1`, `headings`, `blocks`) từ thẻ `<main>` của toàn bộ `666` bài viết (`/van-hoa/*` và `/ke-chuyen/bai-viet/*`) trên cả 8 ngôn ngữ. | `data/pages/<locale>/...`, `data/routes.json` | `data/articles/by-locale/<locale>.json` (8 files) và `data/articles/by-slug/<slug>.json` (666 files) |
| 6 | `audit_languages.py` | Đối chiếu từ điển i18n (`vi` vs `<locale>`), kiểm tra metadata (`<html lang>`, `<title>`, `<meta description>`), phát hiện text tiếng Việt bị sót trên cả trang chức năng lẫn `/van-hoa/*`, và xuất báo cáo Markdown chi tiết kèm URL thực tế. | `data/i18n/*.json`, `data/pages/`, `data/routes.json`, `data/hardcoded_js_strings.json`, `data/download_manifest.json` | `reports/summary.md` và 8 file `reports/<locale>.md` |
