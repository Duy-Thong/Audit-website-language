# Báo cáo Audit AGY — Đợt `agy_20261229_152226` (Giai đoạn 1: i18n)

- **Thời gian tạo:** 2026-12-29 15:22:26 (UTC+7)
- **Phạm vi:** Giai đoạn 1 — 7 nhóm `i18n` (`723` UI keys × `7` ngôn ngữ)

| Nhóm i18n | Số keys | Tổng lỗi | CRITICAL | HIGH | MEDIUM | LOW | Chi tiết |
|---|---:|---:|---:|---:|---:|---:|---|
| `common` | 171 | 16 | 0 | 9 | 7 | 0 | [i18n/common.md](i18n/common.md) |
| `home` | 75 | 21 | 0 | 21 | 0 | 0 | [i18n/home.md](i18n/home.md) |
| `vanHoa` | 162 | 5 | 0 | 0 | 3 | 2 | [i18n/vanHoa.md](i18n/vanHoa.md) |
| `restore` | 159 | 116 | 0 | 113 | 3 | 0 | [i18n/restore.md](i18n/restore.md) |
| `keChuyen` | 44 | 0 | 0 | 0 | 0 | 0 | [i18n/keChuyen.md](i18n/keChuyen.md) |
| `chatbot` | 94 | 3 | 0 | 3 | 0 | 0 | [i18n/chatbot.md](i18n/chatbot.md) |
| `heritage` | 18 | 0 | 0 | 0 | 0 | 0 | [i18n/heritage.md](i18n/heritage.md) |
| **Tổng cộng** | **723** | **161** | **0** | **146** | **13** | **2** | |

### Phát hiện chính ở Giai đoạn 1 (`i18n`)
1. **Lỗi hệ thống ở `fr`, `de`, `es` (nhóm `restore`, `home`, `common`, `chatbot`):** Các bản dịch tiếng Pháp, Đức, Tây Ban Nha vẫn giữ thuật ngữ cũ (*Restauration / Restaurierung / Restauración* — "phục chế bằng AI") trong khi bản gốc tiếng Việt (cùng `en`, `ja`, `ko`, `zh`) đã chuyển sang **"Dòng chảy thời gian / Đối chiếu ảnh xưa - nay"**.
2. **`common.header.languageSoon` lệch nghĩa trên cả 7 ngôn ngữ:** Bản `vi` ghi *"Phiên bản V3 đang ưu tiên tiếng Việt, đa ngôn ngữ sẽ mở lại sớm"*, nhưng cả 7 ngôn ngữ ngoại lại dịch thành *"Đã hỗ trợ đa ngôn ngữ qua bộ chuyển ngôn ngữ"*.
3. **`vanHoa.detail.introPlaceHeading` (`fr`, `de`, `es`) & 2 `aria-label` (`ja`):** Thiếu đồng nhất nhẹ (`À propos de {name}` / `Über {name}` / `Acerca de {name}` so với `{name}` ở 5 ngôn ngữ còn lại).

---

## File JSON tổng hợp (khuyên dùng để xử lý/fix tự động)

- **i18n:** [i18n_issues.json](i18n_issues.json) (158 dòng lỗi)
- **Functional:** [functional_issues.json](functional_issues.json) (210 dòng lỗi)
- **Articles (3a + 3b + thẻ đề xuất đã gộp trùng):** [articles_issues.json](articles_issues.json)
- **Hard-check bài viết (3a):** [articles_hard_check.json](articles_hard_check.json) (1 redirect, 72 chưa dịch thân bài, 78 sót metadata, 51 sót 1–4 đoạn)
- **Hardcode tiếng Việt trong JS chunks:** [hardcoded_js_issues.json](hardcoded_js_issues.json) (20 chunks, 755 chuỗi)

## Giai đoạn 2: 9 Trang Chức Năng (`functional` × 7 ngôn ngữ)

