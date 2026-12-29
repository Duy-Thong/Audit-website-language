# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/an-giang/chua-phuoc-thanh`

- **Route:** `/van-hoa/an-giang/chua-phuoc-thanh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/chua-phuoc-thanh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__an-giang__chua-phuoc-thanh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/an-giang/chua-phuoc-thanh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/an-giang/chua-phuoc-thanh | 🟠 HIGH | 5 | 1 | 3 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/an-giang/chua-phuoc-thanh | 🟡 MEDIUM | 5 | 0 | 3 | 2 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/an-giang/chua-phuoc-thanh | 🟡 MEDIUM | 4 | 0 | 3 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/chua-phuoc-thanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/an-giang/chua-phuoc-thanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/an-giang/chua-phuoc-thanh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[9]` | tái hiện Tháp Rùa, chùa Một Cột, vịnh Hạ Long và hòn Phụ Tử. | 亀塔、一柱寺、ハロン湾、夫婦岩を再現した白い石の模型も製作されています。 | `cultural_term_error` | Dịch sai địa danh Hòn Phụ Tử (cha con) thành '夫婦岩' (đá vợ chồng). | 父子岩（ホン・フー・トゥ） |
| `en` | 🟡 MEDIUM | `blocks[17]` | Nhà thờ Cần Xây | Cần Xây Cathedral | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Nhà thờ Cần Xây' \| Thực tế='Cần Xây Cathedral' \| Chuẩn H1='Can Xay Church' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Bảo tàng An Giang | An Giang博物館 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Bảo tàng An Giang' \| Thực tế='An Giang博物館' \| Chuẩn H1='アンザン博物館' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Nhà thờ Cần Xây | Cần Xây大聖堂 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cần) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Nhà thờ Cần Xây | Cần Xây大聖堂 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Nhà thờ Cần Xây' \| Thực tế='Cần Xây大聖堂' \| Chuẩn H1='カンサイ教会' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Bảo tàng An Giang | An Giang 박물관 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Bảo tàng An Giang' \| Thực tế='An Giang 박물관' \| Chuẩn H1='안장 박물관' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Nhà thờ Cần Xây | Cần Xây 대성당 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cần) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Nhà thờ Cần Xây | Cần Xây 대성당 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Nhà thờ Cần Xây' \| Thực tế='Cần Xây 대성당' \| Chuẩn H1='껀싸이 성당' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Bảo tàng An Giang | An Giang博物馆 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Bảo tàng An Giang' \| Thực tế='An Giang博物馆' \| Chuẩn H1='安江博物馆' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Nhà thờ Cần Xây | Cần Xây大教堂 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cần) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Nhà thờ Cần Xây | Cần Xây大教堂 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Nhà thờ Cần Xây' \| Thực tế='Cần Xây大教堂' \| Chuẩn H1='芹柴教堂' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🔵 LOW | `title` | Chùa Phước Thành - An Giang \| Deep Culture | フオックタイン寺 - アンザン省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `blocks[9]` | tái hiện Tháp Rùa, chùa Một Cột | 탑거북, 일주사, 하롱베이, 부자섬을 재현한 | `unnatural_phrasing` | Ngược trật tự từ tiếng Hàn ('탑거북' thay vì '거북탑'). | 거북탑 |
| `ko` | 🔵 LOW | `title` | Chùa Phước Thành - An Giang \| Deep Culture | 프억타인 사원 - 안장 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `zh` | 🔵 LOW | `blocks[5]` | trước thuộc xã Bình Phước Xuân, huyện Chợ Mới | 此前属新市县的平福春社 | `mistranslated` | Dịch nghĩa đen địa danh 'huyện Chợ Mới' thành '新市县'. | 此前属Chợ Mới县的平福春社 |
