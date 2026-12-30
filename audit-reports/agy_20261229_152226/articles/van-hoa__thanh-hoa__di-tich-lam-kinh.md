# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thanh-hoa/di-tich-lam-kinh`

- **Route:** `/van-hoa/thanh-hoa/di-tich-lam-kinh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thanh-hoa/di-tich-lam-kinh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thanh-hoa__di-tich-lam-kinh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thanh-hoa/di-tich-lam-kinh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thanh-hoa/di-tich-lam-kinh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thanh-hoa/di-tich-lam-kinh | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thanh-hoa/di-tich-lam-kinh | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thanh-hoa/di-tich-lam-kinh | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thanh-hoa/di-tich-lam-kinh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thanh-hoa/di-tich-lam-kinh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[5], blocks[11]` | thời Lê sơ | 레쩌우 시대 | `wrong_name` | Phiên âm sai 'Lê sơ' thành '레쩌우' (Lê Châu/Lê Trâu). | 레초 시대 |
| `ko` | 🟡 MEDIUM | `blocks[5]` | xã Kiên Thọ | 끼엔토아 | `wrong_name` | Phiên âm sai tên 'xã Kiên Thọ' thành '끼엔토아'. | 끼엔토사 |
| `zh` | 🟡 MEDIUM | `blocks[7]` | giành lại độc lập cho Đại Việt | 为Đại Việt（大越）重新赢得独立 | `leftover_vietnamese` | Sót chữ tiếng Việt có dấu 'Đại Việt' trước phần chú thích tiếng Trung. | 为大越重新赢得独立 |
| `zh` | 🟡 MEDIUM | `blocks[7]` | Lam Kinh gắn liền với vùng đất Lam Sơn lịch sử, nơi Anh hùng dân tộc Lê Lợi cùng các bậc hào kiệt phất cờ khởi nghĩa, lã | 蓝京与历史悠久的蓝山之地紧密相连，民族英雄黎利与诸位豪杰在此举起义旗，领导了长达十年的抗明战争，为Đại Việt（大越）重新赢得独立。在升龙登基称帝后，黎太祖皇帝下令修建蓝京，作为朝廷朝向祖先和发迹之地的场所。 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: 蓝京与历史悠久的蓝山之地紧密相连，民族英雄黎利与诸位豪杰在此举起义旗，领导了长达十年的抗明战争，为Đại, Việt重新赢得独立。在升龙登基称帝后，黎太祖皇帝下令修建蓝京，作为朝廷朝向祖先和发迹之地的场所。 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
