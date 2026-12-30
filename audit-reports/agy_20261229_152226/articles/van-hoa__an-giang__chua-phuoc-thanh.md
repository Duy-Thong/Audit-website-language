# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/an-giang/chua-phuoc-thanh`

- **Route:** `/van-hoa/an-giang/chua-phuoc-thanh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/chua-phuoc-thanh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__an-giang__chua-phuoc-thanh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/an-giang/chua-phuoc-thanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/an-giang/chua-phuoc-thanh | 🟠 HIGH | 2 | 1 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/an-giang/chua-phuoc-thanh | 🔵 LOW | 2 | 0 | 0 | 2 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/an-giang/chua-phuoc-thanh | 🔵 LOW | 1 | 0 | 0 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/chua-phuoc-thanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/an-giang/chua-phuoc-thanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/an-giang/chua-phuoc-thanh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[9]` | tái hiện Tháp Rùa, chùa Một Cột, vịnh Hạ Long và hòn Phụ Tử. | 亀塔、一柱寺、ハロン湾、夫婦岩を再現した白い石の模型も製作されています。 | `cultural_term_error` | Dịch sai địa danh Hòn Phụ Tử (cha con) thành '夫婦岩' (đá vợ chồng). | 父子岩（ホン・フー・トゥ） |
| `ja` | 🔵 LOW | `title` | Chùa Phước Thành - An Giang \| Deep Culture | フオックタイン寺 - アンザン省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `blocks[9]` | tái hiện Tháp Rùa, chùa Một Cột | 탑거북, 일주사, 하롱베이, 부자섬을 재현한 | `unnatural_phrasing` | Ngược trật tự từ tiếng Hàn ('탑거북' thay vì '거북탑'). | 거북탑 |
| `ko` | 🔵 LOW | `title` | Chùa Phước Thành - An Giang \| Deep Culture | 프억타인 사원 - 안장 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `zh` | 🔵 LOW | `blocks[5]` | trước thuộc xã Bình Phước Xuân, huyện Chợ Mới | 此前属新市县的平福春社 | `mistranslated` | Dịch nghĩa đen địa danh 'huyện Chợ Mới' thành '新市县'. | 此前属Chợ Mới县的平福春社 |
