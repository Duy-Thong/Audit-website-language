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
*(Hệ thống tự phát hiện ngôn ngữ mới, tự bỏ qua trang cũ đã tải và bài/ngôn ngữ cũ đã review — không cần sửa code.)*

**Bước 2A — Kéo dữ liệu mới & tạo danh sách cần làm:**
```text
Hãy chạy `python scripts/run_crawl_and_prepare.py` để tự phát hiện ngôn ngữ mới, cào dữ liệu mới, bóc tách JSON và tạo `scripts/agy/batches.json` (chỉ gồm phần mới chưa review).
Sau đó báo cho tôi biết: có bao nhiêu ngôn ngữ mới, bao nhiêu bài mới, và Phase 1 / Phase 2 / Phase 3b còn bao nhiêu việc.
```

**Bước 2B — Bảo AGY review phần mới (lưu riêng ra thư mục mới để bạn kiểm tra trước):**
```text
Hãy đọc `scripts/agy/HANDOFF.md` và skill `normalize-suggestions`:
1. Tạo thư mục đợt mới `audit-reports/agy_<YYYYMMDD_HHMMSS>/all-bugs/`.
2. Chạy Phase 1 (`i18n` các ngôn ngữ mới) và Phase 2 (`functional` các ngôn ngữ mới), lưu vào thư mục đợt mới đó.
3. Chạy Phase 3a (quét bài chưa dịch/redirect) và Phase 3b (dùng `self` subagent đọc `scripts/agy/batches.json`, CHỈ review đúng các `locales` được liệt kê cho từng bài, bỏ qua phần đã review).
4. Đảm bảo 100% file JSON theo chuẩn: `1` item = `1` `locale` đơn, `suggestion` CHỈ chứa bản dịch thay thế trực tiếp (không câu hướng dẫn, không NO-OP, không cắt `...`).
5. Sau khi xong, đẩy kết quả đợt mới lên GitHub (`git add`, `commit`, `push`) để bước phản biện độc lập clone về kiểm tra được.
```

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
