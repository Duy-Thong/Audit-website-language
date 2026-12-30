# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/an-giang/chua-serey-meang-kolsakor`

- **Route:** `/van-hoa/an-giang/chua-serey-meang-kolsakor`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/chua-serey-meang-kolsakor
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__an-giang__chua-serey-meang-kolsakor.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/an-giang/chua-serey-meang-kolsakor | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/an-giang/chua-serey-meang-kolsakor | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/an-giang/chua-serey-meang-kolsakor | 🔵 LOW | 1 | 0 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/an-giang/chua-serey-meang-kolsakor | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/chua-serey-meang-kolsakor | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/an-giang/chua-serey-meang-kolsakor | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/an-giang/chua-serey-meang-kolsakor | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟡 MEDIUM | `blocks[10]` | với nghi thức tắm Phật, thả đèn gió và biểu diễn nhạc dân gian | 仏を沐浴する儀式、風灯籠を流す行事、豊かな民族音楽の演奏 | `mistranslated` | Dùng động từ '流す' (thả trôi sông) cho 'đèn gió' (đèn trời). | 風灯籠を上げる行事 |
| `zh` | 🟡 MEDIUM | `blocks[7]` | Lối vào công trình gây ấn tượng nhờ tông màu vàng rực rỡ đặc trưng, điểm xuyết hình tượng thần rắn Naga nhiều đầu và các | 入口处以其独特的金黄色调令人印象深刻，点缀着多头那伽蛇神形象和传统雕刻线条。正殿呈庄严的长方形布局，拥有多层弯曲高耸的屋顶系统，与Knor神兽、那伽龙神或迦楼罗神鸟等神话灵物相连。内部区域保持庄严空间，仅供奉释迦牟尼佛，周围环绕着完整再现其 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (đẩy），为整个园区增添了肃穆之感。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[9]` | Chùa Serey Meang Kolsakor ngoài vai trò kiến trúc còn là nơi lưu giữ nhiều di sản quý giá như các bộ kinh lá buông (Sắt- | Serey Meang Kolsakor寺除了建筑作用外，还是保存许多珍贵遗产的地方，如古老的贝叶经（Sắt-tra）集、石佛和木佛像以及传统五音音乐乐队（Pinpeat）。这座寺庙不仅承担宗教礼拜功能，还充当教授高棉文字学校的角色，为该地 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Kolsakor寺除了建筑作用外，还是保存许多珍贵遗产的地方，如古老的贝叶经（Sắt-tra）集、石佛和木佛像以及传统五音音乐乐队（Pinpeat）。这座寺庙不仅承担宗教礼拜功能，还充当教授高棉文字学校的角色，为该地区青少年提供道德教育和知识传授。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `ja` | 🔵 LOW | `title` | Chùa Serey Meang Kolsakor - An Giang \| Deep Culture | セレイ・ミエン・コルサコル寺 - アンザン省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Serey Meang Kolsakor - An Giang \| Deep Culture | 세레이 메앙 콜사코르 사원 - 안장 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `zh` | 🔵 LOW | `blocks[5]` | Chùa Serey Meang Kolsakor (chùa Vĩnh Thành) tọa lạc tại xã An Châu | Serey Meang Kolsakor寺（永成寺）位于安江省安州县。 | `mistranslated` | Dịch sai cấp hành chính 'xã An Châu' thành '安州县' (huyện). | 安江省安州社 |
