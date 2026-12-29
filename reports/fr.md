# Báo cáo Kiểm thử Ngôn ngữ: Français (fr)

## 1. Tổng quan

- **Tổng số key i18n (`messages`)**: 723 / 723 (chuẩn `vi`)
- **Số trang chức năng đã kiểm tra**: 16/16 trang HTTP 200
- **Số trang `/van-hoa/*` đã tải & quét**: 659/659 trang (404: 0)
- **Tổng lỗi phát hiện**: Critical: **0** | Major: **60** | Minor: **33**

### Thống kê độ phủ dịch thuật
- Key chưa dịch (giống hệt `vi`): **8**
- Key còn ký tự/từ tiếng Việt: **17**
- Key giữ nguyên tiếng Anh (`en`): **22**
- Trang `/van-hoa/*` có `<title>` tiếng Việt: **533/659**
- Trang `/van-hoa/*` có nội dung tiếng Việt trên HTML: **658/659**

## 2. Lỗi Critical (0)

_Không phát hiện lỗi nào ở mức này._

## 3. Lỗi Major (60)

| Loại | Key / Route | Chi tiết |
|---|---|---|
| `i18n:untranslated-vi` | `chatbot.assistantSubtitle` | Chưa dịch (giống hệt `vi`): `PTIT` |
| `i18n:vn-leak` | `chatbot.errRateLimit` | Còn sót ký tự/từ tiếng Việt: `Trop de requêtes. Veuillez réessayer dans quelques minutes.` |
| `i18n:untranslated-vi` | `chatbot.mobileBrandTitle` | Chưa dịch (giống hệt `vi`): `DEEP CULTURE AI` |
| `i18n:vn-leak` | `chatbot.placeDetail.stopPodcast` | Còn sót ký tự/từ tiếng Việt: `Arrêter le podcast` |
| `i18n:untranslated-vi` | `chatbot.senderLabel` | Chưa dịch (giống hệt `vi`): `Deep Culture AI` |
| `i18n:vn-leak` | `chatbot.tts.stop` | Còn sót ký tự/từ tiếng Việt: `Arrêter` |
| `i18n:vn-leak` | `chatbot.tts.stopAria` | Còn sót ký tự/từ tiếng Việt: `Arrêter l'audio` |
| `i18n:vn-leak` | `common.auth.closeDialog` | Còn sót ký tự/từ tiếng Việt: `Fermer la fenêtre de connexion` |
| `i18n:vn-leak` | `common.auth.facebookSoon` | Còn sót ký tự/từ tiếng Việt: `La connexion avec Facebook sera bientôt disponible.` |
| `i18n:vn-leak` | `common.auth.googleErrRateLimit` | Còn sót ký tự/từ tiếng Việt: `Trop de requêtes. Veuillez réessayer dans quelques minutes.` |
| `i18n:vn-leak` | `common.auth.googlePopupBlocked` | Còn sót ký tự/từ tiếng Việt: `Votre navigateur a bloqué la fenêtre contextuelle de connexion Google. Veuillez autoriser les popups` |
| `i18n:untranslated-vi` | `common.comingSoon.defaultEyebrow` | Chưa dịch (giống hệt `vi`): `Deep Culture V3` |
| `i18n:vn-leak` | `common.nav.nguoiVietNamChau` | Còn sót ký tự/từ tiếng Việt: `Têt Vietnamien 2027` |
| `i18n:untranslated-vi` | `common.notFound.eyebrow` | Chưa dịch (giống hệt `vi`): `404 · Deep Culture` |
| `i18n:vn-leak` | `common.seo.defaultDescription` | Còn sót ký tự/từ tiếng Việt: `Explorez la profondeur de la culture vietnamienne grâce aux technologies modernes : carte culturelle` |
| `i18n:vn-leak` | `common.seo.nguoiVietNamChauDescription` | Còn sót ký tự/từ tiếng Việt: `Espace dédié à la culture du Têt vietnamien 2027, aux jeux traditionnels, aux cartes de vœux et aux ` |
| `i18n:vn-leak` | `common.seo.nguoiVietNamChauTitle` | Còn sót ký tự/từ tiếng Việt: `Têt Vietnamien 2027` |
| `i18n:untranslated-vi` | `common.seo.titleTemplate` | Chưa dịch (giống hệt `vi`): `%s \| Deep Culture` |
| `i18n:untranslated-vi` | `home.cultureMap.tierMid` | Chưa dịch (giống hệt `vi`): `2000 - 4900` |
| `i18n:vn-leak` | `home.seo.description` | Còn sót ký tự/từ tiếng Việt: `Découvrez la culture vietnamienne en profondeur grâce à la carte culturelle numérique, au fil du tem` |
| `i18n:vn-leak` | `keChuyen.modal.closeAria` | Còn sót ký tự/từ tiếng Việt: `Fermer la fenêtre` |
| `i18n:vn-leak` | `restore.guest.demoSections.s3Body` | Còn sót ký tự/từ tiếng Việt: `Au-delà de son importance architecturale, Thap Doi servait de sanctuaire hindou intimement lié aux c` |
| `i18n:vn-leak` | `restore.guest.overviewFallback` | Còn sót ký tự/từ tiếng Việt: `{name} est un monument patrimonial emblématique de {province}, reconstitué historiquement grâce au s` |
| `i18n:vn-leak` | `restore.modals.videoEmptySuffix` | Còn sót ký tự/từ tiếng Việt: ` ne dispose pas encore de vidéo de restauration. Vous pouvez tout de même consulter la comparaison a` |
| `i18n:untranslated-vi` | `vanHoa.explorer.srHeadingFiltered` | Chưa dịch (giống hệt `vi`): `{category} - {province}` |
| `page:meta-desc-vn` | `/` | Meta description vẫn là tiếng Việt: `Découvrez la culture vietnamienne en profondeur grâce à la carte culturelle numérique, au fil du temps et aux savoirs pa` |
| `page:visible-vn-leak` | `/` | Phát hiện 45 đoạn text tiếng Việt trên trang `fr` (vd: `Têt Vietnamien 2027`) |
| `page:visible-vn-leak` | `/chat` | Phát hiện 1 đoạn text tiếng Việt trên trang `fr` (vd: `Têt Vietnamien 2027`) |
| `page:visible-vn-leak` | `/cong-dong` | Phát hiện 47 đoạn text tiếng Việt trên trang `fr` (vd: `Têt Vietnamien 2027`) |
| `page:title-vn` | `/cong-dong/khoanh-khac` | `<title>` vẫn là tiếng Việt: `Tất cả khoảnh khắc \| Cộng đồng \| Deep Culture` |
| `page:meta-desc-vn` | `/cong-dong/khoanh-khac` | Meta description vẫn là tiếng Việt: `Khám phá toàn bộ khoảnh khắc check-in văn hóa và di sản được cộng đồng Deep Culture chia sẻ trên khắp Việt Nam.` |
| `page:visible-vn-leak` | `/cong-dong/khoanh-khac` | Phát hiện 3 đoạn text tiếng Việt trên trang `fr` (vd: `Tất cả khoảnh khắc \| Cộng đồng \| Deep Culture`) |
| `page:visible-vn-leak` | `/dong-chay-thoi-gian` | Phát hiện 9 đoạn text tiếng Việt trên trang `fr` (vd: `Têt Vietnamien 2027`) |
| `page:visible-vn-leak` | `/hoc-tieng-viet` | Phát hiện 8 đoạn text tiếng Việt trên trang `fr` (vd: `Têt Vietnamien 2027`) |
| `page:visible-vn-leak` | `/ke-chuyen` | Phát hiện 16 đoạn text tiếng Việt trên trang `fr` (vd: `Têt Vietnamien 2027`) |
| `page:title-vn` | `/ke-chuyen/bai-viet/di-le-dau-nam-net-dep-tam-linh-trong-doi-song-nguoi-viet` | `<title>` vẫn là tiếng Việt: `Đi lễ đầu năm: Nét đẹp tâm linh trong đời sống người Việt \| Deep Culture` |
| `page:meta-desc-vn` | `/ke-chuyen/bai-viet/di-le-dau-nam-net-dep-tam-linh-trong-doi-song-nguoi-viet` | Meta description vẫn là tiếng Việt: `Bài viết của Chuyên mục Kể chuyện Văn hoá` |
| `page:visible-vn-leak` | `/ke-chuyen/bai-viet/di-le-dau-nam-net-dep-tam-linh-trong-doi-song-nguoi-viet` | Phát hiện 18 đoạn text tiếng Việt trên trang `fr` (vd: `Đi lễ đầu năm: Nét đẹp tâm linh trong đời sống người Việt \| Deep Culture`) |
| `page:title-vn` | `/ke-chuyen/bai-viet/mua-nao-thuc-nay-nep-an-thuan-theo-nhip-dat-troi` | `<title>` vẫn là tiếng Việt: `Mùa nào thức nấy: Nếp ăn thuận theo nhịp đất trời \| Deep Culture` |
| `page:meta-desc-vn` | `/ke-chuyen/bai-viet/mua-nao-thuc-nay-nep-an-thuan-theo-nhip-dat-troi` | Meta description vẫn là tiếng Việt: `Bài viết của chuyên mục Kể chuyện Văn hoá` |
| `page:visible-vn-leak` | `/ke-chuyen/bai-viet/mua-nao-thuc-nay-nep-an-thuan-theo-nhip-dat-troi` | Phát hiện 28 đoạn text tiếng Việt trên trang `fr` (vd: `Mùa nào thức nấy: Nếp ăn thuận theo nhịp đất trời \| Deep Culture`) |
| `page:title-vn` | `/ke-chuyen/bai-viet/phong-tuc-cuoi-hoi-cua-nguoi-viet` | `<title>` vẫn là tiếng Việt: `Phong tục cưới hỏi của người Việt \| Deep Culture` |
| `page:meta-desc-vn` | `/ke-chuyen/bai-viet/phong-tuc-cuoi-hoi-cua-nguoi-viet` | Meta description vẫn là tiếng Việt: `Bài viết của Chuyên mục Kể chuyện Văn hoá` |
| `page:visible-vn-leak` | `/ke-chuyen/bai-viet/phong-tuc-cuoi-hoi-cua-nguoi-viet` | Phát hiện 37 đoạn text tiếng Việt trên trang `fr` (vd: `Phong tục cưới hỏi của người Việt \| Deep Culture`) |
| `page:title-vn` | `/ke-chuyen/bai-viet/phong-tuc-dot-vang-ma-trong-doi-song-van-hoa-viet-nam` | `<title>` vẫn là tiếng Việt: `Phong tục đốt vàng mã trong đời sống văn hóa Việt Nam \| Deep Culture` |
| `page:meta-desc-vn` | `/ke-chuyen/bai-viet/phong-tuc-dot-vang-ma-trong-doi-song-van-hoa-viet-nam` | Meta description vẫn là tiếng Việt: `Bài viết của Chuyên mục Kể chuyện Văn hoá` |
| `page:visible-vn-leak` | `/ke-chuyen/bai-viet/phong-tuc-dot-vang-ma-trong-doi-song-van-hoa-viet-nam` | Phát hiện 25 đoạn text tiếng Việt trên trang `fr` (vd: `Phong tục đốt vàng mã trong đời sống văn hóa Việt Nam \| Deep Culture`) |
| `page:title-vn` | `/ke-chuyen/bai-viet/quan-niem-ve-an-cu-lac-nghiep` | `<title>` vẫn là tiếng Việt: `Quan niệm về “An cư lạc nghiệp” \| Deep Culture` |
| `page:meta-desc-vn` | `/ke-chuyen/bai-viet/quan-niem-ve-an-cu-lac-nghiep` | Meta description vẫn là tiếng Việt: `Bài viết của chuyên mục Kể chuyện Văn hoá` |
| `page:visible-vn-leak` | `/ke-chuyen/bai-viet/quan-niem-ve-an-cu-lac-nghiep` | Phát hiện 25 đoạn text tiếng Việt trên trang `fr` (vd: `Quan niệm về “An cư lạc nghiệp” \| Deep Culture`) |
| `page:title-vn` | `/ke-chuyen/bai-viet/tu-mai-dinh-den-tinh-lang-o-mien-que-bac-bo` | `<title>` vẫn là tiếng Việt: `Từ mái đình đến tình làng ở miền quê Bắc Bộ \| Deep Culture` |
| `page:meta-desc-vn` | `/ke-chuyen/bai-viet/tu-mai-dinh-den-tinh-lang-o-mien-que-bac-bo` | Meta description vẫn là tiếng Việt: `Bài viết của chuyên mục Kể chuyện Văn hoá` |
| `page:visible-vn-leak` | `/ke-chuyen/bai-viet/tu-mai-dinh-den-tinh-lang-o-mien-que-bac-bo` | Phát hiện 22 đoạn text tiếng Việt trên trang `fr` (vd: `Từ mái đình đến tình làng ở miền quê Bắc Bộ \| Deep Culture`) |
| `page:title-vn` | `/ke-chuyen/bai-viet/van-hoa-viet-nam-di-len-tu-nen-nong-nghiep-lua-nuoc-ngan-doi` | `<title>` vẫn là tiếng Việt: `Văn hóa Việt Nam - Đi lên từ nền nông nghiệp lúa nước ngàn đời \| Deep Culture` |
| `page:meta-desc-vn` | `/ke-chuyen/bai-viet/van-hoa-viet-nam-di-len-tu-nen-nong-nghiep-lua-nuoc-ngan-doi` | Meta description vẫn là tiếng Việt: `Bài viết của Chuyên mục Kể chuyện Văn hoá` |
| `page:visible-vn-leak` | `/ke-chuyen/bai-viet/van-hoa-viet-nam-di-len-tu-nen-nong-nghiep-lua-nuoc-ngan-doi` | Phát hiện 44 đoạn text tiếng Việt trên trang `fr` (vd: `Văn hóa Việt Nam - Đi lên từ nền nông nghiệp lúa nước ngàn đời \| Deep Culture`) |
| `page:title-vn` | `/tet-viet-2027` | `<title>` vẫn là tiếng Việt: `Têt Vietnamien 2027 \| Deep Culture` |
| `page:meta-desc-vn` | `/tet-viet-2027` | Meta description vẫn là tiếng Việt: `Espace dédié à la culture du Têt vietnamien 2027, aux jeux traditionnels, aux cartes de vœux et aux communautés vietnami` |
| `page:visible-vn-leak` | `/tet-viet-2027` | Phát hiện 21 đoạn text tiếng Việt trên trang `fr` (vd: `Têt Vietnamien 2027 \| Deep Culture`) |
| `page:visible-vn-leak` | `/van-hoa` | Phát hiện 50 đoạn text tiếng Việt trên trang `fr` (vd: `Têt Vietnamien 2027`) |

