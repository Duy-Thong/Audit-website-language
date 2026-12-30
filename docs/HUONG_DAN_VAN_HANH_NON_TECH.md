# Hướng Dẫn Vận Hành Audit Đa Ngôn Ngữ Dành Cho Non-Tech (Chỉ Dùng AGY)

Tài liệu này gom **toàn bộ quy trình từ lúc mới clone repo đến lúc bàn giao bug cho Dev** vào **1 nơi duy nhất**.  
Bạn **không cần biết lập trình, không cần tự sửa code hay nhớ lệnh** — chỉ cần mở thư mục repo này trong AGY và **copy-paste đúng câu lệnh (prompt)** tương ứng bên dưới để giao cho AGY làm.

---

## Phần 1: Cài đặt môi trường ban đầu (Chỉ làm 1 lần sau khi clone repo)

1. Mở thư mục dự án `Audit-website-language` trong AGY.
2. Copy-paste câu sau gửi cho AGY:

```text
Hãy kiểm tra môi trường giúp tôi:
1. Kiểm tra máy đã cài Python 3.10+ và Git chưa.
2. Cài đặt các thư viện cần thiết từ file `docs/requirements.txt` (`pip install -r docs/requirements.txt`).
3. Chạy thử `python scripts/agy/sync_status.py` để xác nhận mọi thứ hoạt động bình thường rồi báo lại cho tôi.
```

> Nếu máy chưa có Python hoặc Git, AGY sẽ báo rõ để bạn cài (hoặc hướng dẫn từng bước).

---

## Phần 2: Các tình huống sử dụng hằng ngày (Copy-paste giao cho AGY)

### Tình huống 1 — Kiểm tra tiến độ hiện tại (đã làm tới đâu, còn gì mới chưa)
```text
Hãy chạy `python scripts/agy/sync_status.py` và tóm tắt ngắn gọn cho tôi bằng tiếng Việt:
- Hiện đã có bao nhiêu ngôn ngữ và bao nhiêu trang trên web?
- Phần `i18n`, `functional`, và `articles` còn phần nào chưa review không?
```

---

### Tình huống 2 — Web vừa thêm bài viết mới hoặc thêm ngôn ngữ mới
*(Hệ thống tự phát hiện ngôn ngữ mới, tự bỏ qua trang cũ đã tải và bài/ngôn ngữ cũ đã review — không cần sửa code. **Làm đúng tuần tự 4 bước 2A → 2B.1 → 2B.2 → 2C rồi mới sang Tình huống 3 để Merge.**)*

**Bước 2A — Kéo dữ liệu mới & tạo danh sách cần làm:**
```text
Hãy chạy `python scripts/run_crawl_and_prepare.py` để tự phát hiện ngôn ngữ mới, cào dữ liệu mới, bóc tách JSON và tạo `scripts/agy/batches.json` (chỉ gồm phần mới chưa review).
Sau đó báo cho tôi biết: có bao nhiêu ngôn ngữ mới, bao nhiêu bài mới, và Phase 1 / Phase 2 / Phase 3b còn bao nhiêu việc.
```

