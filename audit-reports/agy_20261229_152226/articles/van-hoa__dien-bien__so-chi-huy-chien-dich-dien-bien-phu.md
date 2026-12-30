# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dien-bien/so-chi-huy-chien-dich-dien-bien-phu`

- **Route:** `/van-hoa/dien-bien/so-chi-huy-chien-dich-dien-bien-phu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dien-bien/so-chi-huy-chien-dich-dien-bien-phu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dien-bien__so-chi-huy-chien-dich-dien-bien-phu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/so-chi-huy-chien-dich-dien-bien-phu | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dien-bien/so-chi-huy-chien-dich-dien-bien-phu | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dien-bien/so-chi-huy-chien-dich-dien-bien-phu | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dien-bien/so-chi-huy-chien-dich-dien-bien-phu | 🟡 MEDIUM | 7 | 0 | 7 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/so-chi-huy-chien-dich-dien-bien-phu | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dien-bien/so-chi-huy-chien-dich-dien-bien-phu | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dien-bien/so-chi-huy-chien-dich-dien-bien-phu | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟡 MEDIUM | `blocks[10]` | hồ Pá Khoang và bản Che Căn | Pá Khoang湖和Che Căn村 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt 'Pá Khoang' và 'Che Căn' trong câu tiếng Trung (trong khi headings[7] đã dịch là '车根村'). | 巴空湖和车根村 |
| `zh` | 🟡 MEDIUM | `blocks[10]` | Ngày nay, du khách có thể tham quan hệ thống lán, hầm, giao thông hào và tìm hiểu cách Bộ Chỉ huy tổ chức công tác chỉ h | 如今，游客可以参观棚、掩体、交通壕系统，并了解指挥部在战役中如何组织指挥、通信和后勤工作。芒榜指挥部也可与Pá Khoang湖和Che Căn村结合，纳入探索奠边府东部地区的行程。 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Căn村结合，纳入探索奠边府东部地区的行程。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[5]` | Ẩn dưới tán rừng Pú Đồn, Sở Chỉ huy Chiến dịch Điện Biên Phủ tại xã Mường Phăng, tỉnh Điện Biên là nơi Bộ Chỉ huy Chiến | 奠边府战役指挥部隐于Pú Đồn森林树冠之下，位于奠边省芒榜社，是战役指挥部从1954年1月31日至5月15日设立指挥机关的地方。在105天里，武元甲大将与指挥部跟踪战场动态，组织指挥各部队，并指挥对奠边府集团据点的三次进攻。该遗迹现为奠边 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đồn森林树冠之下，位于奠边省芒榜社，是战役指挥部从1954年1月31日至5月15日设立指挥机关的地方。在105天里，武元甲大将与指挥部跟踪战场动态，组织指挥各部队，并指挥对奠边府集团据点的三次进攻。该遗迹现为奠边府战场国家特别遗迹的组成部分。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[5], blocks[7]` | rừng Pú Đồn / núi Pú Đồn | Pú Đồn森林 / Pú Đồn山脚下 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt 'Pú Đồn' trực tiếp trong câu tiếng Trung. | 布敦森林 / 布敦山脚下 |
| `zh` | 🟡 MEDIUM | `blocks[7]` | Sở Chỉ huy được bố trí giữa khu rừng kín đáo dưới chân núi Pú Đồn, các lán làm việc, hầm trú ẩn và giao thông hào nằm dọ | 指挥部布置在Pú Đồn山脚下隐蔽的森林中，各工作棚、掩体和交通壕沿溪流分布，被林木覆盖。正是这种地形帮助指挥部确保保密、维持通信联络并组织指挥战役。当地民众称这一区域为“大将森林”。许多设施仍得到保存，如武元甲大将的工作棚和掩体、黄文泰大 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đồn山脚下隐蔽的森林中，各工作棚、掩体和交通壕沿溪流分布，被林木覆盖。正是这种地形帮助指挥部确保保密、维持通信联络并组织指挥战役。当地民众称这一区域为“大将森林”。许多设施仍得到保存，如武元甲大将的工作棚和掩体、黄文泰大将的工作棚、作战棚、通信区和黄琴灶。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[9]` | tại Hang Huổi He | 在Huổi He洞 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt 'Huổi He' trực tiếp trong câu tiếng Trung. | 在会赫洞（Huổi He） |
| `zh` | 🟡 MEDIUM | `blocks[9]` | Ngày 26/1/1954, tại Hang Huổi He, Đại tướng Võ Nguyên Giáp quyết định chuyển phương châm tác chiến từ “đánh nhanh, thắng | 1954年1月26日，在Huổi He洞，武元甲大将决定将作战方针从“速战速胜”转为“稳扎稳打”。随后，指挥部迁往芒榜，并继续按照新方针指导战役。到1954年5月7日15时，武元甲大将从芒榜指挥部下令在全线发起总攻。战役于同日胜利结束，经过 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (1954年1月26日，在Huổi) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `es` | 🔵 LOW | `blocks[9]` | Đến 15 giờ ngày 7/5/1954 | Hasta las 15:00 del 7/5/1954 | `mistranslation` | 'Hasta las 15:00' mang nghĩa 'cho đến 15:00', khác với thời điểm ra lệnh tổng công kích 'vào lúc 15:00'. | A las 15:00 del 7/5/1954 |
