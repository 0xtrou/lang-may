# Material Bible: Làng Mây

> Viết bởi `/material-bible` (nháp 1, 2026-12-05). Sự thật văn hoá, lịch sử của game. `/art-bible`, `/story-bible`, `/asset-spec` và mọi prompt sinh ảnh đều đọc file này. Gate: CH-ERA-ACCURACY. Dòng có `owner` ở cột Source là đã khoá.
>
> **CH-ERA-ACCURACY: self-checked (solo), no agent run** (2026-12-05). Lần 1: CONCERNS (dòng công an dùng mẫu 1998 như mẫu giữa 90) → đã sửa. Lần 2: **NOT ASSESSED** cho: dòng "Kiến trúc: sân, cổng, giếng, ao, lũy tre" (toàn `[unsourced]`), dòng "Trang phục: cán bộ xã" (toàn `[unsourced]`), trang phục công an xã 1993–97 (không có nguồn), ảnh tham khảo kiến trúc (§6 chưa có). Phần còn lại đạt checklist: đúng nơi và thời, không lấy hình thức Trung, Nhật, Nam Bộ làm mặc định, dòng `owner` được giữ, ảnh tham khảo chỉ dùng nội bộ. Bible này chưa phải APPROVE.

## 1. Setting lock
*(chủ dự án xác nhận 2026-12-05)*
- Place: một làng **hư cấu** ở đồng bằng sông Hồng, miền Bắc Việt Nam; không gắn tỉnh cụ thể.
- Era (dynasty, years): giữa thập niên 1990, khoảng **1993–1997** (thời Đổi Mới, sau khi bỏ tem phiếu năm 1989).
- One-sentence rule a prompt can quote:
  - EN: "An ordinary Red River Delta farming village in northern Vietnam, mid-1990s: red-tiled three-bay houses, brick courtyards, bamboo hedges, rice paddies, bicycles and the first motorbikes, black-and-white and early colour TVs with bamboo-pole antennas; no smartphones, no cars, no 2010s buildings, no Chinese or Japanese architecture."
  - VI: "Làng quê đồng bằng Bắc Bộ giữa thập niên 1990: nhà ba gian ngói đỏ, sân gạch, lũy tre, xe đạp và những chiếc xe máy đầu tiên, TV đen trắng và TV màu đời đầu; không smartphone, không ô tô, không nhà kiểu 2010."