## 4. Lỗi Minor (33)

| Loại | Key / Route | Chi tiết |
|---|---|---|
| `i18n:fallback-en` | `chatbot.assistantSubtitle` | Giữ nguyên tiếng Anh (`en`): `PTIT` |
| `i18n:fallback-en` | `chatbot.mobileBrandTitle` | Giữ nguyên tiếng Anh (`en`): `DEEP CULTURE AI` |
| `i18n:fallback-en` | `chatbot.senderLabel` | Giữ nguyên tiếng Anh (`en`): `Deep Culture AI` |
| `i18n:fallback-en` | `common.assistantPill.label` | Giữ nguyên tiếng Anh (`en`): `DEEP CULTURE AI` |
| `i18n:fallback-en` | `common.comingSoon.defaultEyebrow` | Giữ nguyên tiếng Anh (`en`): `Deep Culture V3` |
| `i18n:fallback-en` | `common.footer.contact` | Giữ nguyên tiếng Anh (`en`): `CONTACT` |
| `i18n:fallback-en` | `common.header.notifications` | Giữ nguyên tiếng Anh (`en`): `Notifications` |
| `i18n:fallback-en` | `common.longform.imageUnit` | Giữ nguyên tiếng Anh (`en`): `photos` |
| `i18n:fallback-en` | `common.longform.sectionFallbackPrefix` | Giữ nguyên tiếng Anh (`en`): `Section` |
| `i18n:fallback-en` | `common.notFound.eyebrow` | Giữ nguyên tiếng Anh (`en`): `404 · Deep Culture` |
| `i18n:fallback-en` | `common.seo.titleTemplate` | Giữ nguyên tiếng Anh (`en`): `%s \| Deep Culture` |
| `i18n:fallback-en` | `heritage.categories.le-hoi` | Giữ nguyên tiếng Anh (`en`): `Festivals` |
| `i18n:fallback-en` | `heritage.categories.nghe-thuat` | Giữ nguyên tiếng Anh (`en`): `Arts` |
| `i18n:fallback-en` | `home.cultureMap.tierMid` | Giữ nguyên tiếng Anh (`en`): `2000 - 4900` |
| `i18n:fallback-en` | `home.timeline.fieldDimensions` | Giữ nguyên tiếng Anh (`en`): `Dimensions` |
| `i18n:fallback-en` | `restore.fields.culture` | Giữ nguyên tiếng Anh (`en`): `Culture` |
| `i18n:fallback-en` | `restore.fields.dimensions` | Giữ nguyên tiếng Anh (`en`): `Dimensions` |
| `i18n:whitespace` | `restore.modals.aiInfoStep1Body` | Thừa khoảng trắng đầu/cuối hoặc double-space: ` Regroupe photographies d'archives, plans architecturaux, clichés actuels et rap` |
| `i18n:whitespace` | `restore.modals.aiInfoStep2Body` | Thừa khoảng trắng đầu/cuối hoặc double-space: ` Identifie les formes structurelles, matériaux (brique cuite, grès, bois de fer.` |
| `i18n:whitespace` | `restore.modals.aiInfoStep3Body` | Thừa khoảng trắng đầu/cuối hoặc double-space: ` Les modèles d'IA restaurent les parties endommagées, les teintes naturelles et ` |
| `i18n:whitespace` | `restore.modals.aiInfoStep4Body` | Thừa khoảng trắng đầu/cuối hoặc double-space: ` Le pourcentage reflète la cohérence entre le rendu reconstitué, les archives hi` |
| `i18n:whitespace` | `restore.modals.reportIntroPrefix` | Thừa khoảng trắng đầu/cuối hoặc double-space: `Vous avez repéré une inexactitude historique, une datation ou une reconstitution` |
| `i18n:whitespace` | `restore.modals.reportIntroSuffix` | Thừa khoảng trắng đầu/cuối hoặc double-space: ` ? Décrivez-la ci-dessous pour vérification par nos experts.` |
| `i18n:whitespace` | `restore.modals.reportThankYouPrefix` | Thừa khoảng trắng đầu/cuối hoặc double-space: `Merci d'avoir envoyé vos remarques concernant ` |
| `i18n:whitespace` | `restore.modals.videoEmptyPrefix` | Thừa khoảng trắng đầu/cuối hoặc double-space: `Le site patrimonial ` |
| `i18n:whitespace` | `restore.modals.videoEmptySuffix` | Thừa khoảng trắng đầu/cuối hoặc double-space: ` ne dispose pas encore de vidéo de restauration. Vous pouvez tout de même consul` |
| `i18n:fallback-en` | `vanHoa.card.mediaPodcast` | Giữ nguyên tiếng Anh (`en`): `podcasts` |
| `i18n:fallback-en` | `vanHoa.detail.media.pauseTitle` | Giữ nguyên tiếng Anh (`en`): `Pause` |
| `i18n:fallback-en` | `vanHoa.detail.tabs.image` | Giữ nguyên tiếng Anh (`en`): `Photos` |
| `i18n:fallback-en` | `vanHoa.detail.tabs.podcast` | Giữ nguyên tiếng Anh (`en`): `Podcast (VI)` |
| `i18n:fallback-en` | `vanHoa.explorer.srHeadingFiltered` | Giữ nguyên tiếng Anh (`en`): `{category} - {province}` |
| `i18n:whitespace` | `vanHoa.seo.countPrefixDefault` | Thừa khoảng trắng đầu/cuối hoặc double-space: `À découvrir : ` |
| `i18n:whitespace` | `vanHoa.seo.countPrefixWithTotal` | Thừa khoảng trắng đầu/cuối hoặc double-space: `{count} lieux à découvrir : ` |

