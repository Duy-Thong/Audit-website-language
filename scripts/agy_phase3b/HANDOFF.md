# Bàn giao Giai đoạn 3b – review ngữ nghĩa 667 bài viết (AGY)

## Mục tiêu
Review bằng AI (không dùng script Gemini) chất lượng dịch của 667 bài viết, so bản `vi` với 7 locale (en, ja, ko, zh, fr, de, es).
Loại trừ bài redirect `van-hoa__dan-ca-quan-ho-bac-ninh-tieng-hat-giao-duyen-lam-nen-hon-cot-kinh-bac`.
Bài chưa dịch hoàn toàn đã có ở Giai đoạn 3a (`articles_hard_check.md`) nên bỏ qua ở 3b.

## Dữ liệu
- Bài: `data/articles/by-slug/<slug>.json` (7 locale + vi).
- Chia việc: `scripts/agy_phase3b/batches.json` = list 34 batch, mỗi batch 20 tên file (batch cuối ít hơn). Batch N dùng index N-1.
- Output: `audit-reports/agy_20261229_152226/` (`articles/<slug>.md`, `articles_semantic_index.md`, mục "Giai đoạn 3b" trong `INDEX.md`).
- Render: `scripts/agy_phase3b/render_articles.py` hàm `render_all(results_by_slug, reviewed_count, wave_label)`.
  Sửa đường dẫn trong file nếu cần (nó ghi vào thư mục audit-reports ở trên).
- Kết quả đã có: `scripts/agy_phase3b/wave_results.json` (dict slug -> list lỗi).

## Cách chạy
- **NGUYÊN TẮC BẮT BUỘC — KHÔNG DÙNG PYTHON/SCRIPT ĐỂ REVIEW:** Subagent **tuyệt đối không** viết script Python để lọc, quét regex, so độ dài mảng hay sinh JSON kết quả. Subagent **bắt buộc đọc trực tiếp** từng file JSON trong `data/articles/by-slug/` bằng `read_file` và tự đối chiếu ngữ nghĩa từng trường (`title`, `description`, `h1`, `headings`, `blocks`) giữa `vi` và 7 ngôn ngữ. (Python chỉ dùng ở bước cuối của coordinator để gộp các file JSON và chạy `render_articles.py`).
- **Chia nhỏ mỗi agent 4–5 bài:** Một batch 20 bài chia làm 4 sub-batch (mỗi sub-batch 5 bài) giao cho các `self` subagent (có quyền `read_file` + `write_file`; **không dùng `research`** vì `research` chỉ đọc) chạy song song để agent đủ ngữ cảnh đọc kỹ từng đoạn, không cắt góc.
- Mỗi agent bắt buộc **tự ghi kết quả ra file** `scratch/results/batch_N_<part>.json` (hoặc `batch_N.json` sau khi gộp) ngay khi làm xong (để lỡ agent chết/timeout giữa chừng thì vẫn còn file trên đĩa).
- Sau mỗi wave: gộp các file JSON trong `scratch/results/` vào `wave_results.json` -> `render_all(...)` -> `git add audit-reports && git commit && git pull --rebase origin main && git push origin main`.
- Slug có thể bị agent gắn đuôi `.json`; `render_all` tự bỏ.

## Prompt cho subagent (mẫu)
```
Bạn review chất lượng dịch cho website Deep Culture (văn hóa Việt Nam).
Đọc danh sách 5 bài được giao từ batch số N trong scripts/agy_phase3b/batches.json.
QUY TẮC BẮT BUỘC:
- KHÔNG dùng Python hay bất kỳ script nào để quét hoặc tạo kết quả. Phải dùng `read_file` đọc trực tiếp từng file trong `data/articles/by-slug/` và tự đọc đối chiếu nội dung tiếng Việt (`vi`) với 7 bản dịch `en`, `ja`, `ko`, `zh`, `fr`, `de`, `es` ở MỌI field (`title`, `description`, `h1`, `headings`, `blocks`...).
- Nếu `headings` hoặc `blocks` bị lệch số phần tử: KHÔNG chỉ ghi `length=X vs Y` rồi dừng; phải chỉ rõ phần tử nào bị thừa/thiếu/lặp (ví dụ: sót `h1` tiếng Việt + lặp tiêu đề dịch ở `headings[1]`) VÀ vẫn tiếp tục đọc rà toàn bộ thân bài bên dưới.
Tìm LỖI THẬT về ngữ nghĩa:
- sai tên địa danh/nhân vật, sai thuật ngữ văn hóa, sai lịch sử/ngày tháng/số liệu
- dịch sai nghĩa, thiếu/thừa ý, từ tiếng Việt sót giữa câu ngoại ngữ (vd: `DAI NGAN`, `arroz de nương`, `Xặng Bók`, `nứa`, `rượu cần`...), lệch mảng (kèm nguyên nhân cụ thể)
- sai ngữ pháp rõ (vd giống của "pagode" tiếng Pháp), trộn ký tự lạ (Latin có dấu + CJK, Hán lẫn Hàn)
KHÔNG báo: nội dung hoàn toàn chưa dịch (đã có ở 3a); tên riêng tiếng Việt giữ nguyên hợp lệ; khác biệt văn phong; quy ước UX như "(VI)", "100 %".
Mỗi lỗi gồm: `locale`, `field`, `vi_text`, `target_text` (mỗi cái <=120 ký tự), `severity` (`HIGH`/`MEDIUM`/`LOW`), `error_type`, `reason`, `suggestion`.
BẮT BUỘC ghi kết quả ra file `scratch/results/batch_N_<part>.json` dạng `{"batch": N, "part": "<part>", "articles": {"<slug>": [issues]}}` (bài không lỗi cho mảng rỗng `[]`) và chỉ trả lại thông báo đã ghi file xong.
```

## Trạng thái
| Hạng mục | Trạng thái |
|---|---|
| Batch 1–2 (40 bài) | Xong, đã commit (30 bài có lỗi, 89 lỗi) |
| Batch 3–14 | Đã chạy nhưng KẾT QUẢ MẤT -> chạy lại |
| Batch 15–24 | Đã chạy, không nhận được kết quả -> chạy lại |
| Batch 25–34 | Chưa chạy |

Còn lại: batch 3–34 (32 batch, ~627 bài) = khoảng 4 wave.

## Mẫu lỗi hay gặp (để agent chú ý)
Sai địa danh/nhân vật (xứ Nẫu, Sông Cầu, Kinh Bắc, Thục Phán); sai thuật ngữ (đàn đáy→đàn bầu, rượu cần→honey wine, Thỉnh/Hồi sắc); sai sử/ngày (Thiệu Trị→Tự Đức, tháng âm→dương, "khởi công"→"khánh thành"); "pagode" giống sai trong tiếng Pháp; trộn Latin+CJK ("Quán Sứ寺"); lệch index mảng.

## Cuối cùng
Cập nhật reviewed_count = 667, kiểm tra INDEX.md mục 3b, push, tổng kết số lượng theo severity.
