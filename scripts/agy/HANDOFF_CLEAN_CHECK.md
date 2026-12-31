# Handoff: Dịch Lại Sạch Toàn Bộ 727 Bài Từ `locales.vi` (`clean-data/articles/`)

Tài liệu này hướng dẫn phiên **Gemini / AGY** đọc trực tiếp nguồn tiếng Việt (`locales.vi`) trong `clean-data/articles/` và **dịch lại sạch hoàn chỉnh** sang các ngôn ngữ mục tiêu, **không đọc bản dịch cũ, không bắt lỗi** để tiết kiệm tối đa token và tránh sót lỗi cũ.

---

## 1. Danh sách Batch
- File batch: `scripts/agy/clean_check_batches.json`
- Quy mô: **40 batches**:
  - **Batch 1–7:** 140 bài đã chạy & import xong.
  - **Batch 8–37:** 587 bài × **đủ 15 ngôn ngữ** (**8,805** cặp bài–ngôn ngữ, dịch toàn bộ cả cũ lẫn phần trước đây chưa có).
  - **Batch 38–40:** 46 bài (**412** cặp còn thiếu của Batch 1–7 để dịch bù cho đủ 100%).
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
Bạn là chuyên gia dịch thuật văn hóa Việt Nam đa ngôn ngữ cho dự án Deep Culture.
Nhiệm vụ: Đọc `locales.vi` của từng bài trong `clean-data/articles/<file>` theo danh sách batch được giao trong `scripts/agy/clean_check_batches.json` và DỊCH THẲNG sang các ngôn ngữ liệt kê trong `item["locales"]`.

QUY TẮC BẮT BUỘC:
1. CHỈ đọc `locales.vi` (`title`, `description`, `h1`, `headings`, `blocks`). KHÔNG đọc các bản dịch cũ trong file và KHÔNG làm bước bắt lỗi để tiết kiệm token.
2. **CẤM DÙNG PYTHON / SCRIPT / API ĐỂ DỊCH:**
   - **100% bản dịch phải do chính LLM (bạn) tự đọc hiểu ngữ cảnh văn hóa Việt Nam và tự viết trực tiếp.**
   - **TUYỆT ĐỐI KHÔNG** viết script Python, hàm regex, từ điển ánh xạ, Google Translate/API dịch, hay bất kỳ logic tự động nào để dịch hoặc sinh văn bản.
   - Python (như `openpyxl` / `pandas`) **CHỈ** được phép dùng ở bước cuối cùng để ghi các chuỗi bạn đã tự dịch xong ra file `.xlsx`.
3. Dịch đầy đủ, chính xác ngữ nghĩa văn hóa Việt Nam, khớp 1-1 từng field (`title`, `description`, `h1`, `headings[i]`, `blocks[i]`):
   - Không bỏ sót đoạn nào (đặc biệt `blocks[4]`).
   - `ko`: thuần Hangul, tuyệt đối không dùng chữ Hán (Hanzi).
   - Không để lẫn ký tự sai hệ chữ hay sót từ phổ thông tiếng Việt chưa dịch.
   - Nếu `vi.description` bị cắt cụt kết thúc bằng `...`, dịch đúng phần đang có và giữ `...`, không tự bịa thêm ý.
   - Không chèn lời giải thích, không ngoặc kép thừa, không lỗi `**`.
4. **Xuất kết quả ra file Excel (`.xlsx`, ví dụ `clean_translations_batch_1_5.xlsx`)** — chỉ xuất file `.xlsx`, không chạy script Python:
   - Sheet 1 `Clean_Translations` gồm đúng các cột:
     `Batch | Slug | Route | Locale | Field | VI Text | Clean Translation`
     - `Field` **bắt buộc** dùng đúng ký hiệu để phân biệt trường đơn và phần tử mảng (đánh số từ `0` khớp với `locales.vi`):
       - Trường đơn: `title`, `description`, `h1`
       - Mảng `headings`: `headings[0]`, `headings[1]`, ..., `headings[M-1]`
       - Mảng `blocks`: `blocks[0]`, `blocks[1]`, ..., `blocks[N-1]`
     - `Clean Translation`: 100% chỉ chứa chuỗi bản dịch sạch hoàn chỉnh để nạp thẳng vào DB.
   - Sheet 2 `Review_Coverage` gồm:
     `Batch | Slug | Route | Translated Locales | Status`
```

---

## 4. Dành cho Dev / AGY (sau khi tải file `.xlsx` từ Gemini về)
1. Chạy thử để kiểm tra trước (dry-run):
   ```bash
   python3 scripts/agy/import_clean_translations.py <path_to_excel>.xlsx --dry-run
   ```
2. Nạp thẳng vào `clean-data/articles/` và cập nhật `review_state.json`:
   ```bash
   python3 scripts/agy/import_clean_translations.py <path_to_excel>.xlsx
   ```
3. Kiểm tra lại toàn bộ `clean-data/`:
   ```bash
   python3 scripts/agy/validate_clean_data.py
   ```