| Route | Tổng lỗi | CRITICAL | HIGH | MEDIUM | LOW | Chi tiết |
|---|---:|---:|---:|---:|---:|---|
| `/chat` | 3 | 0 | 3 | 0 | 0 | [functional/chat.md](functional/chat.md) |
| `/van-hoa` | 0 | 0 | 0 | 0 | 0 | [functional/van-hoa.md](functional/van-hoa.md) |
| `/cong-dong/khoanh-khac` | 14 | 14 | 0 | 0 | 0 | [functional/cong-dong__khoanh-khac.md](functional/cong-dong__khoanh-khac.md) |
| `/hoc-tieng-viet` | 35 | 35 | 0 | 0 | 0 | [functional/hoc-tieng-viet.md](functional/hoc-tieng-viet.md) |
| `/dong-chay-thoi-gian` | 45 | 0 | 45 | 0 | 0 | [functional/dong-chay-thoi-gian.md](functional/dong-chay-thoi-gian.md) |
| `/ke-chuyen` | 28 | 28 | 0 | 0 | 0 | [functional/ke-chuyen.md](functional/ke-chuyen.md) |
| `/` | 328 | 322 | 6 | 0 | 0 | [functional/home.md](functional/home.md) |
| `/tet-viet-2027` | 231 | 231 | 0 | 0 | 0 | [functional/tet-viet-2027.md](functional/tet-viet-2027.md) |
| `/cong-dong` | 258 | 231 | 27 | 0 | 0 | [functional/cong-dong.md](functional/cong-dong.md) |
| **Tổng Giai đoạn 2** | **942** | **861** | **81** | **0** | **0** | |

### Phát hiện chính ở Giai đoạn 2 (`functional`)
1. **Chưa dịch nội dung SSR trên 5 trang chức năng (`CRITICAL`):** `/cong-dong`, `/cong-dong/khoanh-khac`, `/hoc-tieng-viet`, `/tet-viet-2027`, các tiêu đề bài viết trên `/ke-chuyen`, và các thẻ Tết / Kể chuyện ở nửa dưới trang chủ `/` vẫn hiển thị nguyên tiếng Việt ở cả 7 ngôn ngữ ngoại.
2. **Fallback sai ngôn ngữ ở `/cong-dong` (`fr`, `de`, `es`):** 3 thẻ Tết (`Tết Nhà Mèo`, `Tết Nhà Bà`, `Sắc Việt`) bị rơi về tiếng Anh thay vì Pháp/Đức/Tây Ban Nha.
3. **Lỗi thuật ngữ cũ ở `fr`, `de`, `es` (`HIGH`):** Trang `/dong-chay-thoi-gian`, `/chat`, và `/` vẫn giữ từ ngữ cũ (*Restauration / Restaurierung / Restauración* — "phục dựng 3D/AI") thay vì **Dòng chảy thời gian / Ảnh xưa - nay**.

---

## Giai đoạn 3a: Quét Lọc Cứng 668 Bài Viết (`articles` × 7 ngôn ngữ)

- **Báo cáo chi tiết:** [articles_hard_check.md](articles_hard_check.md)
- **Thiếu trang dịch (`307` redirect / `0` blocks):** `1` bài
- **Chưa dịch thân bài (>= 5 đoạn hoặc >= 50%):** `72` bài
- **Sót `h1` / `title` / `description`:** `78` bài
- **Sót 1–4 đoạn nội dung:** `51` bài

---

## Giai đoạn 3b: Review Ngữ Nghĩa Bài Viết (Hoàn thành 667/667 bài (đã tách thẻ đề xuất): `667/667` bài)

- **Danh mục chi tiết:** [articles_semantic_index.md](articles_semantic_index.md)
- **Số bài có lỗi ngữ nghĩa/thuật ngữ:** `568` bài (`3134` lỗi: `703` HIGH, `1704` MEDIUM, `727` LOW)
- **Lỗi phần thẻ đề xuất cuối trang (đã tách & gộp trùng):** [recommendation_cards_semantic.md](recommendation_cards_semantic.md) (`1603` lỗi duy nhất từ `3900` dòng lặp: `101` HIGH, `1356` MEDIUM, `146` LOW)