## 5. Chi tiết Text Tiếng Việt lọt trên các Trang Chức năng

### Route `/` (45 đoạn)
- `Têt Vietnamien 2027`
- `Nhà thờ Lòng Sông`
- `Tháp Đôi (Tháp Hưng Thạnh)`
- `Cầu Trường Tiền (cầu Tràng Tiền)`
- `Chùa Thiên Mụ (chùa Linh Mụ)`
- `Cửa Hiển Nhơn`
- `Hô Chi Minh-Ville`
- `Pagode Minh Đức`
- `Pagode Côn Sơn`
- `Pagode Phước Lộc`
- `Église de Quảng Ngãi`
- `Pagode Hải Lâm`
- `Pagode Sùng Nghiêm`
- `Tu viện Khánh An - Dấu ấn kiến trúc gỗ cổ truyền và tháp chuông thanh tịnh`
- `Ngã ba Đồng Lộc - Tọa độ lửa bất tử trên tuyến đường Trường Sơn lịch sử`
- `Tháp Tường Long - Ngọn bảo tháp nghìn năm trên đỉnh núi Long Sơn Đồ Sơn`
- `Nhà thờ Mằng Lăng - Thánh đường Gothic cổ kính lưu giữ sách chữ Quốc ngữ đầu tiên`
- `Chùa Minh Đức - Công trình tâm linh kỳ vĩ với đại tượng Quan Âm trên đỉnh Thiên Mã`
- `Suối Vàng - Thác Tình Yêu: Vẻ đẹp huyền thoại giữa Vườn quốc gia Hoàng Liên`
- `Khoảnh khắc đoàn viên: Sum họp gia đình ấm áp ngày Tết`
- `Những cái ôm siết chặt, nụ cười rạng rỡ của người thân khi gặp lại nhau sau những tháng ngày xa cách`
- `Tết Việt 2027`
- `TẾT NGUYÊN ĐÁN`
- `Nhộn nhịp phố Tết: Người dân tấp nập sắm hoa, sắm Tết.`
- `Du xuân chợ Bến Thành: Thướt tha tà áo dài truyền thống`
- _...và 20 đoạn khác_