## 2. Era rules (do / never)
| Domain | Do | Never | Source |
|---|---|---|---|
| Thời đại (khoá) | Nông thôn Việt Nam 199x | Smartphone, xe hơi hiện đại, nhà kiểu 2010; đồ thời tem phiếu (trước 1989) trừ khi là đồ cũ | `owner` (CLAUDE.md) |
| Giọng (khoá) | Phơi thóc ra đường, karaoke ồn, cúp điện là chuyện vui ấm áp | Chế giễu cái nghèo | `owner` (CLAUDE.md) |
| Cư dân (khoá) | Tý chuột, Sửu trâu, Dần hổ, **Mão mèo**, Thìn rồng, Tỵ rắn, Ngọ ngựa, **Mùi dê**, Thân khỉ, Dậu gà, Tuất chó, Hợi lợn | Thỏ (Mão), bò (Sửu), cừu (Mùi) | `owner`; mèo, trâu: https://www.npr.org/2023/01/21/1150216367/lunar-new-year-vietnam-year-of-cat |
| Vùng (khoá) | Hình thức miền Bắc Việt Nam | Hình thức Nhật, Trung Quốc, Nam Bộ | `owner` (research-brief §6) |
| Vật nuôi (khoá) | Vật nuôi (trâu, gà, chó, lợn...) được có, là thú bốn chân, không quần áo, không nói; cư dân con giáp đứng hai chân, mặc áo, biết nói | Vật nuôi mặc áo, đứng hai chân; cư dân bị đối xử như vật nuôi | `owner` 2026-12-05 |
| Cờ, khẩu hiệu (khoá) | Cờ đỏ sao vàng treo ngày Tết, ngày lễ như làng thật; đúng mẫu, trang trọng | Chế, sửa, đùa với cờ; khẩu hiệu chính trị làm trò cười | `owner` 2026-12-05 |
| Tiền trên UI (khoá) | Tiền tự vẽ, màu gợi tiền giấy cotton 199x | Tái hiện tờ đồng thật; tiền polymer | `owner` 2026-12-05 |
| Điện, TV (khoá) | Làng có điện lưới, hay cúp điện (sự kiện); TV đen trắng phổ biến; TV màu là đồ trang trí cao cấp | Làng chưa có điện; TV màu ở mọi nhà | `owner` 2026-12-05 |
| Kiến trúc: nhà | Nhà ba gian (hai chái), gian giữa thờ cúng và tiếp khách, mái ngói | Nhà ống bê tông nhiều tầng, mái tôn màu, kính cường lực | https://vjol.info.vn/tcxd/vi/article/download/249466/223061/397053 |
| Kiến trúc: đình | Mỗi làng một đình thờ thành hoàng; cột lim trên chân tảng đá, mái lớn, đầu đao cong vừa phải | Mái cong vút kiểu chùa Trung Hoa, mái Nhật, đình sơn son như mới | https://vme-en.vass.gov.vn/the-viet/viet-people-559573 ; https://nhandan.vn/thu-nhi-dinh-bang-post536496.html |
| Kiến trúc: sân, cổng, giếng, ao, lũy tre | Sân gạch phơi thóc, cổng ngõ gạch có mái nhỏ, giếng khơi thành gạch, ao trước nhà, lũy tre bao làng | Hàng rào sắt mỹ thuật, cổng inox, bể bơi | [unsourced] |
| Trang phục: dân làng | Áo cánh, quần sẫm màu, nón lá (Bắc Bộ: làng Chuông); áo tứ thân, khăn mỏ quạ chỉ cho ngày hội | Áo tứ thân, khăn mỏ quạ làm đồ đi làm đồng hằng ngày | Nón: https://nhandan.vn/non-la-lang-chuong-post497303.html ; khăn mỏ quạ: https://daidoanket.vn/ve-dep-cua-nhung-chiec-khan-10023754.html ; áo cánh: [unsourced] |
| Trang phục: dép, mũ, trẻ con | Dép nhựa Tiền Phong (thịnh hành cuối 80 – nửa đầu 90), dép tổ ong; mũ cối cho đàn ông [unsourced]; trẻ con áo phông, quần soóc, chân đất [unsourced] | Giày thể thao hàng hiệu, dép Crocs | https://tapchicongthuong.vn/dep-nhua-tien-phong--ky-uc-mot-thoi-48878.htm |
| Trang phục: công an | **Chưa có nguồn cho 1993–97.** Mẫu CAND be hồng, phù hiệu đỏ là của NĐ 86/1998 (sau bối cảnh). Công an xã là lực lượng bán chuyên trách. Chưa vẽ công an xã trong ảnh trả phí cho tới khi chốt §8 câu 1 | Cảnh phục xanh sau 2008/2016, áo phản quang, bộ đàm | https://caselaw.vn/van-ban-phap-luat/120628-nghi-dinh-86-1998-nd-cp-quy-dinh-co-truyen-thong-cong-an-hieu-cap-hieu-phu-hieu-va-trang-phuc-cua-luc-luong-cong-an-nhan-dan ; https://caselaw.vn/van-ban-phap-luat/120536-nghi-dinh-40-1999-nd-cp-ve-cong-an-xa |
| Trang phục: cán bộ xã | Áo sơ mi, quần âu, cặp da [unsourced] | Vest, cà vạt khi đi làng | [unsourced] |
| Nông nghiệp: mùa vụ | Hai vụ: chiêm (chiêm xuân/đông xuân, rét đầu vụ) và mùa | Ba vụ một năm kiểu Nam Bộ làm mặc định | https://cdn.haiphong.gov.vn/gov-hpg/6871/tintuc/2025/12/1.-kh-sx-vu-chiem-2026-phuong-viet-hoa-sua.signed639005180919298874.pdf (thuật ngữ hiện nay; dùng cho 199x: [unsourced]) |
| Nông nghiệp: công cụ, phơi | Trâu cày, cày bừa gỗ, liềm, máy tuốt đạp chân và máy tuốt động cơ nhỏ [unsourced]; phơi thóc ra đường liên xã, liên thôn | Máy gặt đập liên hợp, máy cấy | Phơi đường: https://baonghean.vn/en/khi-quoc-lo-thanh-san-phoi-10116543.html (nguồn hiện nay, tập quán lâu đời) |
| Xe cộ | Xe đạp (Thống Nhất, Phượng Hoàng, mini Nhật); xe máy hiếm, quý: Cub, Dream II Thái (nhập 1992–93) | Wave α (2002), Air Blade, xe tay ga; "Wave Tàu" Trung Quốc (bùng nổ ~1999–2001); ô tô con | https://vietnamnet.vn/dream-thai-huyen-thoai-gia-10-cay-vang-mot-thoi-vang-bong-219571.html ; https://24hmoney.vn/news/tu-wave-tau-den-o-to-trung-quoc-vi-sao-lich-su-khong-lap-lai-c2a2706266 ; https://vnexpress.net/ky-uc-xe-dap-mot-thoi-gian-kho-2959788.html |
| Điện, TV | Khoảng 50% dân có điện 1993–96, 61% năm 1997 → cúp điện, đèn dầu hợp lý; TV đen trắng, cả xóm xem nhờ, ăng-ten trên cột tre; TV màu chỉ nhà khá giả; VTV3 lên sóng 31/3/1996 | Chảo vệ tinh nhà dân (chỉ cấp phép hạn chế, QĐ 877/TTg 1996), TV màn phẳng, điều hoà | https://cdn.odi.org/media/documents/9155.pdf (Fig. 12) ; https://vietnamnet.vn/chiec-tivi-den-trang-manh-ky-uc-tuyet-voi-cua-the-he-8x-2178008.html ; https://english.vtv.vn/news/looking-back-on-vtv3s-30-year-journey-20260410100334371.htm ; https://luatvietnam.vn/linh-vuc-khac/thong-bao-2433-tb-bc-bo-van-hoa-thong-tin-4083-d6.html |
| Âm thanh, karaoke, loa | Karaoke vào Việt Nam khoảng 1990; dàn loa thùng, đầu băng/đĩa [loại đầu: unsourced]; loa truyền thanh xã trên cột; đài cassette [unsourced] | Loa bluetooth, micro không dây đèn LED | https://tuoitrenews.vn/news/society/20240331/karaoke-progenitors-legacy-remains-in-vietnam/79007.html ; https://vnexpress.net/loa-phuong-3527678.html |
| Đồ vật, nội thất | Sập gụ, tủ gỗ (đặt TV trên/trong tủ), chạn bát, mâm đồng, nồi gang, đèn bão, phích nước, điếu cày, máy khâu con bướm; ghế đẩu gỗ/tre, ghế đẩu nhựa thấp (phổ biến từ đầu 90) | Sofa da, tủ lạnh hai cánh, đèn LED, quạt hơi nước | https://vnexpress.net/nhung-vat-dung-tu-thap-nien-90-3585056.html ; https://vietcetera.com/en/a-brief-history-of-the-vietnamese-plastic-stool |
| Đồ vật: phản, bàn thờ, chum vại, quạt | Phản gỗ, bàn thờ gian giữa, chum vại sành, quạt nan, quạt điện cây | — | Bàn thờ gian giữa: https://vjol.info.vn/tcxd/vi/article/download/249466/223061/397053 ; còn lại [unsourced] |
| Chữ, biển, ký hiệu: tiền | Tiền giấy cotton (gồm 50.000, 100.000 đồng mẫu 1994) | Tiền polymer (từ 17/12/2003), tiền xu (từ 2003) | https://www.numisquare.com/100-000-dong-1994-3472475400.html?lang=fr ; https://nguoiquansat.vn/khong-phai-10-000-hay-200-000-dong-day-moi-la-2-dong-tien-polymer-dau-tien-o-viet-nam-280799.html ; https://baomoi.com/tien-polymer-va-tien-kim-loai-2003-nay-ky-i-c55500355.epi |
| Chữ, biển, ký hiệu: khẩu hiệu, biển hiệu, lịch | Pano kế hoạch hoá gia đình "1–2 con"; băng rôn vải đỏ chữ vàng [unsourced]; biển quán kẻ tay [unsourced]; lịch bloc treo tường [unsourced] | Biển hiệu hộp đèn, bạt in kỹ thuật số, mã QR | https://en.wikipedia.org/wiki/Vietnamese_two-child_policy |
| Pháo Tết (khoá) | Tết trong game có pháo nổ, lấy không khí Tết 1993–94 | Pháo thành trò nguy hiểm, nổ vào người | `owner` 2026-12-05 (D-003). Thực tế: CT 406/TTg 8/8/1994 cấm pháo từ Tết 1995 |
| Hội trâu (khoá) | Hội thi trâu khoẻ, trâu đẹp cho trâu vật nuôi (chuyển thể từ tục miền núi thập niên 60) | Chọi trâu, mổ trâu | `owner` 2026-12-05 (D-002); `design/research/village-events-1990s.md` §3 |
| Ăn uống, lễ hội | Trung thu: đèn ông sao, mâm cỗ, phá cỗ trông trăng; chợ phiên; Tết: bánh chưng, câu đối, cành đào [unsourced]; đá bóng chân đất [unsourced] | Halloween, Giáng sinh làm sự kiện làng; trà sữa | https://special.nhandan.vn/Tettrungthu_truyenthong_lich_su/index.html ; https://vnexpress.net/cho-non-lang-chuong-4733697.html |
| Đồ thời bao cấp (chỉ làm đồ cũ) | Tem phiếu bỏ từ quý II/1989; chỉ xuất hiện như kỷ vật trong tủ | Xếp hàng mua theo tem phiếu như đời sống hiện tại | https://tapchicongthuong.vn/ly-luan-ve-gia-thi-truong-trong-nhung-nam-dau-doi-moi-115814.htm |

