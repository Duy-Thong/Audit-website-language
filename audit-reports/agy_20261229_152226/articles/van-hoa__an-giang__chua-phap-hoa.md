# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/an-giang/chua-phap-hoa`

- **Route:** `/van-hoa/an-giang/chua-phap-hoa`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/chua-phap-hoa
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__an-giang__chua-phap-hoa.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/an-giang/chua-phap-hoa | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/an-giang/chua-phap-hoa | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/an-giang/chua-phap-hoa | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/an-giang/chua-phap-hoa | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/chua-phap-hoa | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/an-giang/chua-phap-hoa | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/an-giang/chua-phap-hoa | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `blocks[9]` | phía sau điểm xuyết phù điêu tòa sen | dahinter schmücken ein Lotusteppich-Relief | `mistranslated` | Dịch nhầm 'tòa sen' thành 'thảm sen' (Lotusteppich). | ein Lotusthron-Relief |
| `ja` | 🟡 MEDIUM | `blocks[5]` | nay là phường Long Xuyên, tỉnh An Giang | ファップホア寺はアンヤン省ロンスエン坊（旧ドンスエン坊） | `mistranslated` | Phiên âm sai tên tỉnh An Giang thành 'アンヤン省'. | アンザン省ロンスエン坊 |
| `ko` | 🟡 MEDIUM | `blocks[5]` | phường Đông Xuyên, thành phố Long Xuyên | 안장성 롱쑤옌시(구 동쑤옌坊) | `unnatural_phrasing` | Lẫn chữ Hán '坊' vào văn bản tiếng Hàn. | (구 동쑤옌 방) |
| `ko` | 🟡 MEDIUM | `blocks[7]` | Chùa Pháp Hoa được gầy dựng và gìn giữ qua nhiều thế hệ chư Ni. Công trình từng gắn liền với sự coi sóc của Ni trưởng Th | 파프화 사원은 여러 세대의 비구니들을 통해 세워지고 지켜져 왔습니다. 이 건물은 비구니 스님 틱 니 느 응옥(Thích nữ Như Ngọc)의 관리와 관련이 있으며, 현재는 비구니 스님 틱 니 느 딘(Thích n | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (nữ, Như, Ngọc)의, nữ, Như, Định)이) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