### Route `/chat` (1 đoạn)
- `Têt Vietnamien 2027`

### Route `/cong-dong` (47 đoạn)
- `Têt Vietnamien 2027`
- `Các khoảnh khắc nổi bật`
- `Những dấu chân khám phá được người dùng chia sẻ`
- `Tỉnh / Thành phố`
- `Tất cả`
- `Địa điểm`
- `Chủ đề văn hoá`
- `Sắp xếp theo`
- `Phổ biến`
- `Xem thêm`
- `Bảng xếp hạng Deep Culture`
- `Cập nhật bảng xếp hạng mới nhất từ các thành viên trên Deep Culture`
- `ĐỊA ĐIỂM CHECKIN NHIỀU NHẤT`
- `Hạng cá nhân của bạn:`
- `Xếp`
- `hạng`
- `Tên địa điểm`
- `Lượt checkin`
- `Tên tỉnh thành`
- `Người dùng`
- `Điểm số sao`
- `Các bước thực hiện Checkin`
- `Xác định địa điểm`
- `Tìm địa điểm cần checkin`
- `Chụp ảnh checkin`
- _...và 22 đoạn khác_

### Route `/cong-dong/khoanh-khac` (3 đoạn)
- `Tất cả khoảnh khắc | Cộng đồng | Deep Culture`
- `Têt Vietnamien 2027`
- `Đang tải khoảnh khắc...`

### Route `/dong-chay-thoi-gian` (9 đoạn)
- `Têt Vietnamien 2027`
- `Nhà thờ Lòng Sông`
- `Tháp Đôi (Tháp Hưng Thạnh)`
- `Cầu Trường Tiền (cầu Tràng Tiền)`
- `Chùa Thiên Mụ (chùa Linh Mụ)`
- `Cửa Hiển Nhơn`
- `Đại Nội Huế`
- `Phu Văn Lâu`
- `Cầu Long Biên`

### Route `/hoc-tieng-viet` (8 đoạn)
- `Têt Vietnamien 2027`
- `Cộng đồng Deep Culture`
- `Học tiếng Việt cùng Tiếng Việt TV`
- `Từ lời chào đến câu chuyện bên mâm cơm, luyện phát âm và trò chuyện cùng AI qua những tình huống quen thuộc trong đời sống người Việt.`
- `Khám phá Tiếng Việt TV`
- `(mở trong thẻ mới)`
- `Tải ứng dụng`
- `Tiếng Việt TV (mở trong thẻ mới)`

### Route `/ke-chuyen` (16 đoạn)
- `Têt Vietnamien 2027`
- `Văn hóa Việt Nam - Đi lên từ nền nông nghiệp lúa nước ngàn đời`
- `Bài viết của Chuyên mục Kể chuyện Văn hoá`
- `Từ mái đình đến tình làng ở miền quê Bắc Bộ`
- `Quan niệm về “An cư lạc nghiệp”`
- `Mùa nào thức nấy: Nếp ăn thuận theo nhịp đất trời`
- `Phong tục đốt vàng mã trong đời sống văn hóa Việt Nam`
- `Phong tục cưới hỏi của người Việt`
- `Đi lễ đầu năm: Nét đẹp tâm linh trong đời sống người Việt`
- `Bài viết của chuyên mục Kể chuyện Văn hoá`
- `Tu viện Khánh An - Dấu ấn kiến trúc gỗ cổ truyền và tháp chuông thanh tịnh`
- `Ngã ba Đồng Lộc - Tọa độ lửa bất tử trên tuyến đường Trường Sơn lịch sử`
- `Tháp Tường Long - Ngọn bảo tháp nghìn năm trên đỉnh núi Long Sơn Đồ Sơn`
- `Nhà thờ Mằng Lăng - Thánh đường Gothic cổ kính lưu giữ sách chữ Quốc ngữ đầu tiên`
- `Chùa Minh Đức - Công trình tâm linh kỳ vĩ với đại tượng Quan Âm trên đỉnh Thiên Mã`
- `Suối Vàng - Thác Tình Yêu: Vẻ đẹp huyền thoại giữa Vườn quốc gia Hoàng Liên`

### Route `/ke-chuyen/bai-viet/di-le-dau-nam-net-dep-tam-linh-trong-doi-song-nguoi-viet` (18 đoạn)
- `Đi lễ đầu năm: Nét đẹp tâm linh trong đời sống người Việt | Deep Culture`
- `Têt Vietnamien 2027`
- `Đi lễ đầu năm: Nét đẹp tâm linh trong đời sống người Việt`
- `Bài viết của Chuyên mục Kể chuyện Văn hoá`
- `Từ đêm giao thừa đến rằm tháng Giêng, nhiều người Việt vẫn có thói quen đến đền, chùa, dâng nén hương cầu bình an cho gia đình. Gắn với Phật`
- `Khởi đầu của một năm và của sự sống`
- `Với người Việt, Tết là dịp tiễn năm cũ, đón năm mới và đó cũng là thời điểm dành cho những sinh hoạt tín ngưỡng quen thuộc của các gia đình.`
- `[Ảnh 2] Quan niệm dân gian phương Đông có câu “Xuân sinh, Hạ trưởng, Thu liễm, Đông tàng”, nói về nhịp tuần hoàn của tự nhiên: xuân vạn vật `
- `Nghi lễ và những nếp quen trong hành trình đi lễ đầu năm`
- `Ngay từ đêm giao thừa, nhiều người đã ra khỏi nhà để đến đền, chùa. Giữa thời khắc chuyển giao của năm cũ và năm mới, chuyến đi lễ mang ý ng`
- `[Ảnh 3] Đêm giao thừa, nhiều gia đình ghé ngôi đền, chùa gần nhà. Sang những ngày Tết, có người đi xa hơn, tìm về những nơi thờ tự nổi tiếng`
- `Giữ nét đẹp đi lễ đầu năm trong đời sống hôm nay`
- `[Ảnh 4] Trong những ngày đầu năm, thường gặp nhiều người trẻ đến chùa cùng gia đình hoặc bạn bè. Ngoài những mong ước về học tập và công việ`
- `[Ảnh 5] Giữ nếp đi lễ cũng là giữ gìn sự trang nghiêm nơi thờ tự. Người đi chùa có thể dâng hoa, thắp hương theo hướng dẫn, không đặt tiền l`
- `Sau một năm nhiều lo toan, người Việt ta dù ở bất cứ nơi đầu, vẫn luôn giữ chọn niềm tin, gửi vào nén hương đầu xuân những mong ước bình dị:`
- `Từ mái đình đến tình làng ở miền quê Bắc Bộ`
- `Quan niệm về “An cư lạc nghiệp”`
- `Mùa nào thức nấy: Nếp ăn thuận theo nhịp đất trời`

