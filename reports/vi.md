# Báo cáo Kiểm thử Ngôn ngữ: Tiếng Việt (vi)

## 1. Tổng quan

- **URL gốc kiểm thử**: `https://v3-deepculture.vercel.app/vi` (so sánh với `https://v3-deepculture.vercel.app/vi`)
- **Từ điển i18n (`data/i18n/vi.json`)**: `723/723` keys
- **Lỗi i18n JSON**: Critical: **0** | Major: **0** | Minor: **0**
- **Trang chức năng (`16` routes)**: **0/16** trang có vấn đề ngôn ngữ/metadata
- **Trang `/van-hoa/*` (`659` routes)**: Đã tải **659/659** (Redirect 307/308: **0**). Số trang lẫn tiếng Việt: **0** (trong đó `<title>` tiếng Việt: **0**)

## 2. Chi tiết Lỗi trên các Trang Chức năng (kèm URL & So sánh `vi` vs `vi`)

_Tất cả 16 trang chức năng ở `vi` đều HTTP 200 và khớp `<html lang="vi">`._

## 3. So sánh Từ điển i18n (`data/i18n/vi.json` vs `data/i18n/vi.json`)

### 3.1 Lỗi Critical (rỗng / lệch placeholder) (0)

_Không có lỗi._

### 3.2 Lỗi Major (thiếu key / chưa dịch / lệch thẻ HTML / sót tiếng Việt) (0)

_Không có lỗi._

### 3.3 Lỗi Minor (fallback tiếng Anh / khoảng trắng kép / dấu câu) (0)

_Không có lỗi._

