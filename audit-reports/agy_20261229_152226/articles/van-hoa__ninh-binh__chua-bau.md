# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ninh-binh/chua-bau`

- **Route:** `/van-hoa/ninh-binh/chua-bau`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ninh-binh/chua-bau
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ninh-binh__chua-bau.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ninh-binh/chua-bau | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ninh-binh/chua-bau | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ninh-binh/chua-bau | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ninh-binh/chua-bau | 🟠 HIGH | 7 | 1 | 6 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ninh-binh/chua-bau | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ninh-binh/chua-bau | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ninh-binh/chua-bau | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `title, description, h1, headings[0], blocks[2,4,5,6,7,8,9]` | Chùa Bầu / làng Bầu / hồ Chùa Bầu | ầu寺 / ầu村 / ầu寺湖 | `corrupted_proper_name_mixed_script` | Tên riêng 'Bầu' bị mất chữ 'B' ở toàn bộ bài tiếng Trung (title, description, h1, headings, blocks), tạo thành chuỗi lỗi 'ầu寺', 'ầu村', 'ầu寺湖' trộn Latin có dấu với chữ Hán. | Thay 'ầu' bằng tên phiên âm/dịch chuẩn như '宝寺' (Bầu寺) hoặc 'Bầu寺' đồng bộ toàn bài. |
| `ko` | 🟡 MEDIUM | `blocks[4]` | gắn với làng Bầu, xã Châu Cầu xưa | 옛 쩌우껌 사의 바우 마을과 관련이 있다 | `wrong_place_name_transliteration` | Địa danh 'Châu Cầu' bị phiên âm sai thành '쩌우껌' (Châu Cẩm/Cầm) thay vì '쩌우꺼우'. | 옛 쩌우꺼우 사의 바우 마을과 관련이 있다 |
| `zh` | 🟡 MEDIUM | `blocks[4]` | Chùa Bầu, tên chữ Thiên Bảo Tự, hiện thuộc phường Phủ Lý, tỉnh Ninh Bình, là một cơ sở sinh hoạt Phật giáo có lịch sử lâ | ầu寺，字名天宝寺，现属宁平省府里坊，是府里地区一处历史悠久的佛教活动场所。根据地方文献和ầu村神谱，禅师圆照被视为建寺有功之人，由此表明此地约在11世纪初李朝时期成为佛教祭祀场所。“ầu寺”之名与昔日的珠桥社ầu村相关联，寺庙在此形成并历 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: ầu寺，字名天宝寺，现属宁平省府里坊，是府里地区一处历史悠久的佛教活动场所。根据地方文献和ầu村神谱，禅师圆照被视为建寺有功之人，由此表明此地约在11世纪初李朝时期成为佛教祭祀场所。“ầu寺”之名与昔日的珠桥社ầu村相关联，寺庙在此形成并历经多个历史阶段存续。 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `zh` | 🟡 MEDIUM | `blocks[5]` | Chùa quay mặt về phía hồ Chùa Bầu, một hồ nước tự nhiên nằm trong không gian trung tâm Phủ Lý. Theo tư liệu địa phương, | 寺庙面向ầu寺湖，这是位于府里中心区域的一个天然湖泊。据地方文献，该湖被认为与底江有地下暗流相连，在寺庙前形成了一片相对宽阔、开阔的水面空间。湖水景观与宗教建筑相结合，构成了ầu寺在府里城市空间中的独特风貌。 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: 寺庙面向ầu寺湖，这是位于府里中心区域的一个天然湖泊。据地方文献，该湖被认为与底江有地下暗流相连，在寺庙前形成了一片相对宽阔、开阔的水面空间。湖水景观与宗教建筑相结合，构成了ầu寺在府里城市空间中的独特风貌。 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `zh` | 🟡 MEDIUM | `blocks[6]` | Quần thể kiến trúc hiện nay không phải là công trình nguyên trạng có từ thời Lý. Năm 2006, Chùa Bầu được xây dựng lại tr | 现今的建筑群并非李朝时期原状的工程。2006年，ầu寺在旧寺区域超过4,000平方米的面积上重建，至2010年完工并举行落成典礼。寺庙建筑融合了传统元素与现代建造方式，并分为两层：下层用于僧尼和佛子的活动及接待；上层为祭祀空间。佛殿供奉大乘 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: 现今的建筑群并非李朝时期原状的工程。2006年，ầu寺在旧寺区域超过4,000平方米的面积上重建，至2010年完工并举行落成典礼。寺庙建筑融合了传统元素与现代建造方式，并分为两层：下层用于僧尼和佛子的活动及接待；上层为祭祀空间。佛殿供奉大乘佛教的典型造像，如三世佛、阿弥陀佛、释迦牟尼、准提观音、地藏王菩萨、德翁和德圣贤；后方还有祖堂和法云祭祀空间。 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `zh` | 🟡 MEDIUM | `blocks[7]` | Chùa Bầu còn lưu giữ nhiều tư liệu và hiện vật có giá trị lịch sử. Theo nguồn cập nhật của Sở Du lịch Ninh Bình, chùa hi | ầu寺还保存许多具有历史价值的文献和实物。根据宁平省旅游厅的更新资料，寺庙现存23道与德法云佛和水精夫人相关的敕封，另有5道已遗失；因此，根据此前的文献，寺庙曾有共计28道敕封。现存敕封的年代从永盛六年（1710年）至启定九年（1924年） | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: ầu寺还保存许多具有历史价值的文献和实物。根据宁平省旅游厅的更新资料，寺庙现存23道与德法云佛和水精夫人相关的敕封，另有5道已遗失；因此，根据此前的文献，寺庙曾有共计28道敕封。现存敕封的年代从永盛六年至启定九年。 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `zh` | 🟡 MEDIUM | `blocks[8]` | Một hiện vật đáng chú ý khác là quả chuông đồng đúc vào mùa xuân năm Minh Mệnh thứ 3 (1822), cao khoảng 0,95 m, đường kí | 另一件值得注意的实物是明命三年（1822年）春季铸造的铜钟，高约0.95米，直径约0.57米。此前府里市的规划资料也记载了寺内一通高约1.25米、宽0.8米的青石碑。这些文献和实物有助于反映ầu寺在多个时期的存在过程、信仰活动和文化历史。 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: 另一件值得注意的实物是明命三年春季铸造的铜钟，高约0.95米，直径约0.57米。此前府里市的规划资料也记载了寺内一通高约1.25米、宽0.8米的青石碑。这些文献和实物有助于反映ầu寺在多个时期的存在过程、信仰活动和文化历史。 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `zh` | 🟡 MEDIUM | `blocks[9]` | Ngày nay, Chùa Bầu tiếp tục là nơi sinh hoạt tín ngưỡng của tăng ni, Phật tử và cộng đồng địa phương, đồng thời là một đ | 如今，ầu寺继续是僧尼、佛子和当地社区信仰活动的场所，同时也是府里中心区域的一处文化—心灵参观景点。这座寺庙的价值不仅体现在其悠久的形成传统上，还体现在敕封系统、实物、祭祀活动以及建筑与ầu寺湖景观之间的关系上。 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: 如今，ầu寺继续是僧尼、佛子和当地社区信仰活动的场所，同时也是府里中心区域的一处文化—心灵参观景点。这座寺庙的价值不仅体现在其悠久的形成传统上，还体现在敕封系统、实物、祭祀活动以及建筑与ầu寺湖景观之间的关系上。 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