### Route `/ke-chuyen/bai-viet/mua-nao-thuc-nay-nep-an-thuan-theo-nhip-dat-troi` (28 đoạn)
- `Mùa nào thức nấy: Nếp ăn thuận theo nhịp đất trời | Deep Culture`
- `Têt Vietnamien 2027`
- `Mùa nào thức nấy: Nếp ăn thuận theo nhịp đất trời`
- `Bài viết của chuyên mục Kể chuyện Văn hoá`
- `Mâm cơm gia đình miền Bắc. Ảnh: Internet`
- `Có những hương vị cứ nhắc đến là người ta nhớ ngay một mùa: bát canh cua rau đay trong ngày hè oi ả, gói cốm thơm khi thu về hay nồi canh ch`
- `Khi mở gói cốm bọc lá sen, hương thơm của nếp non dễ gợi nhớ đến mùa thu Hà Nội. Cốm chẳng cần chế biến cầu kỳ. Người ta nhấm nháp vài hạt c`
- `Ở miền Tây, người ta lại đón mùa bằng những con nước. Khi nước từ thượng nguồn Mê Kông đổ về đồng bằng, cá linh theo dòng nước, bông điên đi`
- `“Mùa nào thức nấy”: Kinh nghiệm từ ruộng đồng tới gian bếp`
- `Với những người sống gắn bó với ruộng đồng, vườn tược và sông nước, chuyện hôm nay ăn gì vốn phụ thuộc nhiều vào mùa vụ. Bữa cơm vì thế thay`
- `Chẳng phải ai cũng nhớ lịch mùa vụ, nhưng qua những lần đi chợ, làm ruộng, nấu cơm, người ta dần biết khi nào có măng non, lúc nào lúa nếp v`
- `Ăn theo mùa còn là biết lựa cách nấu cho hợp với tiết trời. Trưa hè oi ả ở miền Bắc, chỉ một bát canh cua rau đay ăn cùng cà pháo muối giòn `
- `Chẳng cần đến sách ghi công thức, bà và mẹ thường biết mùa nào nên nấu món gì, nguyên liệu nào khi ăn cùng nhau sẽ hợp vị. Đó là kinh nghiệm`
- `Đi dọc đất nước, mỗi miền một vị mùa`
- `Cùng một câu nói “mùa nào thức nấy”, nhưng ở mỗi miền đất nước, người ta có hình dung riêng về thức ăn theo mùa. Nơi có bốn mùa rõ rệt, nơi `
- `[Series ảnh mâm cơm các miền]`
- `Ở miền Bắc, sự chuyển mùa hiện rõ trong những món ăn quen thuộc. Xuân có măng non, hè có canh cua rau đay và cà pháo. Chớm thu, người ta mon`
- `Miền Trung có những tháng nắng gắt và những đợt mưa bão kéo dài. Người dân ở nhiều địa phương đã quen tận dụng sản vật sẵn có và dành dụm th`
- `Xuôi về đồng bằng sông Cửu Long vào mùa nước nổi, người ta có thể gặp nồi canh chua cá linh nấu với bông điên điển ở Đồng Tháp. Người nấu th`
- `Giữ hương vị quê nhà trong nhịp sống hiện đại`
- `Trong cuộc sống hiện đại ngày nay, người ta có thể dễ dàng mua được nhiều loại rau quả ngay cả vào những tháng trước kia khó tìm. Việc vận c`
- `Nếp ăn theo mùa vẫn được gìn giữ từ những việc bình dị trong mỗi gia đình. Theo mẹ đi chợ, ngồi bên bà nhặt rau, hay nghe người lớn kể vì sa`
- `Giữ thói quen ăn theo mùa hôm nay không có nghĩa là phải bỏ qua những món trái vụ. Điều đáng quý là giữa nhiều lựa chọn phong phú, chúng ta `
- `Với người xa quê, nỗi nhớ đôi khi bắt đầu từ bát canh mẹ nấu giữa ngày hè, gói cốm thơm vào một ngày thu hay mùi cá kho lan từ gian bếp tron`
- `Biết quý những gì đang vào mùa cũng là một cách để gìn giữ một nếp sống đã theo người Việt từ ruộng đồng, vườn tược vào mỗi gian bếp.`
- _...và 3 đoạn khác_

### Route `/ke-chuyen/bai-viet/phong-tuc-cuoi-hoi-cua-nguoi-viet` (37 đoạn)
- `Phong tục cưới hỏi của người Việt | Deep Culture`
- `Têt Vietnamien 2027`
- `Phong tục cưới hỏi của người Việt`
- `Bài viết của Chuyên mục Kể chuyện Văn hoá`
- `Đám cưới của những gia đình trung lưu tại miền Bắc trong thời Pháp thuộc. Ảnh: Internet`
- `Phong tục cưới hỏi của người Việt được hình thành và lưu truyền qua nhiều thế hệ, gắn với những quan niệm về hôn nhân, gia đình và tình thân`
- `Một mâm trầu cau nhà trai mang sang nhà gái mở đầu câu chuyện cưới xin ở nhiều gia đình Việt. Từ lúc đặt lễ vật xuống, hai bên chính thức th`
- `Xưa kia, chuyện kết hôn gắn liền với trách nhiệm của của người làm con đến hai bên gia đình, họ hàng, bạn bè gần xa, bà con lối xóm. Các ngh`
- `Hôn nhân trong quan niệm truyền thống của người Việt`
- `Trong xã hội truyền thống, việc dựng vợ gả chồng được xem là chuyện quan trọng trong cuộc đời của mỗi người. Bên cạnh tương lai của đôi trẻ,`
- `[Ảnh 2] Quan niệm ấy hiện rõ trong những cuộc gặp trước ngày cưới. Nhà trai mang lễ sang thưa chuyện và ngỏ lời kết duyên cho con; nhà gái đ`
- `Nhìn lại những cuộc hôn nhân thuở trước cho thấy quyền lựa chọn của đôi trẻ không phải lúc nào cũng được coi trọng. Trong vài hoàn cảnh, quy`
- `Những nghi lễ trong phong tục cưới hỏi`
- `Tùy từng gia đình và địa phương, việc cưới xin có thể khác nhau về tên gọi, trình tự và mức độ trang trọng. Dù vậy, nhiều nghi lễ quen thuộc`
- `Lễ dạm ngõ`
- `là dịp hai gia đình gặp mặt chính thức lần đầu để bàn chuyện cưới xin. Nhà trai đến nhà gái, thưa chuyện về tình cảm của đôi trẻ và ngỏ ý ch`
- `Lễ ăn hỏi`
- `là dịp hai bên chính thức xác nhận việc cưới xin. Nhà trai sửa soạn lễ vật mang sang nhà gái, đại diện hai gia đình thưa chuyện, trao nhận l`
- `Lễ cưới và đón dâu`
- `là dịp đôi trẻ ra mắt họ hàng, bạn bè trong ngày thành hôn. Tùy nếp từng nhà, đôi vợ chồng có thể thắp hương trước ban thờ gia tiên, nghe ch`
- `Lễ lại mặt`
- `là dịp cô dâu và chú rể trở về thăm nhà gái sau ngày cưới. Cuộc thăm hỏi thể hiện sự gắn bó của đôi vợ chồng với cha mẹ cô dâu dù đã lập gia`
- `Mỗi cuộc gặp, lời thưa gửi hay lần trao lễ đều là một bước để hai gia đình hiểu và gần gũi với nhau hơn. Từ lễ dạm ngõ đến ngày lại mặt, nhữ`
- `Lễ vật cưới hỏi và những biểu tượng văn hóa`
- `Lễ vật là phần dễ nhận thấy trong những lần hai gia đình gặp gỡ. Cách chọn, sửa soạn và trao nhận từng món đồ thể hiện tấm lòng cùng phép ứn`
- _...và 12 đoạn khác_