## 3. Anachronism watchlist
| Lỗi hay gặp | Đúng là | Source |
|---|---|---|
| Thỏ là con giáp Mão | Mèo | https://www.npr.org/2023/01/21/1150216367/lunar-new-year-vietnam-year-of-cat |
| Bò (ox) cho Sửu; cừu cho Mùi | Trâu; dê | NPR như trên; Mùi dê: `owner` |
| Mái cong vút kiểu Trung Hoa, mái Nhật, cổng torii | Mái ngói đỏ thấp, đầu đao đình cong vừa | https://nhandan.vn/thu-nhi-dinh-bang-post536496.html |
| Áo bà ba làm đồ thường ngày miền Bắc | Áo bà ba là áo Nam Bộ; Bắc: áo cánh, quần sẫm | https://vov.vn/van-hoa/ao-ba-ba-tu-ky-uc-phuong-nam-den-nhung-sang-tao-moi-post1339844.vov ; áo cánh [unsourced] |
| Áo dài, áo tứ thân khi làm đồng | Chỉ ngày hội, sân khấu | https://daidoanket.vn/ve-dep-cua-nhung-chiec-khan-10023754.html |
| Honda Wave α, Air Blade, xe tay ga | Cub, Dream II Thái, xe đạp | https://vnexpress.net/wave-alpha-da-co-mat-tren-thi-truong-2054284.html |
| Wave Tàu tràn ngập làng | Sau ~1999; giữa 90 chưa có | https://24hmoney.vn/news/tu-wave-tau-den-o-to-trung-quoc-vi-sao-lich-su-khong-lap-lai-c2a2706266 |
| Tiền polymer, tiền xu trên UI | Tiền giấy cotton 199x | https://nguoiquansat.vn/khong-phai-10-000-hay-200-000-dong-day-moi-la-2-dong-tien-polymer-dau-tien-o-viet-nam-280799.html |
| Chảo vệ tinh trên mái nhà dân | Ăng-ten râu trên cột tre | https://luatvietnam.vn/linh-vuc-khac/thong-bao-2433-tb-bc-bo-van-hoa-thong-tin-4083-d6.html |
| Đèn LED, pin mặt trời, đèn đường năng lượng mặt trời | Bóng đèn sợi đốt/tuýp, đèn dầu, đèn bão | Đèn bão: https://vnexpress.net/nhung-vat-dung-tu-thap-nien-90-3585056.html ; LED, pin MT: [unsourced] |
| Ghế nhựa tựa lưng monobloc kiểu quán bia hiện nay | Ghế đẩu gỗ/tre, ghế đẩu nhựa thấp | https://vietcetera.com/en/a-brief-history-of-the-vietnamese-plastic-stool |
| Cảnh phục xanh hiện nay, áo phản quang | Be hồng (mẫu 1998); mẫu trước 1998 chưa rõ | https://caselaw.vn/van-ban-phap-luat/120628-nghi-dinh-86-1998-nd-cp-quy-dinh-co-truyen-thong-cong-an-hieu-cap-hieu-phu-hieu-va-trang-phuc-cua-luc-luong-cong-an-nhan-dan |
| Mái tôn xanh đỏ, nhà ống bê tông | Ngói, tường gạch, vôi ve | [unsourced] |
| Biển bạt in, bảng LED, logo ví điện tử | Biển sơn kẻ tay | [unsourced] |
| Ruộng bậc thang, nhà sàn (miền núi) trong làng | Đồng bằng phẳng, nhà trệt | https://vme-en.vass.gov.vn/the-viet/viet-people-559573 |

