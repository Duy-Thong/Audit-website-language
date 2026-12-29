# Hướng dẫn Sử dụng Bộ Script (`scripts/`)

Thư mục này chứa 2 nhóm công cụ:
1. **Script cào & extract dữ liệu** từ `https://v3-deepculture.vercel.app/` (chạy local/VM, không cần trình duyệt).
2. **2 script AI Audit độc lập** (hoạt động đầy đủ cả khi repo **Private**, tự đọc `Colab Secrets` khi chạy trên Colab hoặc biến môi trường khi chạy local, tự động push báo cáo lên GitHub vào `audit-reports/<run_id>/`).

> **Yêu cầu môi trường (nhóm cào & extract)**: Python 3.10+ (chỉ dùng thư viện chuẩn và `urllib3`). Chạy lệnh từ thư mục gốc của repo.

---

## 1. Nhóm Script Cào & Extract dữ liệu

```bash
python3 scripts/extract_i18n.py
python3 scripts/discover_and_chunks.py
python3 scripts/download_all_pages.py
python3 scripts/scan_js_chunks.py
python3 scripts/extract_articles.py
```

| # | Script | Mục đích | Đầu vào | Đầu ra |
|---|---|---|---|---|
| 1 | `extract_i18n.py` | Fetch HTML của 8 locale (`/vi`, `/en`, `/ja`, `/ko`, `/zh`, `/fr`, `/de`, `/es`), parse luồng RSC `self.__next_f.push(...)` truyền vào `LanguageProvider` để tách bộ từ điển UI `messages` JSON. | `https://v3-deepculture.vercel.app/<locale>` | `data/i18n/<locale>.json` (8 files, `723` keys/file) |
| 2 | `discover_and_chunks.py` | Đọc `sitemap.xml`, crawl các liên kết nội bộ từ các trang chức năng chính, tổng hợp danh sách toàn bộ route duy nhất và tải các file JS chunks tĩnh (`/_next/static/chunks/*.js`). | `sitemap.xml` + HTML các trang chức năng | `data/routes.json`, `data/chunks/*.js` |
| 3 | `download_all_pages.py` | Tải toàn bộ `675` routes × `8` locales = `5.400` trang HTML bằng `urllib3` connection pooling (hỗ trợ resume nếu file đã tồn tại). | `data/routes.json` | `data/pages/<locale>/**/*.html`, `data/download_manifest.json` |
| 4 | `scan_js_chunks.py` | Extract sạch chuỗi tiếng Việt hardcode trong JS chunks client-side (decode `\xNN`/`\uNNNN`, lọc nhiễu code/regex). | `data/chunks/*.js`, `data/i18n/vi.json` | `data/hardcoded_js_strings.json`, `data/hardcoded/js_hardcoded.json` |
| 5 | `extract_articles.py` | Bóc tách nội dung sạch (`url`, `title`, `description`, `h1`, `headings`, `blocks`) từ thẻ `<main>` của toàn bộ `666` bài viết **và `9` trang chức năng chính** trên cả 8 ngôn ngữ. | `data/pages/<locale>/...`, `data/routes.json` | `data/articles/by-locale/*.json`, `data/articles/by-slug/*.json` (666), `data/functional/by-slug/*.json` (9) |

---

## 2. Nhóm AI Audit Toàn Website (`i18n` + `functional` + `articles`)

| # | File | Mục đích | Đầu ra (tự push lên GitHub) |
|---|---|---|---|
| 6 | `colab_audit_gemini.ipynb` | **Notebook Colab tự chứa 100% code (upload thẳng lên Colab, chạy tốt cả khi repo Private)** — dùng Gemini API (`gemini-3.5-flash-lite` → `3.1-flash-lite`), CPU thường, chỉ 1 ô bấm ▶ Play. | `audit-reports/gemini_YYYYMMDD_HHMMSS/` |
| 7 | `colab_audit_ollama.ipynb` | **Notebook Colab tự chứa 100% code (upload thẳng lên Colab, chạy tốt cả khi repo Private)** — dùng Ollama Local LLM trên GPU T4 / L4 / A100 (`--model auto`). | `audit-reports/ollama_YYYYMMDD_HHMMSS/` |
| 8 | `colab_llm_audit_articles_gemini.py` | Bản CLI chạy local/terminal cho Gemini API. | `audit-reports/gemini_YYYYMMDD_HHMMSS/` |
| 9 | `colab_llm_audit_articles.py` | Bản CLI chạy local/terminal cho Ollama. | `audit-reports/ollama_YYYYMMDD_HHMMSS/` |

### Cách 1 — Google Colab (Upload trực tiếp file `.ipynb`, hoạt động cả khi repo Private)
1. Trên Colab chọn **File → Upload notebook**, chọn `scripts/colab_audit_gemini.ipynb` (CPU thường) hoặc `scripts/colab_audit_ollama.ipynb` (bật GPU).
2. Bật `GITHUB_TOKEN` (và `GEMINI_API_KEY` cho bản Gemini) trong **Colab Secrets** (biểu tượng chìa khóa bên trái).
3. Chọn `SCOPE` (`all`, `i18n`, `functional`, hoặc `articles`) rồi bấm **Runtime → Run all** — toàn bộ code nằm sẵn bên trong file `.ipynb`, không tải raw URL nên không bao giờ lỗi khi repo Private. Mỗi đợt chạy sẽ tạo 1 folder mới (`audit-reports/<prefix>_YYYYMMDD_HHMMSS/`), chạy xong mới push **1 lần duy nhất** lên GitHub và không ghi đè các đợt chạy cũ.

### Cách 2 — Local / Terminal CLI
```bash
# Bản Gemini API (chạy xong push 1 lần vào folder mới)
export GEMINI_API_KEY="..."
export GITHUB_TOKEN="..."
python3 scripts/colab_llm_audit_articles_gemini.py --scope all

# Bản Ollama GPU local (chạy xong push 1 lần vào folder mới)
export GITHUB_TOKEN="..."
python3 scripts/colab_llm_audit_articles.py --scope all --model auto

# (Tuỳ chọn) Nếu muốn chạy tiếp vào một folder đã có mà không ghi đè file đã tạo:
python3 scripts/colab_llm_audit_articles_gemini.py --run-id latest
```