### Route `/ke-chuyen/bai-viet/phong-tuc-dot-vang-ma-trong-doi-song-van-hoa-viet-nam` (25 đoạn)
- `Phong tục đốt vàng mã trong đời sống văn hóa Việt Nam | Deep Culture`
- `Têt Vietnamien 2027`
- `Phong tục đốt vàng mã trong đời sống văn hóa Việt Nam`
- `Bài viết của Chuyên mục Kể chuyện Văn hoá`
- `Từ những xấp tiền giấy, bộ quần áo đến các vật dụng được làm bằng giấy, phong tục đốt vàng mã từ lâu đã hiện diện trong đời sống tín ngưỡng `
- `Vào ngày giỗ chạp, dịp lễ Tết, bên cạnh mâm cơm, hoa quả và nén hương, các gia đình Việt Nam vẫn luôn chu toàn chuẩn bị, sắm sửa vàng mã dân`
- `Không riêng trong những ngày cúng giỗ tại nhà, vàng mã còn xuất hiện ở nhiều không gian thờ tự của cộng đồng như đền, phủ, điện thờ và một s`
- `Niềm tin về sự tiếp nối`
- `Trong quan niệm dân gian của nhiều người Việt, sự gắn bó giữa người sống và người đã khuất vẫn được duy trì sau khi một người qua đời. Vào n`
- `[Ảnh 2] Khi nghĩ đến người thân ở một thế giới khác, có người cho rằng họ cũng cần quần áo, tiền bạc và những vật dụng thường ngày. Vàng mã `
- `Mỗi gia đình, vùng miền hay cộng đồng tín ngưỡng có thể có những quan niệm riêng về thế giới sau cái chết. Không phải ai giữ tục đốt vàng mã`
- `Vàng mã trong đời sống thờ cúng của người Việt`
- `Trong mỗi gia đình, vàng mã thường được chuẩn bị vào những dịp con cháu tưởng nhớ tới ông bà, tổ tiên, người thân. Từ việc chọn từng món đồ `
- `Ở các đền, phủ và điện thờ, vàng mã lại gắn với những thực hành tín ngưỡng có ý nghĩa khác. Người đi lễ có thể chuẩn bị vàng mã cùng các lễ `
- `Ở một số ngôi chùa, việc người dân mang vàng mã tới dâng hoặc hóa vàng cần được nhìn nhận trong bối cảnh giao thoa với tín ngưỡng dân gian; `
- `Cùng là việc dâng vàng mã, nhưng ở mỗi không gian thờ tự, người dân có thể gửi gắm những tình cảm, mong cầu khác nhau. Trong gia đình, lễ vậ`
- `Những vật phẩm giấy và sự biến đổi của tập tục`
- `Nhìn vào một cửa hàng vàng mã, người ta có thể thấy nhiều món đồ bằng giấy mô phỏng những vật dụng trong đời sống. Ngoài tiền giấy, quần áo `
- `Từng món đồ bằng giấy phần nào lưu lại dấu ấn của thời đại. Khi vật dụng sinh hoạt trong các gia đình thay đổi, hình thức những món vàng mã `
- `Dù những món lễ vật đã có nhiều đổi thay về hình thức, mong muốn tưởng nhớ người thân vẫn là một trong những lý do khiến tập tục được tiếp n`
- `Khi tìm hiểu tục đốt vàng mã, điều đáng quan tâm không chỉ là người ta chuẩn bị bao nhiêu lễ vật, hay những món đồ ấy có hình dáng thế nào. `
- `Từ những ngày giỗ trong gia đình đến những dịp đi lễ, vàng mã vẫn là một phần trong đời sống tín ngưỡng của nhiều người Việt. Dù mỗi người c`
- `Từ mái đình đến tình làng ở miền quê Bắc Bộ`
- `Quan niệm về “An cư lạc nghiệp”`
- `Mùa nào thức nấy: Nếp ăn thuận theo nhịp đất trời`

### Route `/ke-chuyen/bai-viet/quan-niem-ve-an-cu-lac-nghiep` (25 đoạn)
- `Quan niệm về “An cư lạc nghiệp” | Deep Culture`
- `Têt Vietnamien 2027`
- `Quan niệm về “An cư lạc nghiệp”`
- `Bài viết của chuyên mục Kể chuyện Văn hoá`
- `Các thành viên trong gia đình cùng nhau gói bánh chưng. Ảnh: Internet`
- `“An cư lạc nghiệp” từ lâu là câu nói quen thuộc trong đời sống người Việt. Nhà không chỉ nơi để ta về nghỉ ngơi sau một ngày làm việc vất vả`
- `Trong những lần bàn chuyện lập gia đình, câu hỏi “Đã có nhà chưa?” đôi khi được nhắc tới cùng chuyện công việc hay dự định tương lai. Với nh`
- `Quan niệm “an cư lạc nghiệp” vẫn gợi nhắc con người về mong muốn có nơi ở yên ổn để làm ăn, chăm lo gia đình và tính chuyện lâu dài. Với ngư`
- `Một mái nhà có ý nghĩa gì ngoài chuyện che mưa nắng?`
- `Ở nhiều làng quê trước đây, ngôi nhà thường nằm trong một khuôn viên gồm sân, vườn, ao, chuồng trại hoặc mảnh ruộng gần nhà. Công việc làm ă`
- `Trong không gian ấy, nhà cửa gắn với đất đai và sinh kế. Một gia đình có nơi ở ổn định cũng có điều kiện duy trì việc canh tác, chăn nuôi, l`
- `Nhưng điều khiến một mái nhà trở nên quan trọng không chỉ nằm ở khả năng bảo đảm cuộc sống vật chất. Đó còn là nơi duy trì những nếp sinh ho`
- `Khi người ta phải chọn giữa một mái nhà và cơ hội làm ăn`
- `Theo cách hiểu quen thuộc, an cư thường đi trước lạc nghiệp. Người ta mong có nhà cửa, chỗ ở ổn định để yên tâm làm việc, nuôi dạy con cái v`
- `[Ảnh 3] Tuy nhiên, không phải người nào cũng có điều kiện ổn định chỗ ở trước khi tìm được công việc phù hợp. Với nhiều người rời quê lên th`
- `“An cư” và “lạc nghiệp” vì vậy có mối quan hệ qua lại, chứ không nhất thiết phải diễn ra theo một thứ tự cố định. Công việc và thu nhập giúp`
- `Ước mong của cha mẹ và lựa chọn của con cái`
- `Ở nhiều gia đình, việc dựng nhà còn gắn với tình cảm mà cha mẹ và con cái dành cho nhau. Cha mẹ dành dụm xây nhà, mong con cái có chỗ ở khi `
- `Mái nhà vì thế mang theo những kỳ vọng của cả hai thế hệ. Với cha mẹ, đó có thể là thành quả sau nhiều năm làm lụng và cũng là tài sản muốn `
- `Một số người trẻ hôm nay muốn có công việc vững vàng, trải nghiệm cuộc sống và dành dụm trước khi mua nhà hoặc lập gia đình. Họ có thể thuê `
- `Sự khác biệt ấy không có nghĩa thế hệ này coi trọng gia đình hơn thế hệ kia. Điều kiện kinh tế, giá nhà, môi trường việc làm và cách thu xếp`
- `Có lẽ điều bền vững nhất trong quan niệm “An cư lạc nghiệp”, điều mà nhiều người mong mỏi vẫn là được sống và làm việc trong sự an tâm, có t`
- `Từ mái đình đến tình làng ở miền quê Bắc Bộ`
- `Mùa nào thức nấy: Nếp ăn thuận theo nhịp đất trời`
- `Phong tục đốt vàng mã trong đời sống văn hóa Việt Nam`