**Bước 2B.1 — Chạy Phase 1 (`i18n`), Phase 2 (`functional`) và Phase 3a (`articles_hard_check`):**
```text
Hãy tạo thư mục đợt mới `audit-reports/agy_<YYYYMMDD_HHMMSS>/all-bugs/` (hoặc dùng tiếp thư mục đợt mới đang làm dở nếu có) và thực hiện:
1. Phase 1 (`i18n`): đọc `data/crawl_and_review_status.json`, review `vi` với các ngôn ngữ mới trong `data/i18n/*.json`, lưu vào `i18n_issues.json` trong thư mục đợt mới.
2. Phase 2 (`functional`): review `vi` với các ngôn ngữ mới trên 9 trang `data/functional/by-slug/*.json`, lưu vào `functional_issues.json` trong thư mục đợt mới.
3. Phase 3a (`articles_hard_check`): quét các bài/ngôn ngữ mới để tách các bài redirect (`0` blocks) hoặc chưa dịch (`>=5` đoạn tiếng Việt) ra `articles_hard_check.json`.
4. Mọi item trong `i18n_issues.json` và `functional_issues.json` phải đúng chuẩn `1` item = `1` `locale` đơn, `suggestion` CHỈ chứa bản dịch thay thế trực tiếp.
```

**Bước 2B.2 — Chạy Phase 3b (Review ngữ nghĩa bài viết theo `batches.json` — BẮT BUỘC làm xong trước khi qua 2C/Merge):**
```text
Hãy đọc `scripts/agy/HANDOFF.md` và skill `normalize-suggestions`, sau đó chạy Phase 3b cho TOÀN BỘ các batch trong `scripts/agy/batches.json`:
1. Chia theo từng wave (~8–10 `self` subagent song song/wave), mỗi subagent đọc trực tiếp `data/articles/by-slug/<file>` và CHỈ đối chiếu `vi` với đúng các ngôn ngữ liệt kê trong `item["locales"]` (bỏ qua ngôn ngữ cũ đã review).
2. Bỏ qua/tách riêng phần thẻ đề xuất cuối trang ("ĐỊA ĐIỂM GẦN ĐÂY", "CÁC ĐỊA ĐIỂM KHÁC", "BÀI VIẾT LIÊN QUAN") và bỏ qua `description` nếu bản `vi` bị cắt `...`.
3. Ghi kết quả từng batch ra đĩa sau mỗi wave để không mất dữ liệu.
4. Khi chạy xong 100% các batch: xuất `articles_semantic_issues.json` và `recommendation_cards_issues.json` (đã gộp trùng) vào đúng thư mục `audit-reports/agy_<YYYYMMDD_HHMMSS>/all-bugs/` của đợt này.
5. Chạy `python scripts/agy/validate_all_bugs.py --dir audit-reports/agy_<YYYYMMDD_HHMMSS>/all-bugs` xác nhận `[PASS]` cả 4 file, rồi commit và push lên `main` để chuẩn bị cho Bước 2C.
```

> **Lưu ý quan trọng:** Chỉ chuyển sang **Bước 2C** khi **Bước 2B.2 đã chạy xong 100% các batch** và trong `audit-reports/agy_<YYYYMMDD_HHMMSS>/all-bugs/` đã có đủ các file `i18n_issues.json`, `functional_issues.json`, `articles_hard_check.json`, `articles_semantic_issues.json`, `recommendation_cards_issues.json` (nếu có lỗi thẻ đề xuất).

**Bước 2C — Phản biện chéo độc lập (Chống sót lỗi & báo nhầm, lặp 2–3 vòng trước khi gộp):**
*(Mở **Gemini Neon** hoặc **1 cuộc trò chuyện AGY mới hoàn toàn** để đảm bảo góc nhìn độc lập, không bị "tự chấm bài mình".)*

1. **Gửi cho Gemini Neon (hoặc phiên AGY mới)** kèm link repo GitHub và tên thư mục đợt mới vừa chạy:
```text
Hãy clone repo <LINK_GITHUB_REPO> và đóng vai QA độc lập kiểm tra kết quả đợt mới tại `audit-reports/agy_<YYYYMMDD_HHMMSS>/all-bugs/` bằng cách đối chiếu trực tiếp với dữ liệu gốc trong `data/` (`i18n/`, `functional/by-slug/`, `articles/by-slug/`), tuyệt đối không đoán mò.

Xuất cho tôi 1 file Excel (.xlsx) gồm 2 sheet:
1. `Diem_Sai`: các dòng báo sai (False Positive), lệch chỉ số `blocks[i]`/`headings[i]`, `suggestion` rỗng/NO-OP/cắt `...`/còn câu hướng dẫn, hoặc sai format `1` item = `1` `locale`.
2. `Diem_Thieu`: các lỗi thật còn sót trong `data/` (chưa dịch, sót chữ Việt có dấu ngoài ngoặc trong `ja`/`ko`/`zh`, sót Hanzi ngoài ngoặc trong `ko`, lẫn tiếng Anh/không dấu, sai nghĩa rõ ràng).
```

2. **Tải file Excel đó về, ném lại cho AGY trong máy bạn** kèm câu sau:
```text
Đây là file phản biện chéo từ QA độc lập (`<ĐƯỜNG_DẪN_FILE_EXCEL>`).
Hãy kiểm chứng ngược từng dòng trong `Diem_Sai` và `Diem_Thieu` với dữ liệu gốc trong `data/` (loại trừ các trường hợp hợp lệ như số hiệu văn bản `QĐ-...`, chú thích trong ngoặc `(...)`, lỗi kỹ thuật Unicode NFD).
Cập nhật lại `audit-reports/agy_<YYYYMMDD_HHMMSS>/all-bugs/`, chạy `validate_all_bugs.py`, rồi commit và push lên `main`.
```

> **Lặp lại Bước 2C khoảng 2–3 vòng** (gửi lại cho Gemini Neon kiểm tra sau khi AGY fix) cho đến khi QA độc lập đánh giá dữ liệu đã sạch và ổn, **rồi mới chuyển sang Tình huống 3 để gộp vào `audit-reports/all-bugs/`**.

---

### Tình huống 3 — Chốt trạng thái, gộp bản tổng cho Dev & đẩy lên Git
Sau khi vòng phản biện chéo (Bước 2C) đã xác nhận đợt mới ổn, copy-paste câu sau:

```text
Hãy kiểm tra và gộp kết quả đợt mới giúp tôi:
1. Chạy `python scripts/agy/validate_all_bugs.py --dir audit-reports/agy_<THƯ_MỤC_ĐỢT_MỚI>/all-bugs` để đảm bảo 0 lỗi format.
2. Chạy `python scripts/agy/mark_reviewed.py --from-batches` (và đánh dấu i18n/functional nếu có) vào `scripts/agy/review_state.json`.
3. Chạy `python scripts/agy/merge_all_bugs.py` để gộp tất cả các đợt vào `audit-reports/all-bugs/`.
4. Chạy `python scripts/agy/validate_all_bugs.py --dir audit-reports/all-bugs` xác nhận PASS toàn bộ.
5. Commit và push toàn bộ lên `main`.
```

---

### Tình huống 4 — Kiểm chứng lại sau khi Dev báo đã sửa lỗi trên web / CMS
```text
Dev báo đã sửa lỗi ở <TÊN_TRANG_HOẶC_CHỨC_NĂNG> (ví dụ: sửa từ điển i18n, hoặc sửa trang `/tet-viet-2027`).
- Nếu Dev sửa trang/bài viết: hãy xóa file HTML cache cũ của route đó trong `data/pages/` rồi chạy lại `python scripts/run_crawl_and_prepare.py`.
- Nếu Dev chỉ sửa từ điển UI (`i18n`): chạy `python scripts/crawl/01_extract_i18n.py`.
Sau đó kiểm tra lại xem các lỗi cũ đã hết chưa và báo lại cho tôi.
```

---

## Phần 3: Giải thích thư mục (Để không bao giờ gửi nhầm file)

| Thư mục | Ý nghĩa | Ai dùng? |
|---|---|---|
| **`audit-reports/all-bugs/`** | **Thư mục tổng hợp cuối cùng** (đã gộp mọi đợt, sạch 100%). | **Gửi link thư mục này cho Dev** để fix toàn bộ lỗi. |
| `audit-reports/agy_<ngày_giờ>/all-bugs/` | Kết quả **riêng của 1 lần chạy mới** (để dễ rà soát trước khi gộp). | Người kiểm thử xem lại đợt mới trước khi merge. |
| `data/` | Dữ liệu web đã tải và bóc tách (`i18n`, `functional`, `articles`, `pages`). | Hệ thống & AGY tự đọc (không cần mở tay). |
| `scripts/` | Bộ script tự động hóa (cào, kiểm tra trạng thái, validate, merge). | AGY tự chạy theo lệnh ở Phần 2. |
| `docs/` | Chứa tài liệu hướng dẫn này, `PLAYBOOK.md`, và `requirements.txt`. | Người vận hành xem quy trình. |

---

## Phần 4: Tài liệu tham khảo thêm
- [PLAYBOOK.md](./PLAYBOOK.md) — Kiến trúc chi tiết & bộ prompt gốc nếu cần dựng lại quy trình audit cho một website mới từ con số 0.
