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

## 2. Nhóm 2 Script AI Audit Độc lập (`i18n` + `functional` + `articles`)

| # | Script | Mục đích | Đầu vào (sparse-checkout bằng `GITHUB_TOKEN`) | Đầu ra (tự push lên GitHub) |
|---|---|---|---|---|
| 6 | `colab_llm_audit_articles_gemini.py` | Audit toàn site bằng **Gemini API** (`gemini-3.5-flash-lite` → auto fallback `gemini-3.1-flash-lite`), gom 7 ngôn ngữ/request, 12 RPM + backoff. Chạy CPU thường. | `data/i18n/`, `data/functional/by-slug/`, `data/articles/by-slug/` | `audit-reports/gemini_YYYYMMDD_HHMMSS/` (`INDEX.md`, `i18n/`, `functional/`, `articles/`) |
| 7 | `colab_llm_audit_articles.py` | Audit toàn site bằng **Ollama Local LLM** (`--model auto`: `qwen2.5:32b`/`14b`/`7b` theo VRAM). Chạy GPU T4 / L4 / A100. | `data/i18n/`, `data/functional/by-slug/`, `data/articles/by-slug/` | `audit-reports/ollama_YYYYMMDD_HHMMSS/` (`INDEX.md`, `i18n/`, `functional/`, `articles/`) |

### Cách chạy 1 — Google Colab (hoạt động cả khi repo Private)
1. Bật `GITHUB_TOKEN` (và `GEMINI_API_KEY` nếu dùng bản Gemini) trong **Colab Secrets** (biểu tượng chìa khóa bên trái).
2. Cài thư viện ở Cell 1:
   - Bản Gemini: `!pip -q install -U google-genai`
   - Bản Ollama (bật GPU T4/L4/A100): cài & bật `ollama serve` (xem hướng dẫn đầu file `colab_llm_audit_articles.py`).
3. Cell 2: **dán thẳng toàn bộ file `.py` vào cell rồi bấm ▶ Run** (script tự đọc Colab Secrets, tự clone/pull repo bằng `GITHUB_TOKEN` và tự push kết quả định kỳ lên GitHub).

### Cách chạy 2 — Local / Terminal CLI
```bash
# Bản Gemini API
export GEMINI_API_KEY="..."
export GITHUB_TOKEN="..."
python3 scripts/colab_llm_audit_articles_gemini.py --scope all --push-every 10

# Bản Ollama GPU local
export GITHUB_TOKEN="..."
python3 scripts/colab_llm_audit_articles.py --scope all --model auto --push-every 5

# Resume tiếp vào đúng subfolder gần nhất nếu bị tạm dừng:
python3 scripts/colab_llm_audit_articles_gemini.py --run-id latest
```