### Route `/ke-chuyen/bai-viet/tu-mai-dinh-den-tinh-lang-o-mien-que-bac-bo` (22 đoạn)
- `Từ mái đình đến tình làng ở miền quê Bắc Bộ | Deep Culture`
- `Têt Vietnamien 2027`
- `Từ mái đình đến tình làng ở miền quê Bắc Bộ`
- `Bài viết của chuyên mục Kể chuyện Văn hoá`
- `Cổng làng Mông Phụ, Đường Lâm (Hà Nội). Ảnh: Internet`
- `Từ mái đình, giếng nước đến tình làng nghĩa xóm, người dân Bắc Bộ đã cùng nhau vun đắp nếp sống quê hương trong mỗi xóm làng qua nhiều thế h`
- `Về nhiều làng quê đồng bằng Bắc Bộ, người ta vẫn bắt gặp những con đường lát gạch quanh co, mái đình đã phủ rêu hay chiếc giếng nằm bên lối `
- `Đình làng, hương ước và những thiết chế định hình đời sống chung`
- `Trong nhiều làng truyền thống ở đồng bằng Bắc Bộ, đình làng nằm ở vị trí trang trọng và gắn bó với đời sống chung. Đây thường là nơi thờ Thà`
- `Để nhiều gia đình có thể chung sống và cùng lo việc làng, người dân xưa đã đề ra những quy ước riêng. Hương ước là một hình thức tự quản tru`
- `Câu nói dân gian “Phép vua thua lệ làng” phần nào gợi ra sức ảnh hưởng của lệ làng trong xã hội xưa. Khi ấy, vị thế của mỗi người còn chịu s`
- `Tình làng nghĩa xóm trong đời sống người dân Bắc Bộ`
- `Nếu đình làng và hương ước góp phần định hình nền nếp chung thì tình nghĩa xóm giềng lại được vun đắp qua cách người dân đối đãi với nhau mỗ`
- `Những ngày vào vụ, nhà này sang giúp nhà kia cho kịp công việc. Nghe tin có người đau ốm, bà con lối xóm lại ghé hỏi thăm; nhà có đám cưới, `
- `Tình cảm ấy càng rõ trong những ngày hội làng. Người lớn sửa soạn lễ rước, tế lễ hay chuẩn bị các trò diễn dân gian; trẻ nhỏ háo hức theo ch`
- `Nếp sống làng quê trước những chuyển động của thời đại`
- `Nhịp sống làng quê thuở trước thường theo mùa vụ. Khi công việc ngoài đồng tạm vơi bớt, người ta lại có thời gian thăm nom họ hàng, lo những`
- `Cùng với quá trình công nghiệp hóa và đô thị hóa, làng quê nay đã có nhiều đổi thay. Ở không ít nơi, ruộng đồng dần thu hẹp, nhà cao tầng và`
- `Một ngày trở về, có thể con đường làng đã rộng hơn, mái nhà xưa cũng không còn. Nhưng khi gặp lại người hàng xóm cũ, nghe tiếng gọi thân que`
- `Quan niệm về “An cư lạc nghiệp”`
- `Mùa nào thức nấy: Nếp ăn thuận theo nhịp đất trời`
- `Phong tục đốt vàng mã trong đời sống văn hóa Việt Nam`

### Route `/ke-chuyen/bai-viet/van-hoa-viet-nam-di-len-tu-nen-nong-nghiep-lua-nuoc-ngan-doi` (44 đoạn)
- `Văn hóa Việt Nam - Đi lên từ nền nông nghiệp lúa nước ngàn đời | Deep Culture`
- `Têt Vietnamien 2027`
- `Văn hóa Việt Nam - Đi lên từ nền nông nghiệp lúa nước ngàn đời`
- `Bài viết của Chuyên mục Kể chuyện Văn hoá`
- `Ruộng bậc thang Mù Cang Chải (Yên Bái). Ảnh: Internet`
- `Đất và nước nuôi lớn những mùa màng`
- `Trong ký ức của nhiều người Việt, quê nhà là cánh đồng trải rộng, con đường nhỏ dẫn về làng và gian bếp thoảng mùi cơm mới. Đằng sau những h`
- `Phù sa bồi ruộng, con người dựng làng`
- `[Ảnh 2] Khí hậu nhiệt đới gió mùa, nguồn nước và đất phù sa là điều kiện thuận lợi để nghề trồng lúa phát triển ở Việt Nam. Từ lưu vực sông `
- `Đất đai dù màu mỡ vẫn cần bàn tay con người khai phá. Muốn làm nên một thửa ruộng, người nông dân phải biết nhìn thế đất, hiểu dòng nước, gi`
- `Qua bao năm gắn bó với đồng ruộng, tình cảm của con người dành cho mảnh đất mình sinh sống cũng dần sâu đậm. Vùng đất từng nuôi sống gia đìn`
- `Hạt lúa giữ bước chân người`
- `[Ảnh 3] Nghề nông ở mỗi vùng phát triển theo những điều kiện riêng, với nhiều phương thức canh tác khác nhau. Những dấu tích thóc gạo, vỏ tr`
- `Khi đã cải tạo được ruộng đất và biết dự trữ lương thực, con người có thêm điều kiện an cư lâu dài. Từng thửa ruộng được chăm chút từ đời ch`
- `Chung một dòng nước, bền một tình làng`
- `Việc đồng cần những bàn tay chung`
- `Người trồng lúa nước luôn phải tính đến thời vụ. Sau khi làm đất là gieo mạ, cấy lúa, rồi đưa nước vào, tháo nước đúng lúc. Công việc mùa vụ`
- `Nguồn nước tưới thường đi qua nhiều thửa ruộng. Một đoạn mương bị tắc có thể khiến ruộng phía dưới thiếu nước, một bờ vùng bị vỡ có thể ảnh `
- `Từ những công việc cần nhiều người chung sức, cư dân dần quen với việc cùng nhau bàn bạc, phân công và tuân thủ quy ước chung. Tình làng xóm`
- `Tình nghĩa lớn lên qua từng mùa vụ`
- `Ở những nơi có tập quán đổi công, đến vụ cấy hay vụ gặt, người dân thường sang giúp nhau để kịp mùa. Hôm nay giúp nhà bên, ngày mai lại có n`
- `[Ảnh 4] Sống bên nhau qua nhiều thế hệ, xóm giềng thường hiểu rõ hoàn cảnh của từng nhà. Khi nhà nào có người đau ốm hay chẳng may mất mùa, `
- `Từ những trải nghiệm ấy, tình làng trở thành một nét gần gũi trong văn hóa Việt Nam. Người ta yên lòng khi biết bên cạnh mình vẫn có người s`
- `Nhìn trời, nhìn đất để vun trồng hy vọng`
- `Kinh nghiệm được chắt chiu từ ruộng đồng`
- _...và 19 đoạn khác_

