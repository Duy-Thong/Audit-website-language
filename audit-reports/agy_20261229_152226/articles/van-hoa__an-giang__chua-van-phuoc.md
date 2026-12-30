# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/an-giang/chua-van-phuoc`

- **Route:** `/van-hoa/an-giang/chua-van-phuoc`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/chua-van-phuoc
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__an-giang__chua-van-phuoc.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/an-giang/chua-van-phuoc | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/an-giang/chua-van-phuoc | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/an-giang/chua-van-phuoc | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/an-giang/chua-van-phuoc | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/chua-van-phuoc | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/an-giang/chua-van-phuoc | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/an-giang/chua-van-phuoc | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `blocks[5]` | trước đây là xã An Thạnh Trung, huyện Chợ Mới | 此前为新洲县安盛中社 | `mistranslated` | Dịch sai địa danh: huyện Chợ Mới bị dịch thành 新洲县 (huyện Tân Châu). | 此前为新市县（Chợ Mới）安盛中社 |
| `ko` | 🟡 MEDIUM | `description` | người dân xung quanh đến chiêm bái và cầu nguyện bình an | 인근 주민들이 참배와 기도을 위해 찾아오는 | `unnatural_phrasing` | Lỗi chính tả tiểu từ tiếng Hàn: dùng '기도을' thay vì '기도를'. | 인근 주민들이 참배와 기도를 위해 찾아오는 |
| `ja` | 🔵 LOW | `title` | Chùa Vạn Phước - An Giang \| Deep Culture | ヴァンフオック寺 - アンザン省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Vạn Phước - An Giang \| Deep Culture | 반프억 사원 - 안장 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