**Negatives cho prompt:** `no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs.`

## 4. Source corpus
| Work or collection | Status (public domain / licensed / reference only) | Use in game |
|---|---|---|
| Bảo tàng Dân tộc học Việt Nam (nhà Việt ở vườn kiến trúc; triển lãm "Thời bao cấp" 2006: https://www.hnn.us/article/34683) | reference only | Hình khối nhà, đồ dùng, đồ cũ bao cấp |
| Ảnh Albert Kahn 1914–1920 qua Bảo tàng Hà Nội (https://baotanghanoi.com.vn/en/?p=1318) | reference only (bản quyền ảnh chưa kiểm) | Trang phục truyền thống; quá sớm cho 199x, chỉ tham khảo dáng áo |
| Bài hồi ức VnExpress, VietnamNet, Nhân Dân, Tuổi Trẻ (đã trích ở §2) | reference only | Đồ vật, nếp sinh hoạt 199x |
| Văn bản pháp luật (NĐ 86/1998, NĐ 40/1999, QĐ 877/TTg) | public domain [unsourced: căn cứ luật SHTT về văn bản nhà nước] | Trang phục công an, ăng-ten, quy định |
| Mẫu tiền 1990s (NHNN: https://sbv.gov.vn/phat-hanh-tien) | reference only; tái hiện tiền có thể bị hạn chế [unsourced] | Màu, kích thước gợi ý cho icon tiền tự vẽ |
| Tranh Đông Hồ (mẫu cổ) | mẫu cổ: public domain [unsourced]; ảnh và bản in hiện nay: licensed | Đồ trang trí treo tường, Tết |
| Truyện dân gian 12 con giáp Việt | public domain (dân gian) [unsourced] | `/story-bible` |

## 5. Material vocabulary
| Chất liệu / nghề (tiếng Việt) | Dùng ở đâu | Màu, bề mặt cho sa bàn | Source |
|---|---|---|---|
| Ngói ta, ngói mũi hài (ngói vảy cá) | Mái nhà ba gian, cổng | Đỏ cam nung, mép không sắc, rêu ở mép | https://cafeland.vn/tin-tuc/ngoi-mui-hai-la-gi-ung-dung-nhu-the-nao-99832.html (nguồn thương mại) |
| Gạch bát, gạch chỉ | Sân phơi, bậc thềm, tường | Đỏ gạch, ô vuông, mạch vữa xám | [unsourced] |
| Vôi ve | Tường nhà, tường rào | Vàng nhạt hoặc trắng ngà, loang ố, bong mảng | [unsourced] |
| Tre, nứa, giang | Lũy tre, rổ rá, phên, cột ăng-ten, ghế | Xanh lục (sống), vàng rơm (khô) | Cột ăng-ten tre: https://vietnamnet.vn/chiec-tivi-den-trang-manh-ky-uc-tuyet-voi-cua-the-he-8x-2178008.html |
| Rơm rạ | Đống rơm, mái bếp, chuồng | Vàng rơm, sợi thô | [unsourced] |
| Gỗ lim | Cột đình, cửa bức bàn | Nâu sẫm gần đen, bóng mờ | https://nhandan.vn/thu-nhi-dinh-bang-post536496.html |
| Gỗ xoan, gỗ gụ | Khung nhà dân, sập gụ, tủ chè | Xoan: nâu đỏ nhạt; gụ: nâu sẫm bóng | Sập gụ: https://vnexpress.net/nhung-vat-dung-tu-thap-nien-90-3585056.html ; xoan: [unsourced] |
| Đất nện, bùn | Đường làng, bờ ruộng, nền bếp | Nâu đất, vệt bánh xe đạp | [unsourced] |
| Sơn ta (sơn son thếp vàng) | Bàn thờ, hoành phi câu đối, đình | Đỏ son trầm, vàng thếp cũ | [unsourced] |
| Lá nón, vòng tre | Nón lá | Trắng ngà, 16 vòng tre | https://www.vietnamplus.vn/non-la-lang-chuong-ba-lop-la-16-vong-tre-va-hon-nghe-xu-bac-post1131198.vnp |
| Sành, gốm | Chum vại, bể nước mưa | Nâu men da lươn, vết rêu | [unsourced] |
| Nhôm, gang, đồng | Cặp lồng, nồi gang, mâm đồng | Kim loại xỉn, móp nhẹ | https://vnexpress.net/nhung-vat-dung-tu-thap-nien-90-3585056.html |

## 6. Reference library
Ảnh ở `design/material/refs_official/`, chi tiết từng file trong `SOURCES.md` cùng thư mục. **Chỉ tham khảo nội bộ:** không đưa vào game, không đăng trong artifact.

| File | What it shows | Source page | Licence / use |
|---|---|---|---|
| `costume_dep_tien_phong.jpg` | Dép nhựa Tiền Phong | tapchicongthuong.vn (xem §2) | reference only |
| `costume_khan_mo_qua.jpg` | Quan họ: áo tứ thân, khăn mỏ quạ, nón quai thao (ngày hội) | daidoanket.vn (xem §2) | reference only |
| `costume_non_la_chuong.jpg` | Nón lá làng Chuông | vietnamplus.vn (xem §5) | reference only |
| `costume_viet_woman_vme.jpg` | Phụ nữ Việt quàng khăn (năm chụp không rõ) | vme-en.vass.gov.vn (xem §2) | reference only |
| `objects_do_vat_90.jpg` | Máy khâu, bàn là thập niên 90 | vnexpress.net (xem §2) | reference only |
| `objects_tv_den_trang.jpg` | TV vỏ đỏ trong bảo tàng | vietnamnet.vn (xem §2) | reference only |
| `objects_xe_dap.jpg` | Trẻ con với xe đạp | vnexpress.net (xem §2) | reference only |

- Contact sheets passed to image generation: `refs_official/sheet_costume.jpg`, `refs_official/sheet_objects.jpg`.
- **Đã thêm 2026-12-05:** `design/material/refs_open/` (6 ảnh Wikimedia Commons có giấy phép mở, kèm `SOURCES.md`: nhà nông thôn, sân gạch, cổng làng, người cấy lúa, xe đạp VME). Vẫn **thiếu** (xem `refs_open/SOURCES.md`): ao, cổng ngõ, nông cụ, sơ mi 90.
- **Thiếu:** chưa có ảnh kiến trúc (nhà ba gian, đình, sân, cổng, giếng), xe máy giữa 90, loa truyền thanh, trang phục làm đồng thường ngày, công an xã. Các mục này chưa có ảnh tham khảo để đưa vào prompt.

## 7. Sensitivities
| Chủ đề | Cách xử lý | Ai có thể duyệt |
|---|---|---|
| Đình, bàn thờ tổ tiên, thành hoàng | Không đùa trên bàn thờ, không cho nhân vật trèo lên bàn thờ hay mái đình; ông từ (Thìn) kính cẩn; không dùng bàn thờ làm đồ trang trí bán lẻ tuỳ tiện | Nhà dân tộc học (VME), người trông đình |
| Cờ, quốc huy, khẩu hiệu chính trị | Cờ ngày lễ như thật (`owner`); không sửa, không chế cờ và quốc huy; không để nhân vật chế giễu | Chủ dự án; tư vấn pháp lý VN |
| Công an xã (Dần) | Hiền, nhắc nhở vui; không đánh, không vòi tiền, không biếm hoạ lực lượng | Chủ dự án; người chơi thử ở VN |
| Nghèo khó, cúp điện | Cái vui là tình làng nghĩa xóm, không phải thiếu thốn; không đặt nhà nghèo làm trò cười | Chủ dự án (`owner` giọng) |
| Phơi thóc ra đường | Ngoài đời có tai nạn chết người; giữ chuyện vui ở mức nhắc khéo, không thưởng hành vi nguy hiểm cho xe | Chủ dự án. Nguồn: https://baonghean.vn/en/khi-quoc-lo-thanh-san-phoi-10116543.html |
| Thời bao cấp | Chỉ là đồ cũ, kỷ vật; không chính trị hoá | Chủ dự án |
| Ký ức chiến tranh | Không đưa thương binh, bàn thờ liệt sĩ, đài tưởng niệm thành đồ trang trí hay chuyện cười; nếu có thì trang trọng | Cựu chiến binh, nhà sử học |
| Đa dạng dân tộc | Làng là người Kinh đồng bằng; không mượn trang phục dân tộc thiểu số làm "đồ trang trí" | Bảo tàng Dân tộc học Việt Nam |
| Tiền đồng thật | Dùng tiền tự vẽ (`owner`); tái hiện tiền thật có thể vướng quy định [unsourced] | Tư vấn pháp lý |

## 8. Open questions for the owner
**Đã trả lời 2026-12-05** (chuyển thành dòng `owner` ở §2): vật nuôi và cư dân; khẩu hiệu, cờ; tiền trên UI; mức độ có điện và TV màu.

Còn mở:
1. **Trang phục công an xã giữa 90:** chưa tìm được nguồn. Tạm dùng màu be hồng mẫu 1998, hay đồ thường kèm băng đỏ tay, hay chờ tư liệu ảnh?
2. **Ghế nhựa:** nguồn (tạp chí đời sống) nói ghế đẩu nhựa thấp phổ biến từ đầu 90; có dùng không hay chỉ ghế gỗ, tre?
4. **Lễ, lao động chung:** chuyển các dòng cần dùng từ `design/research/village-events-1990s.md` vào §2 trước M4 (đỉnh lũ 1996 ở Hà Nội, tuổi nữ trong pháp lệnh 1988, công cụ đắp đê: chưa có nguồn).
3. **Khẩu hiệu đời sống** (kế hoạch hoá gia đình, an toàn giao thông, "không phơi thóc lấn đường"): có dùng cùng cờ ngày lễ không?