### Route `/tet-viet-2027` (21 đoạn)
- `Têt Vietnamien 2027 | Deep Culture`
- `Têt Vietnamien 2027`
- `Trang chủ`
- `Tết Việt 2027`
- `Khoảnh khắc đoàn viên: Sum họp gia đình ấm áp ngày Tết`
- `Những cái ôm siết chặt, nụ cười rạng rỡ của người thân khi gặp lại nhau sau những tháng ngày xa cách`
- `TẾT NGUYÊN ĐÁN`
- `Nhộn nhịp phố Tết: Người dân tấp nập sắm hoa, sắm Tết.`
- `Du xuân chợ Bến Thành: Thướt tha tà áo dài truyền thống`
- `Rộn ràng hội xuân: Văn nghệ truyền thống đón Tết Nguyên Đán`
- `Giữ hồn Tết Việt: Quây quần gói bánh chưng bên bếp lửa hồng`
- `Gieo quẻ 2027`
- `Ẩm thực Tết Việt`
- `Dọn nhà đón Tết`
- `Nấu bánh chưng`
- `Thiệp Tết`
- `Ấm áp Tết sum vầy: Cả gia đình quây quần gói bánh chưng`
- `Khoảnh khắc ấm cúng khi ông bà, cha mẹ cùng con cháu chung tay gói bánh chưng xanh, gìn giữ nét đẹp văn hóa`
- `Rộn ràng múa lân: Tiếng cười rộn rã rước lộc đầu xuân`
- `Hân hoan bánh chưng xanh: Lời chúc năm mới ấm no, sung túc`
- `Xem thêm`

### Route `/van-hoa` (50 đoạn)
- `Têt Vietnamien 2027`
- `Tràng An trong danh sách 100 di sản địa chất của IUGS`
- `Pagode Minh Đức`
- `Pagode Côn Sơn`
- `Pagode Phước Lộc`
- `Église de Quảng Ngãi`
- `Pagode Hải Lâm`
- `Thổ cẩm Hoa Tiến - Sắc màu đại ngàn trong từng sợi chỉ của đồng bào dân tộc Thái xứ Nghệ`
- `Gỗ mỹ nghệ Đồng Kỵ - tinh hoa chạm khắc từ vùng quê Kinh Bắc`
- `Nghề dệt chiếu cói Nga Sơn: nét son văn hóa xứ Thanh`
- `Tranh Đông Hồ - sắc màu dân gian từ làng quê Kinh Bắc`
- `Nghề gốm Bát Tràng`
- `Institut de recherche scientifique du Tây Nguyên`
- `Palais de l'Impératrice Nam Phương`
- `Musée de Lâm Đồng`
- `Musée Hô Chi Minh`
- `Musée des Beaux-Arts de Đà Nẵng`
- `Giỗ Tổ Hùng Vương - Hướng về cội nguồn dân tộc Việt Nam`
- `Lễ hội Hoa Ban Điện Biên - Sắc trắng núi rừng và bản sắc văn hóa Tây Bắc`
- `Lễ hội Đền Hai Bà Trưng - Giữ hào khí nữ anh hùng đất Việt`
- `Lễ hội vật cầu nước làng Vân - Nét đẹp thượng võ trong tín ngưỡng cầu mùa`
- `Lễ đón tiếng sấm đầu năm của dân tộc Ơ Đu - Tập quán đặc trưng nơi thượng nguồn xứ nghệ`
- `Lễ hội Đả cầu, cướp phết Bàn Giản - Nét đẹp thượng võ xứ Đoài`
- `Truyền thống và hiện đại trong đời sống văn hóa Việt Nam`
- `72 năm ngày Bác Hồ về Phủ Chủ tịch: Gìn giữ di sản của Người`
- _...và 25 đoạn khác_

## 6. Mẫu các trang `/van-hoa/*` bị lẫn tiếng Việt

- `/van-hoa/5-diem-den-mua-thu-de-kham-pha-ban-sac-van-hoa-viet-nam`: `5 điểm đến mùa thu để khám phá bản sắc văn hóa Việt Nam - Tout le pays | Deep Culture`
- `/van-hoa/72-nam-ngay-bac-ho-ve-phu-chu-tich-gin-giu-di-san-cua-nguoi`: `72 năm ngày Bác Hồ về Phủ Chủ tịch: Gìn giữ di sản của Người - Tout le pays | Deep Culture`
- `/van-hoa/an-giang/bao-tang-an-giang`: `Têt Vietnamien 2027`
- `/van-hoa/an-giang/chua-binh-an`: `Têt Vietnamien 2027`
- `/van-hoa/an-giang/chua-hang`: `Têt Vietnamien 2027`
- `/van-hoa/an-giang/chua-huynh-dao`: `Pagode Huỳnh Đạo - An Giang | Deep Culture`
- `/van-hoa/an-giang/chua-ong-bac-bac-de-mieu`: `Pagode Ông Bắc (Sanctuaire Bắc Đế) - An Giang | Deep Culture`
- `/van-hoa/an-giang/chua-phap-hoa`: `Têt Vietnamien 2027`
- `/van-hoa/an-giang/chua-phat-quang`: `Pagode Phật Quang - An Giang | Deep Culture`
- `/van-hoa/an-giang/chua-phuoc-thanh`: `Pagode Phước Thành - An Giang | Deep Culture`

## 7. Ảnh hưởng từ Chuỗi Hardcode trong JS Chunks

Các app JS chunks hiện chứa **254 chuỗi tiếng Việt hardcode** nằm ngoài `messages` JSON, khiến giao diện client-side vẫn hiển thị tiếng Việt dù người dùng chọn ngôn ngữ này. Xem danh sách đầy đủ trong [summary.md](./summary.md) và `data/hardcoded_js_strings.json`.

