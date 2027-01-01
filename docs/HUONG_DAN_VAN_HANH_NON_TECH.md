# Hướng Dẫn Vận Hành Đa Ngôn Ngữ Dành Cho Non-Tech

Tài liệu này gom **toàn bộ quy trình từ lúc mới clone repo đến lúc import xong bản dịch sạch** vào **1 nơi duy nhất**.  
Bạn **không cần biết lập trình** — chỉ cần mở repo trong AGY và **copy-paste đúng prompt** tương ứng bên dưới.

---

## Phần 1: Cài đặt môi trường (Chỉ làm 1 lần sau khi clone repo)

```text
Hãy kiểm tra môi trường giúp tôi:
1. Kiểm tra máy đã cài Python 3.10+ và Git chưa.
2. Cài đặt các thư viện cần thiết từ `docs/requirements.txt` (`pip install -r docs/requirements.txt`).
3. Chạy thử `python scripts/agy/validate_clean_data.py` để xác nhận mọi thứ hoạt động bình thường rồi báo lại cho tôi.
```

---

## Phần 2: Quy trình 4 bước (Khi có bài viết mới hoặc ngôn ngữ mới)

### Bước 1 — Cào dữ liệu mới, Extract & cập nhật `clean-data/`
```text
Hãy chạy `python scripts/run_crawl_and_prepare.py` để tự phát hiện ngôn ngữ mới (nếu có), cào dữ liệu mới và bóc tách JSON vào `data/`.
Sau đó chạy `python scripts/agy/build_clean_data.py` để cập nhật `clean-data/` và báo lại cho tôi biết có bao nhiêu bài/ngôn ngữ còn thiếu cần giao Gemini dịch.
```

---

### Bước 2 — Giao Gemini Web dịch thẳng từ `locales.vi`
Mở nhiều tab/tài khoản Gemini song song để chạy nhanh. Mỗi lần giao **2 batch** (khoảng 40 bài / 600 cặp) để giữ chất lượng cao nhất và không bị tràn context.

Copy-paste prompt sau cho mỗi tab Gemini (chỉ cần thay `[X]`, `[Y]` và số lượng batch tương ứng):

```text
KHÔNG mở trình duyệt để xem GitHub. Hãy dùng terminal thực hiện ngay các bước sau:

1. Clone repo về máy bằng lệnh:
   git clone --depth 1 https://github.com/Duy-Thong/Audit-website-language.git && cd Audit-website-language
   (Nếu thư mục đã tồn tại thì `cd Audit-website-language && git pull`).

2. Đọc hướng dẫn tại `scripts/agy/HANDOFF_CLEAN_CHECK.md` và danh sách bài trong `scripts/agy/clean_check_batches.json`.

3. Thực hiện dịch **Batch [X] đến Batch [Y]** (có thể chia nhiều agent chạy song song nếu hỗ trợ), tuân thủ 100% quy tắc trong `HANDOFF_CLEAN_CHECK.md`:
   - Chỉ đọc `locales.vi` (`title`, `description`, `h1`, `headings`, `blocks`), KHÔNG đọc bản dịch cũ, KHÔNG làm bước bắt lỗi.
   - 100% bản dịch phải do LLM tự đọc hiểu và dịch trực tiếp; TUYỆT ĐỐI KHÔNG dùng script Python, regex hay API dịch để sinh văn bản. Chỉ dùng Python ở bước cuối để ghi kết quả đã dịch ra file Excel.
   - `ko` thuần Hangul (không Hanzi), không lẫn hệ chữ hoặc sót dấu tiếng Việt ở các ngôn ngữ khác, giữ `...` nếu `vi.description` kết thúc bằng `...`.

4. Xuất kết quả ra file `clean_translations_batch_[X]_[Y].xlsx` đúng cấu trúc 2 sheet (`Clean_Translations` và `Review_Coverage`) như hướng dẫn trong `HANDOFF_CLEAN_CHECK.md`.
```

---

### Bước 3 — Tải `.xlsx` về `temp/`, Import & Kiểm tra chất lượng
Sau khi tải các file `.xlsx` từ Gemini về thư mục `temp/`, gửi cho AGY câu sau:

```text
Tôi vừa thêm file `.xlsx` mới vào `temp/`. Hãy giúp tôi:
1. Chạy thử `python scripts/agy/import_clean_translations.py <file.xlsx> --dry-run` để kiểm tra.
2. Nếu ổn, chạy import thật `python scripts/agy/import_clean_translations.py <file.xlsx>`.
3. Kiểm tra nhanh chất lượng dịch (không Hanzi trong `ko`, không sót dấu tiếng Việt, không ô trống, khớp cấu trúc `headings`/`blocks` với `vi` — nếu `vi.headings` rỗng mà còn sót `headings` cũ thì dọn về `[]`).
4. Chạy `python scripts/agy/validate_clean_data.py` và báo lại tiến độ các batch còn lại.
```

---

### Bước 4 — Commit & Push lên Git
Khi đã import xong các file Excel, bảo AGY:

```text
Hãy `git add` toàn bộ `clean-data/`, `scripts/agy/review_state.json` và các file `temp/clean_translations_batch_*.xlsx`, rồi commit và push lên `main`.
```

---

## Phần 3: Giải thích thư mục

| Thư mục | Ý nghĩa |
|---|---|
| **`clean-data/`** | **Dữ liệu sạch cuối cùng** (`articles/`, `functional/`, `i18n/`) đã đủ 16 ngôn ngữ để nạp lại vào web/CMS. |
| **`temp/`** | Chứa các file Excel `.xlsx` dịch từ Gemini. |
| **`data/`** | Dữ liệu HTML và JSON thô cào từ website gốc. |
| **`scripts/`** | Bộ script cào (`crawl/`), build/import/validate (`agy/`), và `run_crawl_and_prepare.py`. |
| **`docs/`** | Chứa tài liệu hướng dẫn này, `PLAYBOOK.md`, và `requirements.txt`. |
