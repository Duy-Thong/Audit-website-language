# Handoff: Dịch Sạch Từ `locales.vi` (`clean-data/articles/`)

Tài liệu này hướng dẫn phiên **Gemini / AGY** đọc trực tiếp nguồn tiếng Việt (`locales.vi`) trong `clean-data/articles/` và **dịch thẳng hoàn chỉnh** sang các ngôn ngữ mục tiêu, **không đọc bản dịch cũ, không bắt lỗi** để tiết kiệm tối đa token và tránh sót lỗi cũ.

---

## 1. Danh sách Batch
- File batch: `scripts/agy/clean_check_batches.json` (30 batches: Batch `1..29` gồm 20 bài/batch, Batch `30` gồm 15 bài).
- Khuyến nghị mỗi lần giao Gemini **2 batch** (~40 bài / 600 cặp) để giữ chất lượng ổn định; có thể mở nhiều tab/tài khoản chạy song song các batch không trùng nhau.
- Cấu trúc mỗi item trong batch:
  ```json
  {
    "file": "van-hoa__an-giang__chua-phuoc-thanh.json",
    "locales": ["en", "ja", "ko", "zh", "fr", "de", "es", "it", "ru", "th", "id", "lo", "ar", "cs", "pl"]
  }
  ```

---

## 2. Nguyên tắc dịch sạch (BẮT BUỘC)
Chỉ đọc `locales.vi` (`title`, `description`, `h1`, `headings`, `blocks`), **không đọc các locale khác trong file**, và dịch thẳng sang từng `loc` trong `item["locales"]`:

1. **Đủ 100% cấu trúc `vi`:** Giữ đúng số lượng `headings` và `blocks` (không bỏ sót `vi.blocks[4]` hay bất kỳ đoạn nào; riêng `blocks[0]` là tên tỉnh, dịch/phiên âm chuẩn theo từng ngôn ngữ).
2. **Không lẫn hệ chữ & không sót từ phổ thông tiếng Việt:**
   - `ko`: thuần Hangul, **không để chữ Hán (Hanzi)** dù trong hay ngoài ngoặc.
   - `th`, `lo`, `ar`, `ja`, `zh`: không để lẫn chữ Việt có dấu hoặc chữ Hán lạc hệ (như chữ Hán lọt vào `th`).
   - Dịch rõ nghĩa các từ văn hóa/ẩm thực/kiến trúc (`áo tứ thân`, `hầu đồng`, `sóc, vọng`, `nếp cái hoa vàng`, `mắm ruốc`, `bánh cuốn`, `cây đại`, `cửa thượng song hạ bản`...) theo đúng ngữ cảnh Việt Nam.
3. **Không tự bịa phần cuối `description`:** Nếu `vi.description` kết thúc bằng `...`, dịch đúng phần hiện có và giữ `...`, không tự suy diễn thêm câu ngoài nguồn.
4. **Sạch định dạng:** Không bọc ngoặc kép thừa (`「...」`, `«...»`), không để lỗi markdown `**` chưa đóng, không chèn ghi chú/prompt LLM vào bản dịch.

---

## 3. Prompt chuẩn giao cho Gemini

```text
KHÔNG mở trình duyệt để xem GitHub. Hãy dùng terminal thực hiện ngay các bước sau:

1. Clone repo về máy bằng lệnh:
   git clone --depth 1 https://github.com/Duy-Thong/Audit-website-language.git && cd Audit-website-language
   (Nếu thư mục đã tồn tại thì `cd Audit-website-language && git pull`).

2. Đọc hướng dẫn tại `scripts/agy/HANDOFF_CLEAN_CHECK.md` và danh sách bài trong `scripts/agy/clean_check_batches.json`.

3. Thực hiện dịch **Batch [X] đến Batch [Y]** (có thể chia nhiều agent chạy song song nếu hỗ trợ):
   - CHỈ đọc `locales.vi` (`title`, `description`, `h1`, `headings`, `blocks`) trong `clean-data/articles/<file>`. KHÔNG đọc bản dịch cũ và KHÔNG làm bước bắt lỗi.
   - **CẤM DÙNG PYTHON / SCRIPT / API ĐỂ DỊCH:** 100% bản dịch phải do chính LLM tự đọc hiểu ngữ cảnh văn hóa Việt Nam và tự viết trực tiếp. Python (`openpyxl`/`pandas`) CHỈ được dùng ở bước cuối cùng để ghi chuỗi đã dịch ra `.xlsx`.
   - Dịch đầy đủ, khớp 1-1 từng field (`title`, `description`, `h1`, `headings[i]`, `blocks[i]`).
   - `ko`: thuần Hangul, tuyệt đối không dùng chữ Hán (Hanzi).
   - Không để lẫn ký tự sai hệ chữ hay sót từ phổ thông tiếng Việt chưa dịch.
   - Nếu `vi.description` kết thúc bằng `...`, dịch đúng phần đang có và giữ `...`, không tự bịa thêm ý.
   - Không chèn lời giải thích, không ngoặc kép thừa, không lỗi `**`.

4. Xuất kết quả ra file `clean_translations_batch_[X]_[Y].xlsx` gồm đúng 2 sheet:
   - Sheet 1 `Clean_Translations`: `Batch | Slug | Route | Locale | Field | VI Text | Clean Translation`
     (`Field` dùng đúng `title`, `description`, `h1`, `headings[0..M-1]`, `blocks[0..N-1]`; `Clean Translation` chỉ chứa chuỗi bản dịch sạch).
   - Sheet 2 `Review_Coverage`: `Batch | Slug | Route | Translated Locales | Status`
```

---

## 4. Dành cho Dev / AGY (sau khi tải file `.xlsx` từ Gemini về `temp/`)
1. Chạy thử để kiểm tra trước (dry-run):
   ```bash
   python scripts/agy/import_clean_translations.py temp/<file>.xlsx --dry-run
   ```
2. Nạp thẳng vào `clean-data/articles/` và cập nhật `review_state.json`:
   ```bash
   python scripts/agy/import_clean_translations.py temp/<file>.xlsx
   ```
3. Kiểm tra lại toàn bộ `clean-data/`:
   ```bash
   python scripts/agy/validate_clean_data.py
   ```
