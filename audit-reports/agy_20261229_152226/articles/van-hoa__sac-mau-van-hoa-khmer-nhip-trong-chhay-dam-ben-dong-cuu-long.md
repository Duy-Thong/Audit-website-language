# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/sac-mau-van-hoa-khmer-nhip-trong-chhay-dam-ben-dong-cuu-long`

- **Route:** `/van-hoa/sac-mau-van-hoa-khmer-nhip-trong-chhay-dam-ben-dong-cuu-long`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/sac-mau-van-hoa-khmer-nhip-trong-chhay-dam-ben-dong-cuu-long
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__sac-mau-van-hoa-khmer-nhip-trong-chhay-dam-ben-dong-cuu-long.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/sac-mau-van-hoa-khmer-nhip-trong-chhay-dam-ben-dong-cuu-long | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/sac-mau-van-hoa-khmer-nhip-trong-chhay-dam-ben-dong-cuu-long | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/sac-mau-van-hoa-khmer-nhip-trong-chhay-dam-ben-dong-cuu-long | 🟠 HIGH | 3 | 3 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/sac-mau-van-hoa-khmer-nhip-trong-chhay-dam-ben-dong-cuu-long | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/sac-mau-van-hoa-khmer-nhip-trong-chhay-dam-ben-dong-cuu-long | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/sac-mau-van-hoa-khmer-nhip-trong-chhay-dam-ben-dong-cuu-long | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/sac-mau-van-hoa-khmer-nhip-trong-chhay-dam-ben-dong-cuu-long | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `blocks` | Bên những dòng sông của miền châu thổ Cửu Long, người Khmer vẫn gìn giữ bản sắc văn hóa độc đáo của dân tộc... | (missing vi.blocks[4]; en.blocks has 44 items vs 45 in vi) | `array_mismatch` | Missing the intro paragraph (vi.blocks[4]); en.blocks[4] jumps directly to the first section heading. | Translate and insert vi.blocks[4] at en.blocks[4]. |
| `ja` | 🟠 HIGH | `blocks` | Bên những dòng sông của miền châu thổ Cửu Long, người Khmer vẫn gìn giữ bản sắc văn hóa độc đáo của dân tộc... | (missing vi.blocks[4]; ja.blocks has 44 items vs 45 in vi) | `array_mismatch` | Missing the intro paragraph (vi.blocks[4]); ja.blocks[4] jumps directly to the first section heading. | Translate and insert vi.blocks[4] at ja.blocks[4]. |
| `ko` | 🟠 HIGH | `blocks` | Bên những dòng sông của miền châu thổ Cửu Long, người Khmer vẫn gìn giữ bản sắc văn hóa độc đáo của dân tộc... | (missing vi.blocks[4]; ko.blocks has 44 items vs 45 in vi) | `array_mismatch` | Missing the intro paragraph (vi.blocks[4]); ko.blocks[4] jumps directly to the first section heading. | Translate and insert vi.blocks[4] at ko.blocks[4]. |
| `ko` | 🟠 HIGH | `blocks[25]` | Mắm bò hóc, đường thốt nốt, sả, nghệ, ngải bún góp phần tạo nên hương vị riêng | 쁘라혹, 야자당, 레몬그라스, 강황, 은방울꽃은 매운맛, 신맛, 짠맛, 단맛이 조화를 이루는 독특한 풍미를 | `mistranslation` | 'ngải bún' (fingerroot, an edible culinary rhizome) is mistranslated as '은방울꽃' (lily of the valley, a poisonous flower). | 쁘라혹, 야자당, 레몬그라스, 강황, 응아이분(핑거루트)은 ... |
| `ko` | 🟠 HIGH | `blocks[30]` | Cốm dẹp cùng các sản vật được dâng lên để tỏ lòng biết ơn. | 조청과 여러 산물을 올려 감사를 표한다. | `mistranslation` | 'Cốm dẹp' (flattened green rice flakes) is mistranslated as '조청' (grain syrup) twice in blocks[30]. | 꼼 뎁(납작하게 빻은 풋쌀)과 여러 산물을 올려 감사를 표한다. |
| `zh` | 🟠 HIGH | `blocks` | Bên những dòng sông của miền châu thổ Cửu Long, người Khmer vẫn gìn giữ bản sắc văn hóa độc đáo của dân tộc... | (missing vi.blocks[4]; zh.blocks has 44 items vs 45 in vi) | `array_mismatch` | Missing the intro paragraph (vi.blocks[4]); zh.blocks[4] jumps directly to the first section heading. | Translate and insert vi.blocks[4] at zh.blocks[4]. |
| `en` | 🟡 MEDIUM | `blocks[29]` | Ở vùng Bảy Núi (An Giang), mùa lễ này còn có hội đua bò | In the Bảy Núi region (An Giang), this festival season also features buffalo racing | `mistranslation` | 'hội đua bò' is ox/bull racing ('bò' = cow/ox), not 'buffalo racing' ('trâu'). | In the Bảy Núi region (An Giang), this festival season also features bull racing |
| `zh` | 🟡 MEDIUM | `blocks[21]` | Dải khăn Sbay được vắt chéo từ vai trái xuống sườn phải | Sbay巾从右肩斜挎至左侧腰间 | `mistranslation` | Left and right are reversed: 'left shoulder to right side' became 'right shoulder to left waist'. | Sbay巾从左肩斜挎至右侧腰间 |
| `zh` | 🟡 MEDIUM | `blocks[29]` | Ở vùng Bảy Núi (An Giang), mùa lễ này còn có hội đua bò | 在 Bảy Núi（An Giang）地区，这一节庆期间还有斗牛会 | `mistranslation` | 'hội đua bò' (ox/bull racing) is mistranslated as '斗牛会' (bullfighting). | 在七山（安江）地区，这一节庆期间还有赛牛会 |
