# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dien-bien/tran-dia-phao-105mm`

- **Route:** `/van-hoa/dien-bien/tran-dia-phao-105mm`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dien-bien/tran-dia-phao-105mm
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dien-bien__tran-dia-phao-105mm.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/tran-dia-phao-105mm | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dien-bien/tran-dia-phao-105mm | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dien-bien/tran-dia-phao-105mm | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dien-bien/tran-dia-phao-105mm | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/tran-dia-phao-105mm | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dien-bien/tran-dia-phao-105mm | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dien-bien/tran-dia-phao-105mm | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `headings` | headings length=14: Đại đội 806 và những loạt đạn đầu tiên vào Him Lam | headings length=15: 105 mm Artillery Positions and the Special Feats of the Vietnam People's Army at the Dien Bien Ph... | `array_index_shift` | Mảng headings của en có 15 phần tử, lệch so với vi (14 phần tử) do dư 1 heading ở index 2. **→ Gợi ý:** Xóa heading dư ở index 2 để khớp cấu trúc mảng với bản tiếng Việt. |
| `ja` | 🟠 HIGH | `headings` | headings length=14: Đại đội 806 và những loạt đạn đầu tiên vào Him Lam | headings length=15: 105mm砲陣地とディエンビエンフー戦場におけるベトナム人民軍の特別な戦功 | `array_index_shift` | Mảng headings của ja có 15 phần tử, lệch so với vi (14 phần tử) do dư 1 heading ở index 2. **→ Gợi ý:** Xóa heading dư ở index 2 để khớp cấu trúc mảng với bản tiếng Việt. |
| `ja` | 🟠 HIGH | `headings[3]` | Đại đội 806 và những loạt đạn đầu tiên vào Him Lam | 第806大隊とヒムラムへの最初の砲撃 | `mistranslation` | Dịch nhầm Đại đội 806 (cấp đại đội = 中隊) thành 第806大隊 (tiểu đoàn). **→ Gợi ý:** Sửa 第806大隊 thành 第806中隊. |
| `ko` | 🟠 HIGH | `headings` | headings length=14: Đại đội 806 và những loạt đạn đầu tiên vào Him Lam | headings length=15: 105mm 포병 진지와 디엔비엔푸 전장에서의 베트남 인민군의 특별한 전공 | `array_index_shift` | Mảng headings của ko có 15 phần tử, lệch so với vi (14 phần tử) do dư 1 heading ở index 2. **→ Gợi ý:** Xóa heading dư ở index 2 để khớp cấu trúc mảng với bản tiếng Việt. |
| `ko` | 🟠 HIGH | `headings[3]` | Đại đội 806 và những loạt đạn đầu tiên vào Him Lam | 806대대와 힘람에 대한 첫 사격 | `mistranslation` | Dịch nhầm Đại đội 806 (중대) thành 806대대 (tiểu đoàn). **→ Gợi ý:** Sửa 806대대 thành 806중대. |
| `zh` | 🟠 HIGH | `blocks` | blocks length=21 | blocks length=19 | `array_index_shift` | Mảng blocks của zh chỉ có 19 phần tử, thiếu 2 phần tử so với vi (21). **→ Gợi ý:** Bổ sung 2 block bị thiếu để khớp độ dài mảng với bản tiếng Việt. |
