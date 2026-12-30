# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/van-hoa-dan-toc-tay-mach-nguon-ben-bi-vung-dong-bac`

- **Route:** `/van-hoa/van-hoa-dan-toc-tay-mach-nguon-ben-bi-vung-dong-bac`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/van-hoa-dan-toc-tay-mach-nguon-ben-bi-vung-dong-bac
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__van-hoa-dan-toc-tay-mach-nguon-ben-bi-vung-dong-bac.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/van-hoa-dan-toc-tay-mach-nguon-ben-bi-vung-dong-bac | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/van-hoa-dan-toc-tay-mach-nguon-ben-bi-vung-dong-bac | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/van-hoa-dan-toc-tay-mach-nguon-ben-bi-vung-dong-bac | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/van-hoa-dan-toc-tay-mach-nguon-ben-bi-vung-dong-bac | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/van-hoa-dan-toc-tay-mach-nguon-ben-bi-vung-dong-bac | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/van-hoa-dan-toc-tay-mach-nguon-ben-bi-vung-dong-bac | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/van-hoa-dan-toc-tay-mach-nguon-ben-bi-vung-dong-bac | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[19]` | ...xào thơm cùng mỡ, muối, kiệu hoặc hành lá. | ...기름, 소금, 교자 또는 파와 함께 볶아 향을 냅니다. | `mistranslation` | 'kiệu' (shallot/scallion) is mistranslated as '교자' (gyoza/dumpling). | Replace '교자' with '염교' (or '쪽파'). |
| `ko` | 🟡 MEDIUM | `blocks[37]` | Nghệ nhân lớn tuổi cầm tay chỉ dạy các em nhỏ người Tày đánh đàn tính, hát Then... | 고상 가옥 공간에서 어린 따이족 아이들에게 딘 단을 연주하고 Then을 부르는 법을 손수 가르치는 원로 장인. | `cultural_term_error` | 'đàn tính' is mistranscribed as '딘 단' instead of '단 띤'. | Replace '딘 단' with '단 띤(đàn tính)'. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | ...hội Lồng tồng và di sản nhân loại hát Then - đàn tính. | ...롱똥 축제, 그리고 인류 유산인 뗀 노래와 뗀 띤을 통해 선명하게 드러난다. | `cultural_term_error` | 'đàn tính' is mistranscribed as '뗀 띤' (and '딘 단' in blocks[37]) instead of '단 띤' or '뗀띤 악기'. | Replace '뗀 띤' with '단 띤(đàn tính)'. |
| `zh` | 🟡 MEDIUM | `blocks[28]` | Hát Then - đàn tính và di sản nhân loại vang vọng ngàn năm | 天曲——天琴与回响千年的入类遗产 | `typo` | Character typo '入类遗产' instead of '人类遗产'. | Change '入类遗产' to '人类遗产'. |
| `zh` | 🟡 MEDIUM | `headings[8]` | Hát Then - đàn tính và di sản nhân loại vang vọng ngàn năm | 天曲——天琴与回响千年的入类遗产 | `typo` | Character typo '入类遗产' (enter-class heritage) instead of '人类遗产' (human heritage) in both headings[8] and blocks[28]. | Change '入类遗产' to '人类遗产'. |
