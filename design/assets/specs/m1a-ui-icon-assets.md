# Asset Specs: UI: icon tiền, exp, nhóm, tranh thẻ, khung UI

> **Source**: design/gdd/tien-va-exp.md; design/gdd/the-chon-1-trong-3.md; design/art/art-bible.md §3, §4, §7
> **Art Bible**: design/art/art-bible.md (Draft; AD-ART-BIBLE CONCERNS accepted) · **Material Bible**: design/material/material-bible.md (CH-ERA: self-checked, chưa phải APPROVE) · **Ngân sách**: docs/architecture/adr-0003-ngan-sach-hieu-nang-mobile.md (Accepted, 60 fps, D-012)
> **Generated**: 2026-12-05 · **Review mode**: solo (`workflow: minimal`)
> **art-director and technical-artist skipped — Solo mode: specs derived in this session from the art bible, material bible and ADR-0003; technical constraints not validated by an agent.** Mọi số tam giác, texture, vật liệu, xương, LOD lấy từ bảng tài sản của ADR-0003 (nhãn *G* = guessed, chờ spike giữa M1a). Không tạo kích thước texture mới ngoài 1024/512/256 (art bible §8).
> **CH-ERA-ACCURACY: not run** — chưa chạy cổng `cultural-historian` cho các prompt này. **Phải chạy trước khi dùng bất kỳ prompt nào để sinh ảnh hàng loạt hoặc trả phí** (roadmap M1a: mỗi ảnh qua CH-ERA-ACCURACY). Mục `[unsourced]` của MB được gắn cờ ngay trong từng tài sản.
> **Status**: 19 assets specced / 0 approved / 0 in production / 0 done
> **Không đã làm ở đây**: không sinh ảnh, không gọi Tripo, không gọi ElevenLabs, không thêm package.

## Quy ước chung của tệp này

**STYLE (đầu mọi prompt ảnh concept):** Stylized 3D game asset concept, hand-painted albedo look with baked ambient occlusion, soft rounded toy-like bevelled shapes, chunky readable silhouette, oversized countable details (roof tiles, bricks), 'old but warm': lived-in, mossy tile edges, uneven lime-wash, never dirty or shabby. Warm late-morning sun about 5000K, cool blue-violet shadows, camera at a high three-quarter 45 degree view, ONE object centred on a plain warm cream background (#F3E7C9), soft contact shadow only. An ordinary Red River Delta village in northern Vietnam, mid-1990s (1993-1997).

**NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no photoreal PBR, no tilt-shift, no text, no UI, no watermark, no logo.**

> Khác với `design/concept/scenes-v2/style.txt` (không dùng nguyên văn): bỏ "clean, no grime" (art bible §1 nguyên tắc 3: "cũ mà ấm"), bỏ "Unity HDRP / Unreal look" và bloom (pipeline là URP, bloom tắt, ADR-0003), bỏ "plush toy-like anthropomorphic animals with soft fur" (cư dân đứng hai chân, mặc áo cánh; vật nuôi bốn chân, không áo; MB §2 `owner`), bỏ tilt-shift (là hậu kỳ của camera, không nằm trong từng tài sản).

## ASSET-039: Icon tiền

| Field | Value |
|-------|-------|
| Category | UI / 2D sprite |
| Dimensions | 256×256 |
| Format | PNG nền trong suốt, sRGB; đóng gói vào một Sprite Atlas UI |
| Naming | `ui_icon_tien` |
| Texture Res | 256 (đồ nhỏ) / 512 (thẻ), không thêm bậc mới |
| Nền | trong suốt (prompt dùng nền kem để tách, rồi xoá nền) |

**Visual Description:**
Xấp tiền giấy **tự vẽ** buộc lạt (quyết định orchestrator 2026-12-05 sau CH-ERA ảnh: bỏ hẳn hoa văn, lá tre; chỉ giữ xấp tiền): giấy trơn xanh xám nhạt `#8FA88A`, mép mềm, dây lạt rơm. **Không** mệnh giá, không chân dung, không quốc huy, không chữ "đồng" (MB §2 Tiền trên UI `owner`; MB §3). Đọc được ở 24 px. Dùng cho HUD tiền, giá mở ô, giá nâng cấp.

**Art Bible Anchors:**
- §3 Ngữ pháp UI: icon vẽ tay, viền nâu dày, tô phẳng, không emoji
- §4: UI so với thế giới: nền giấy `#F3E7C9`, chữ nâu sẫm `#3B2618`, phẳng, không đổ bóng
- §7: icon vẽ tay; chuyển động 150–250 ms (cho animation sau)
- §4 Màu có nghĩa: Tiền
- MB §2 Tiền trên UI (`owner`)

**Flags (cần xử lý trước khi chốt):**
- Cần mắt người kiểm theo checklist MB §3 (AC cuối của `tien-va-exp.md`): không mệnh giá, không "đồng", không emoji.

**Generation Prompt:**
`Flat hand-drawn game UI icon, thick warm-brown outline (#5A3A28), flat fills with a little paper texture, no gradients, no gloss, no glass blur, no drop shadow, slightly irregular hand-inked line, centred on a plain warm cream background (#F3E7C9). Mid-1990s northern Vietnam village feel. No text, no numbers, no emoji, no five-pointed star, no watermark. Subject: a small bundle of plain hand-drawn soft cotton paper banknotes in pale grey-green (#8FA88A), tied with a straw string, plain blank paper with no pattern, no border, no leaves, no numbers, no portrait, no emblem, no text. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no emoji, no five-pointed star, no red-and-yellow-star combination, no real banknote reproduction, no denomination numbers, no word 'dong', no portrait or emblem, no polymer, no coin, no LED, no smartphone, no glossy pill buttons, no text.`

**Status:** Needed

---

## ASSET-040: Icon exp (hạt thóc)

| Field | Value |
|-------|-------|
| Category | UI / 2D sprite |
| Dimensions | 256×256 |
| Format | PNG nền trong suốt, sRGB; đóng gói vào một Sprite Atlas UI |
| Naming | `ui_icon_exp` |
| Texture Res | 256 (đồ nhỏ) / 512 (thẻ), không thêm bậc mới |
| Nền | trong suốt (prompt dùng nền kem để tách, rồi xoá nền) |

**Visual Description:**
Hạt thóc vàng rơm `#E2A93A`: **ba hạt thóc** xếp nghiêng, vỏ trấu có đầu nhọn và râu nhỏ. Không phải sao (không dùng sao năm cánh). Cũng là sprite hạt thóc bay trong VFX thu hoạch (tái dùng, ghi ở manifest).

**Art Bible Anchors:**
- §3 Ngữ pháp UI: icon vẽ tay, viền nâu dày, tô phẳng, không emoji
- §4: UI so với thế giới: nền giấy `#F3E7C9`, chữ nâu sẫm `#3B2618`, phẳng, không đổ bóng
- §7: icon vẽ tay; chuyển động 150–250 ms (cho animation sau)
- §4 Màu có nghĩa: Exp = hạt thóc vàng rơm; thưởng không bao giờ đỏ
- §4 Cờ: không icon sao năm cánh; xếp hạng dùng bông lúa

**Flags (cần xử lý trước khi chốt):**
- Dùng chung làm VFX "thóc bay": hiệu ứng (số hạt `clamp(ceil(pend_cycles),3,12)`) là VFX riêng, chưa spec ở M1a.

**Generation Prompt:**
`Flat hand-drawn game UI icon, thick warm-brown outline (#5A3A28), flat fills with a little paper texture, no gradients, no gloss, no glass blur, no drop shadow, slightly irregular hand-inked line, centred on a plain warm cream background (#F3E7C9). Mid-1990s northern Vietnam village feel. No text, no numbers, no emoji, no five-pointed star, no watermark. Subject: three golden rice grains (thoc) arranged diagonally, husk with pointed tips and a tiny awn, warm straw-yellow (#E2A93A). NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no emoji, no five-pointed star, no red-and-yellow-star combination, no real banknote reproduction, no denomination numbers, no word 'dong', no portrait or emblem, no polymer, no coin, no LED, no smartphone, no glossy pill buttons, no text.`

**Status:** Needed

---

## ASSET-041: Icon nhóm: Ruộng

| Field | Value |
|-------|-------|
| Category | UI / 2D sprite |
| Dimensions | 256×256 |
| Format | PNG nền trong suốt, sRGB; đóng gói vào một Sprite Atlas UI |
| Naming | `ui_icon_nhom_ruong` |
| Texture Res | 256 (đồ nhỏ) / 512 (thẻ), không thêm bậc mới |
| Nền | trong suốt (prompt dùng nền kem để tách, rồi xoá nền) |

**Visual Description:**
Biểu tượng nhóm dùng trên thẻ (#12 quy tắc 3) và trên huy hiệu: a golden rice ear with a curved drooping head. Một hình đơn giản, bóng dáng đọc được ở 48 px; phân biệt nhóm bằng hình dạng, không chỉ màu (art bible §4 mù màu).

**Art Bible Anchors:**
- §3 Ngữ pháp UI: icon vẽ tay, viền nâu dày, tô phẳng, không emoji
- §4: UI so với thế giới: nền giấy `#F3E7C9`, chữ nâu sẫm `#3B2618`, phẳng, không đổ bóng
- §7: icon vẽ tay; chuyển động 150–250 ms (cho animation sau)
- §4: không thông tin chỉ dựa vào màu
- §3 Ngữ pháp UI

**Generation Prompt:**
`Flat hand-drawn game UI icon, thick warm-brown outline (#5A3A28), flat fills with a little paper texture, no gradients, no gloss, no glass blur, no drop shadow, slightly irregular hand-inked line, centred on a plain warm cream background (#F3E7C9). Mid-1990s northern Vietnam village feel. No text, no numbers, no emoji, no five-pointed star, no watermark. Subject: a simple hand-drawn icon of a golden rice ear with a curved drooping head. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no emoji, no five-pointed star, no red-and-yellow-star combination, no real banknote reproduction, no denomination numbers, no word 'dong', no portrait or emblem, no polymer, no coin, no LED, no smartphone, no glossy pill buttons, no text. Setting: Red River Delta village, northern Vietnam, 1993-1997. NEGATIVE watchlist: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no Japanese or Chinese garden, no scooters, no cars, no satellite dishes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no torii, no separate house behind, no key-fret or cloud-scroll border.`

**Status:** Needed

---

## ASSET-042: Icon nhóm: Cây cối

| Field | Value |
|-------|-------|
| Category | UI / 2D sprite |
| Dimensions | 256×256 |
| Format | PNG nền trong suốt, sRGB; đóng gói vào một Sprite Atlas UI |
| Naming | `ui_icon_nhom_caycoi` |
| Texture Res | 256 (đồ nhỏ) / 512 (thẻ), không thêm bậc mới |
| Nền | trong suốt (prompt dùng nền kem để tách, rồi xoá nền) |

**Visual Description:**
Biểu tượng nhóm dùng trên thẻ (#12 quy tắc 3) và trên huy hiệu: a round leafy tree with small oval leaves (guava-like) beside a low A-frame bamboo trellis, plain background. Một hình đơn giản, bóng dáng đọc được ở 48 px; phân biệt nhóm bằng hình dạng, không chỉ màu (art bible §4 mù màu).

**Art Bible Anchors:**
- §3 Ngữ pháp UI: icon vẽ tay, viền nâu dày, tô phẳng, không emoji
- §4: UI so với thế giới: nền giấy `#F3E7C9`, chữ nâu sẫm `#3B2618`, phẳng, không đổ bóng
- §7: icon vẽ tay; chuyển động 150–250 ms (cho animation sau)
- §4: không thông tin chỉ dựa vào màu
- §3 Ngữ pháp UI

**Generation Prompt:**
`Flat hand-drawn game UI icon, thick warm-brown outline (#5A3A28), flat fills with a little paper texture, no gradients, no gloss, no glass blur, no drop shadow, slightly irregular hand-inked line, centred on a plain warm cream background (#F3E7C9). Mid-1990s northern Vietnam village feel. No text, no numbers, no emoji, no five-pointed star, no watermark. Subject: a simple hand-drawn icon of a round leafy tree with small oval leaves (guava-like) beside a low A-frame bamboo trellis, plain background. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no emoji, no five-pointed star, no red-and-yellow-star combination, no real banknote reproduction, no denomination numbers, no word 'dong', no portrait or emblem, no polymer, no coin, no LED, no smartphone, no glossy pill buttons, no text. Setting: Red River Delta village, northern Vietnam, 1993-1997. NEGATIVE watchlist: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no Japanese or Chinese garden, no scooters, no cars, no satellite dishes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no torii, no separate house behind, no key-fret or cloud-scroll border.`

**Status:** Needed

---

## ASSET-043: Icon nhóm: Máy móc

| Field | Value |
|-------|-------|
| Category | UI / 2D sprite |
| Dimensions | 256×256 |
| Format | PNG nền trong suốt, sRGB; đóng gói vào một Sprite Atlas UI |
| Naming | `ui_icon_nhom_maymoc` |
| Texture Res | 256 (đồ nhỏ) / 512 (thẻ), không thêm bậc mới |
| Nền | trong suốt (prompt dùng nền kem để tách, rồi xoá nền) |

**Visual Description:**
Biểu tượng nhóm dùng trên thẻ (#12 quy tắc 3) và trên huy hiệu: a wooden foot pedal beside a rice threshing drum. Một hình đơn giản, bóng dáng đọc được ở 48 px; phân biệt nhóm bằng hình dạng, không chỉ màu (art bible §4 mù màu).

**Art Bible Anchors:**
- §3 Ngữ pháp UI: icon vẽ tay, viền nâu dày, tô phẳng, không emoji
- §4: UI so với thế giới: nền giấy `#F3E7C9`, chữ nâu sẫm `#3B2618`, phẳng, không đổ bóng
- §7: icon vẽ tay; chuyển động 150–250 ms (cho animation sau)
- §4: không thông tin chỉ dựa vào màu
- §3 Ngữ pháp UI

**Flags (cần xử lý trước khi chốt):**
- **[unsourced — stylized]** (D-016, orchestrator 2026-12-05): không có nguồn ảnh cho vật này; cách điệu theo hình khối Bắc Bộ chung. Vẫn phải qua CH-ERA (prompt và ảnh) để loại kiểu Trung, Nhật và lỗi thời đại.

**Generation Prompt:**
`Flat hand-drawn game UI icon, thick warm-brown outline (#5A3A28), flat fills with a little paper texture, no gradients, no gloss, no glass blur, no drop shadow, slightly irregular hand-inked line, centred on a plain warm cream background (#F3E7C9). Mid-1990s northern Vietnam village feel. No text, no numbers, no emoji, no five-pointed star, no watermark. Subject: a simple hand-drawn icon of a wooden foot pedal beside a rice threshing drum. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no emoji, no five-pointed star, no red-and-yellow-star combination, no real banknote reproduction, no denomination numbers, no word 'dong', no portrait or emblem, no polymer, no coin, no LED, no smartphone, no glossy pill buttons, no text. Setting: Red River Delta village, northern Vietnam, 1993-1997. NEGATIVE watchlist: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no Japanese or Chinese garden, no scooters, no cars, no satellite dishes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no torii, no separate house behind, no key-fret or cloud-scroll border. ALSO NO: engine.`

**Status:** Needed

---

## ASSET-044: Icon nhóm: Chuồng trại

| Field | Value |
|-------|-------|
| Category | UI / 2D sprite |
| Dimensions | 256×256 |
| Format | PNG nền trong suốt, sRGB; đóng gói vào một Sprite Atlas UI |
| Naming | `ui_icon_nhom_chuongtrai` |
| Texture Res | 256 (đồ nhỏ) / 512 (thẻ), không thêm bậc mới |
| Nền | trong suốt (prompt dùng nền kem để tách, rồi xoá nền) |

**Visual Description:**
Biểu tượng nhóm dùng trên thẻ (#12 quy tắc 3) và trên huy hiệu: a small thatched-roof coop with a fence. Một hình đơn giản, bóng dáng đọc được ở 48 px; phân biệt nhóm bằng hình dạng, không chỉ màu (art bible §4 mù màu).

**Art Bible Anchors:**
- §3 Ngữ pháp UI: icon vẽ tay, viền nâu dày, tô phẳng, không emoji
- §4: UI so với thế giới: nền giấy `#F3E7C9`, chữ nâu sẫm `#3B2618`, phẳng, không đổ bóng
- §7: icon vẽ tay; chuyển động 150–250 ms (cho animation sau)
- §4: không thông tin chỉ dựa vào màu
- §3 Ngữ pháp UI

**Flags (cần xử lý trước khi chốt):**
- **[unsourced — stylized]** (D-016, orchestrator 2026-12-05): không có nguồn ảnh cho vật này; cách điệu theo hình khối Bắc Bộ chung. Vẫn phải qua CH-ERA (prompt và ảnh) để loại kiểu Trung, Nhật và lỗi thời đại.

**Generation Prompt:**
`Flat hand-drawn game UI icon, thick warm-brown outline (#5A3A28), flat fills with a little paper texture, no gradients, no gloss, no glass blur, no drop shadow, slightly irregular hand-inked line, centred on a plain warm cream background (#F3E7C9). Mid-1990s northern Vietnam village feel. No text, no numbers, no emoji, no five-pointed star, no watermark. Subject: a simple hand-drawn icon of a small thatched-roof bamboo coop with a woven bamboo fence. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no emoji, no five-pointed star, no red-and-yellow-star combination, no real banknote reproduction, no denomination numbers, no word 'dong', no portrait or emblem, no polymer, no coin, no LED, no smartphone, no glossy pill buttons, no text. Setting: Red River Delta village, northern Vietnam, 1993-1997. NEGATIVE watchlist: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no Japanese or Chinese garden, no scooters, no cars, no satellite dishes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no torii, no separate house behind, no key-fret or cloud-scroll border. ALSO NO: iron wire cage, picket fence, barn.`

**Status:** Needed

---

## ASSET-045: Tranh thẻ: Ruộng lúa

| Field | Value |
|-------|-------|
| Category | UI / 2D sprite |
| Dimensions | 512×512 |
| Format | PNG nền trong suốt, sRGB; đóng gói vào một Sprite Atlas UI |
| Naming | `ui_the_ruonglua` |
| Texture Res | 256 (đồ nhỏ) / 512 (thẻ), không thêm bậc mới |
| Nền | trong suốt (prompt dùng nền kem để tách, rồi xoá nền) |

**Visual Description:**
Tranh minh hoạ trên thẻ BUILD/UPGRADE cho `ruong_lua`: một vật thể ấm áp trên nền trong suốt, cùng dáng với mô hình lv1 (không phải lv3) để người chơi nhận ra công trình trước khi dựng. Nền kem để ghép trên tờ lịch bloc (khung thẻ ASSET-056).

**Art Bible Anchors:**
- §3 Ngữ pháp UI: icon vẽ tay, viền nâu dày, tô phẳng, không emoji
- §4: UI so với thế giới: nền giấy `#F3E7C9`, chữ nâu sẫm `#3B2618`, phẳng, không đổ bóng
- §7: icon vẽ tay; chuyển động 150–250 ms (cho animation sau)
- §2 (d): thẻ như tờ lịch bloc, tấm bìa kẻ tay; thế giới mờ 40%
- §3: icon vẽ tay

**Flags (cần xử lý trước khi chốt):**
- `icons.png` trong `design/concept/scenes-v2/` đã có 3 tranh thẻ mẫu (máy tuốt, cây bưởi, chuồng gà); chỉ là tham chiếu bố cục, không dùng lại ảnh gốc (art bible §9).

**Generation Prompt:**
`Flat hand-drawn game UI icon, thick warm-brown outline (#5A3A28), flat fills with a little paper texture, no gradients, no gloss, no glass blur, no drop shadow, slightly irregular hand-inked line, centred on a plain warm cream background (#F3E7C9). Mid-1990s northern Vietnam village feel. No text, no numbers, no emoji, no five-pointed star, no watermark. Subject: a warm hand-painted illustration for a card: a small square rice paddy with green rice rows and a bamboo stake, on a small square of earth, one object, flat even lighting, painted look (not a 3D render). NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no emoji, no five-pointed star, no red-and-yellow-star combination, no real banknote reproduction, no denomination numbers, no word 'dong', no portrait or emblem, no polymer, no coin, no LED, no smartphone, no glossy pill buttons, no text. Setting: Red River Delta village, northern Vietnam, 1993-1997. NEGATIVE watchlist: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no Japanese or Chinese garden, no scooters, no cars, no satellite dishes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no torii, no separate house behind, no key-fret or cloud-scroll border.`

**Status:** Needed

---

## ASSET-046: Tranh thẻ: Ruộng màu

| Field | Value |
|-------|-------|
| Category | UI / 2D sprite |
| Dimensions | 512×512 |
| Format | PNG nền trong suốt, sRGB; đóng gói vào một Sprite Atlas UI |
| Naming | `ui_the_ruongmau` |
| Texture Res | 256 (đồ nhỏ) / 512 (thẻ), không thêm bậc mới |
| Nền | trong suốt (prompt dùng nền kem để tách, rồi xoá nền) |

**Visual Description:**
Tranh minh hoạ trên thẻ BUILD/UPGRADE cho `ruong_mau`: một vật thể ấm áp trên nền trong suốt, cùng dáng với mô hình lv1 (không phải lv3) để người chơi nhận ra công trình trước khi dựng. Nền kem để ghép trên tờ lịch bloc (khung thẻ ASSET-056).

**Art Bible Anchors:**
- §3 Ngữ pháp UI: icon vẽ tay, viền nâu dày, tô phẳng, không emoji
- §4: UI so với thế giới: nền giấy `#F3E7C9`, chữ nâu sẫm `#3B2618`, phẳng, không đổ bóng
- §7: icon vẽ tay; chuyển động 150–250 ms (cho animation sau)
- §2 (d): thẻ như tờ lịch bloc, tấm bìa kẻ tay; thế giới mờ 40%
- §3: icon vẽ tay

**Flags (cần xử lý trước khi chốt):**
- `icons.png` trong `design/concept/scenes-v2/` đã có 3 tranh thẻ mẫu (máy tuốt, cây bưởi, chuồng gà); chỉ là tham chiếu bố cục, không dùng lại ảnh gốc (art bible §9).

**Generation Prompt:**
`Flat hand-drawn game UI icon, thick warm-brown outline (#5A3A28), flat fills with a little paper texture, no gradients, no gloss, no glass blur, no drop shadow, slightly irregular hand-inked line, centred on a plain warm cream background (#F3E7C9). Mid-1990s northern Vietnam village feel. No text, no numbers, no emoji, no five-pointed star, no watermark. Subject: a warm hand-painted illustration for a card: two earth rows with maize and sweet-potato vines, plain empty background, no buildings, on a small square of earth, one object, flat even lighting, painted look (not a 3D render). NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no emoji, no five-pointed star, no red-and-yellow-star combination, no real banknote reproduction, no denomination numbers, no word 'dong', no portrait or emblem, no polymer, no coin, no LED, no smartphone, no glossy pill buttons, no text. Setting: Red River Delta village, northern Vietnam, 1993-1997. NEGATIVE watchlist: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no Japanese or Chinese garden, no scooters, no cars, no satellite dishes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no torii, no separate house behind, no key-fret or cloud-scroll border.`

**Status:** Needed

---

## ASSET-047: Tranh thẻ: Giàn mướp

| Field | Value |
|-------|-------|
| Category | UI / 2D sprite |
| Dimensions | 512×512 |
| Format | PNG nền trong suốt, sRGB; đóng gói vào một Sprite Atlas UI |
| Naming | `ui_the_ganmuop` |
| Texture Res | 256 (đồ nhỏ) / 512 (thẻ), không thêm bậc mới |
| Nền | trong suốt (prompt dùng nền kem để tách, rồi xoá nền) |

**Visual Description:**
Tranh minh hoạ trên thẻ BUILD/UPGRADE cho `gian_muop`: một vật thể ấm áp trên nền trong suốt, cùng dáng với mô hình lv1 (không phải lv3) để người chơi nhận ra công trình trước khi dựng. Nền kem để ghép trên tờ lịch bloc (khung thẻ ASSET-056).

**Art Bible Anchors:**
- §3 Ngữ pháp UI: icon vẽ tay, viền nâu dày, tô phẳng, không emoji
- §4: UI so với thế giới: nền giấy `#F3E7C9`, chữ nâu sẫm `#3B2618`, phẳng, không đổ bóng
- §7: icon vẽ tay; chuyển động 150–250 ms (cho animation sau)
- §2 (d): thẻ như tờ lịch bloc, tấm bìa kẻ tay; thế giới mờ 40%
- §3: icon vẽ tay

**Flags (cần xử lý trước khi chốt):**
- `icons.png` trong `design/concept/scenes-v2/` đã có 3 tranh thẻ mẫu (máy tuốt, cây bưởi, chuồng gà); chỉ là tham chiếu bố cục, không dùng lại ảnh gốc (art bible §9).

**Generation Prompt:**
`Flat hand-drawn game UI icon, thick warm-brown outline (#5A3A28), flat fills with a little paper texture, no gradients, no gloss, no glass blur, no drop shadow, slightly irregular hand-inked line, centred on a plain warm cream background (#F3E7C9). Mid-1990s northern Vietnam village feel. No text, no numbers, no emoji, no five-pointed star, no watermark. Subject: a warm hand-painted illustration for a card: a bamboo trellis with loofah gourds hanging, on a small square of earth, one object, flat even lighting, painted look (not a 3D render). NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no emoji, no five-pointed star, no red-and-yellow-star combination, no real banknote reproduction, no denomination numbers, no word 'dong', no portrait or emblem, no polymer, no coin, no LED, no smartphone, no glossy pill buttons, no text. Setting: Red River Delta village, northern Vietnam, 1993-1997. NEGATIVE watchlist: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no Japanese or Chinese garden, no scooters, no cars, no satellite dishes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no torii, no separate house behind, no key-fret or cloud-scroll border.`

**Status:** Needed

---

## ASSET-048: Tranh thẻ: Vườn chuối

| Field | Value |
|-------|-------|
| Category | UI / 2D sprite |
| Dimensions | 512×512 |
| Format | PNG nền trong suốt, sRGB; đóng gói vào một Sprite Atlas UI |
| Naming | `ui_the_vuonchuoi` |
| Texture Res | 256 (đồ nhỏ) / 512 (thẻ), không thêm bậc mới |
| Nền | trong suốt (prompt dùng nền kem để tách, rồi xoá nền) |

**Visual Description:**
Tranh minh hoạ trên thẻ BUILD/UPGRADE cho `vuon_chuoi`: một vật thể ấm áp trên nền trong suốt, cùng dáng với mô hình lv1 (không phải lv3) để người chơi nhận ra công trình trước khi dựng. Nền kem để ghép trên tờ lịch bloc (khung thẻ ASSET-056).

**Art Bible Anchors:**
- §3 Ngữ pháp UI: icon vẽ tay, viền nâu dày, tô phẳng, không emoji
- §4: UI so với thế giới: nền giấy `#F3E7C9`, chữ nâu sẫm `#3B2618`, phẳng, không đổ bóng
- §7: icon vẽ tay; chuyển động 150–250 ms (cho animation sau)
- §2 (d): thẻ như tờ lịch bloc, tấm bìa kẻ tay; thế giới mờ 40%
- §3: icon vẽ tay

**Flags (cần xử lý trước khi chốt):**
- `icons.png` trong `design/concept/scenes-v2/` đã có 3 tranh thẻ mẫu (máy tuốt, cây bưởi, chuồng gà); chỉ là tham chiếu bố cục, không dùng lại ảnh gốc (art bible §9).

**Generation Prompt:**
`Flat hand-drawn game UI icon, thick warm-brown outline (#5A3A28), flat fills with a little paper texture, no gradients, no gloss, no glass blur, no drop shadow, slightly irregular hand-inked line, centred on a plain warm cream background (#F3E7C9). Mid-1990s northern Vietnam village feel. No text, no numbers, no emoji, no five-pointed star, no watermark. Subject: a warm hand-painted illustration for a card: a banana plant with a yellow bunch, on a small square of earth, one object, flat even lighting, painted look (not a 3D render). NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no emoji, no five-pointed star, no red-and-yellow-star combination, no real banknote reproduction, no denomination numbers, no word 'dong', no portrait or emblem, no polymer, no coin, no LED, no smartphone, no glossy pill buttons, no text. Setting: Red River Delta village, northern Vietnam, 1993-1997. NEGATIVE watchlist: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no Japanese or Chinese garden, no scooters, no cars, no satellite dishes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no torii, no separate house behind, no key-fret or cloud-scroll border.`

**Status:** Needed

---

## ASSET-049: Tranh thẻ: Máy tuốt lúa đạp chân

| Field | Value |
|-------|-------|
| Category | UI / 2D sprite |
| Dimensions | 512×512 |
| Format | PNG nền trong suốt, sRGB; đóng gói vào một Sprite Atlas UI |
| Naming | `ui_the_maytuotdapchan` |
| Texture Res | 256 (đồ nhỏ) / 512 (thẻ), không thêm bậc mới |
| Nền | trong suốt (prompt dùng nền kem để tách, rồi xoá nền) |

**Visual Description:**
Tranh minh hoạ trên thẻ BUILD/UPGRADE cho `may_tuot_dap_chan`: một vật thể ấm áp trên nền trong suốt, cùng dáng với mô hình lv1 (không phải lv3) để người chơi nhận ra công trình trước khi dựng. Nền kem để ghép trên tờ lịch bloc (khung thẻ ASSET-056).

**Art Bible Anchors:**
- §3 Ngữ pháp UI: icon vẽ tay, viền nâu dày, tô phẳng, không emoji
- §4: UI so với thế giới: nền giấy `#F3E7C9`, chữ nâu sẫm `#3B2618`, phẳng, không đổ bóng
- §7: icon vẽ tay; chuyển động 150–250 ms (cho animation sau)
- §2 (d): thẻ như tờ lịch bloc, tấm bìa kẻ tay; thế giới mờ 40%
- §3: icon vẽ tay

**Flags (cần xử lý trước khi chốt):**
- `icons.png` trong `design/concept/scenes-v2/` đã có 3 tranh thẻ mẫu (máy tuốt, cây bưởi, chuồng gà); chỉ là tham chiếu bố cục, không dùng lại ảnh gốc (art bible §9).
- **[unsourced — stylized]** (D-016, orchestrator 2026-12-05): không có nguồn ảnh cho vật này; cách điệu theo hình khối Bắc Bộ chung. Vẫn phải qua CH-ERA (prompt và ảnh) để loại kiểu Trung, Nhật và lỗi thời đại.

**Generation Prompt:**
`Flat hand-drawn game UI icon, thick warm-brown outline (#5A3A28), flat fills with a little paper texture, no gradients, no gloss, no glass blur, no drop shadow, slightly irregular hand-inked line, centred on a plain warm cream background (#F3E7C9). Mid-1990s northern Vietnam village feel. No text, no numbers, no emoji, no five-pointed star, no watermark. Subject: a warm hand-painted illustration for a card: a wooden foot-pedal rice thresher with a bundle of rice, on a small square of earth, one object, flat even lighting, painted look (not a 3D render). NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no emoji, no five-pointed star, no red-and-yellow-star combination, no real banknote reproduction, no denomination numbers, no word 'dong', no portrait or emblem, no polymer, no coin, no LED, no smartphone, no glossy pill buttons, no text. Setting: Red River Delta village, northern Vietnam, 1993-1997. NEGATIVE watchlist: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no Japanese or Chinese garden, no scooters, no cars, no satellite dishes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no torii, no separate house behind, no key-fret or cloud-scroll border. ALSO NO: engine.`

**Status:** Needed

---

## ASSET-050: Tranh thẻ: Cối xay thóc

| Field | Value |
|-------|-------|
| Category | UI / 2D sprite |
| Dimensions | 512×512 |
| Format | PNG nền trong suốt, sRGB; đóng gói vào một Sprite Atlas UI |
| Naming | `ui_the_coixaythoc` |
| Texture Res | 256 (đồ nhỏ) / 512 (thẻ), không thêm bậc mới |
| Nền | trong suốt (prompt dùng nền kem để tách, rồi xoá nền) |

**Visual Description:**
Tranh minh hoạ trên thẻ BUILD/UPGRADE cho `coi_xay_thoc`: một vật thể ấm áp trên nền trong suốt, cùng dáng với mô hình lv1 (không phải lv3) để người chơi nhận ra công trình trước khi dựng. Nền kem để ghép trên tờ lịch bloc (khung thẻ ASSET-056).

**Art Bible Anchors:**
- §3 Ngữ pháp UI: icon vẽ tay, viền nâu dày, tô phẳng, không emoji
- §4: UI so với thế giới: nền giấy `#F3E7C9`, chữ nâu sẫm `#3B2618`, phẳng, không đổ bóng
- §7: icon vẽ tay; chuyển động 150–250 ms (cho animation sau)
- §2 (d): thẻ như tờ lịch bloc, tấm bìa kẻ tay; thế giới mờ 40%
- §3: icon vẽ tay

**Flags (cần xử lý trước khi chốt):**
- CH-ERA lần 2: **cối xay kiểu Bắc Bộ không có nguồn ảnh**: cách điệu theo D-016 (cối đất trát, răng gỗ, cần đẩy kéo treo dây); không chờ ảnh bảo tàng; CH-ERA ảnh phải loại cối đá kiểu Tàu/Nhật và tay quay chữ L.
- `icons.png` trong `design/concept/scenes-v2/` đã có 3 tranh thẻ mẫu (máy tuốt, cây bưởi, chuồng gà); chỉ là tham chiếu bố cục, không dùng lại ảnh gốc (art bible §9).
- **[unsourced — stylized]** (D-016, orchestrator 2026-12-05): không có nguồn ảnh cho vật này; cách điệu theo hình khối Bắc Bộ chung. Vẫn phải qua CH-ERA (prompt và ảnh) để loại kiểu Trung, Nhật và lỗi thời đại.

**Generation Prompt:**
`Flat hand-drawn game UI icon, thick warm-brown outline (#5A3A28), flat fills with a little paper texture, no gradients, no gloss, no glass blur, no drop shadow, slightly irregular hand-inked line, centred on a plain warm cream background (#F3E7C9). Mid-1990s northern Vietnam village feel. No text, no numbers, no emoji, no five-pointed star, no watermark. Subject: a warm hand-painted illustration for a card: a hand-pushed rice mill: a round wooden drum bin (thung go) on a low brick base with clay-and-wood millstones inside, a long push-pull wooden lever hanging from a rope tied to a LOW short A-frame of two bamboo poles (no tall post, no tall beam, no gallows shape), a flat round bamboo tray beside it, on a small square of earth, one object, flat even lighting, painted look (not a 3D render). NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no emoji, no five-pointed star, no red-and-yellow-star combination, no real banknote reproduction, no denomination numbers, no word 'dong', no portrait or emblem, no polymer, no coin, no LED, no smartphone, no glossy pill buttons, no text. Setting: Red River Delta village, northern Vietnam, 1993-1997. NEGATIVE watchlist: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no Japanese or Chinese garden, no scooters, no cars, no satellite dishes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no torii, no separate house behind, no key-fret or cloud-scroll border. ALSO NO: pestle and mortar, rice pounder, granite or carved stone quern, L-shaped crank handle, donkey or ox.`

**Status:** Needed

---

## ASSET-051: Tranh thẻ: Chuồng gà

| Field | Value |
|-------|-------|
| Category | UI / 2D sprite |
| Dimensions | 512×512 |
| Format | PNG nền trong suốt, sRGB; đóng gói vào một Sprite Atlas UI |
| Naming | `ui_the_chuongga` |
| Texture Res | 256 (đồ nhỏ) / 512 (thẻ), không thêm bậc mới |
| Nền | trong suốt (prompt dùng nền kem để tách, rồi xoá nền) |

**Visual Description:**
Tranh minh hoạ trên thẻ BUILD/UPGRADE cho `chuong_ga`: một vật thể ấm áp trên nền trong suốt, cùng dáng với mô hình lv1 (không phải lv3) để người chơi nhận ra công trình trước khi dựng. Nền kem để ghép trên tờ lịch bloc (khung thẻ ASSET-056).

**Art Bible Anchors:**
- §3 Ngữ pháp UI: icon vẽ tay, viền nâu dày, tô phẳng, không emoji
- §4: UI so với thế giới: nền giấy `#F3E7C9`, chữ nâu sẫm `#3B2618`, phẳng, không đổ bóng
- §7: icon vẽ tay; chuyển động 150–250 ms (cho animation sau)
- §2 (d): thẻ như tờ lịch bloc, tấm bìa kẻ tay; thế giới mờ 40%
- §3: icon vẽ tay

**Flags (cần xử lý trước khi chốt):**
- `icons.png` trong `design/concept/scenes-v2/` đã có 3 tranh thẻ mẫu (máy tuốt, cây bưởi, chuồng gà); chỉ là tham chiếu bố cục, không dùng lại ảnh gốc (art bible §9).
- **[unsourced — stylized]** (D-016, orchestrator 2026-12-05): không có nguồn ảnh cho vật này; cách điệu theo hình khối Bắc Bộ chung. Vẫn phải qua CH-ERA (prompt và ảnh) để loại kiểu Trung, Nhật và lỗi thời đại.

**Generation Prompt:**
`Flat hand-drawn game UI icon, thick warm-brown outline (#5A3A28), flat fills with a little paper texture, no gradients, no gloss, no glass blur, no drop shadow, slightly irregular hand-inked line, centred on a plain warm cream background (#F3E7C9). Mid-1990s northern Vietnam village feel. No text, no numbers, no emoji, no five-pointed star, no watermark. Subject: a warm hand-painted illustration for a card: a bamboo-and-thatch chicken coop with a brown hen and two yellow chicks, on a small square of earth, one object, flat even lighting, painted look (not a 3D render). NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no emoji, no five-pointed star, no red-and-yellow-star combination, no real banknote reproduction, no denomination numbers, no word 'dong', no portrait or emblem, no polymer, no coin, no LED, no smartphone, no glossy pill buttons, no text. Setting: Red River Delta village, northern Vietnam, 1993-1997. NEGATIVE watchlist: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no Japanese or Chinese garden, no scooters, no cars, no satellite dishes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no torii, no separate house behind, no key-fret or cloud-scroll border. ALSO NO: iron cage, European henhouse.`

**Status:** Needed

---

## ASSET-052: Tranh thẻ: Ao cá

| Field | Value |
|-------|-------|
| Category | UI / 2D sprite |
| Dimensions | 512×512 |
| Format | PNG nền trong suốt, sRGB; đóng gói vào một Sprite Atlas UI |
| Naming | `ui_the_aoca` |
| Texture Res | 256 (đồ nhỏ) / 512 (thẻ), không thêm bậc mới |
| Nền | trong suốt (prompt dùng nền kem để tách, rồi xoá nền) |

**Visual Description:**
Tranh minh hoạ trên thẻ BUILD/UPGRADE cho `ao_ca`: một vật thể ấm áp trên nền trong suốt, cùng dáng với mô hình lv1 (không phải lv3) để người chơi nhận ra công trình trước khi dựng. Nền kem để ghép trên tờ lịch bloc (khung thẻ ASSET-056).

**Art Bible Anchors:**
- §3 Ngữ pháp UI: icon vẽ tay, viền nâu dày, tô phẳng, không emoji
- §4: UI so với thế giới: nền giấy `#F3E7C9`, chữ nâu sẫm `#3B2618`, phẳng, không đổ bóng
- §7: icon vẽ tay; chuyển động 150–250 ms (cho animation sau)
- §2 (d): thẻ như tờ lịch bloc, tấm bìa kẻ tay; thế giới mờ 40%
- §3: icon vẽ tay

**Flags (cần xử lý trước khi chốt):**
- `icons.png` trong `design/concept/scenes-v2/` đã có 3 tranh thẻ mẫu (máy tuốt, cây bưởi, chuồng gà); chỉ là tham chiếu bố cục, không dùng lại ảnh gốc (art bible §9).
- **[unsourced — stylized]** (D-016, orchestrator 2026-12-05): không có nguồn ảnh cho vật này; cách điệu theo hình khối Bắc Bộ chung. Vẫn phải qua CH-ERA (prompt và ảnh) để loại kiểu Trung, Nhật và lỗi thời đại.

**Generation Prompt:**
`Flat hand-drawn game UI icon, thick warm-brown outline (#5A3A28), flat fills with a little paper texture, no gradients, no gloss, no glass blur, no drop shadow, slightly irregular hand-inked line, centred on a plain warm cream background (#F3E7C9). Mid-1990s northern Vietnam village feel. No text, no numbers, no emoji, no five-pointed star, no watermark. Subject: a warm hand-painted illustration for a card: a small square village fish pond with earthen banks, a few brick steps down to murky green water and a patch of duckweed, on a small square of earth, one object, flat even lighting, painted look (not a 3D render). NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no emoji, no five-pointed star, no red-and-yellow-star combination, no real banknote reproduction, no denomination numbers, no word 'dong', no portrait or emblem, no polymer, no coin, no LED, no smartphone, no glossy pill buttons, no text. Setting: Red River Delta village, northern Vietnam, 1993-1997. NEGATIVE watchlist: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no Japanese or Chinese garden, no scooters, no cars, no satellite dishes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no torii, no separate house behind, no key-fret or cloud-scroll border. ALSO NO: arched bridge.`

**Status:** Needed

---

## ASSET-053: Icon "Quà lên cấp"

| Field | Value |
|-------|-------|
| Category | UI / 2D sprite |
| Dimensions | 256×256 |
| Format | PNG nền trong suốt, sRGB; đóng gói vào một Sprite Atlas UI |
| Naming | `ui_icon_quatien` |
| Texture Res | 256 (đồ nhỏ) / 512 (thẻ), không thêm bậc mới |
| Nền | trong suốt (prompt dùng nền kem để tách, rồi xoá nền) |

**Visual Description:**
Biểu tượng thẻ thưởng `tien` khi hết ứng viên (#12 Edge Cases): một xấp tiền giấy tự vẽ buộc **dải lụa vàng thóc có nơ**, kèm vài tia sáng nhỏ (không sao năm cánh). Khác ASSET-039 (xấp tiền trơn buộc lạt). **Orchestrator yêu cầu dải lụa ĐỎ; art bible §4 ghi "Thưởng: vàng rơm và ánh trắng ngà, không bao giờ đỏ" nên spec dùng vàng thóc; chờ orchestrator xác nhận nếu vẫn muốn đỏ.** Thẻ "Quà lên cấp" được chủ dự án giữ (D-013).

**Art Bible Anchors:**
- §3 Ngữ pháp UI: icon vẽ tay, viền nâu dày, tô phẳng, không emoji
- §4: UI so với thế giới: nền giấy `#F3E7C9`, chữ nâu sẫm `#3B2618`, phẳng, không đổ bóng
- §7: icon vẽ tay; chuyển động 150–250 ms (cho animation sau)
- §4: tiền tự vẽ

**Flags (cần xử lý trước khi chốt):**
- Thẻ "Quà lên cấp" đã được giữ (D-013): spec bắt buộc.

**Generation Prompt:**
`Flat hand-drawn game UI icon, thick warm-brown outline (#5A3A28), flat fills with a little paper texture, no gradients, no gloss, no glass blur, no drop shadow, slightly irregular hand-inked line, centred on a plain warm cream background (#F3E7C9). Mid-1990s northern Vietnam village feel. No text, no numbers, no emoji, no five-pointed star, no watermark. Subject: a small stack of plain hand-drawn fictional banknotes in pale grey-green tied with a golden-yellow (straw-gold) silk ribbon with a bow, a few tiny soft sparkle rays around it (round glints, not stars), no numbers, no text, no red ribbon. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no emoji, no five-pointed star, no red-and-yellow-star combination, no real banknote reproduction, no denomination numbers, no word 'dong', no portrait or emblem, no polymer, no coin, no LED, no smartphone, no glossy pill buttons, no text.`

**Status:** Needed

---

## ASSET-054: Khung HUD mỏng (9-slice)

| Field | Value |
|-------|-------|
| Category | UI / 2D sprite |
| Dimensions | 256×256, 9-slice, biên cắt 24 px (viền hiển thị ≈ 2–3 px ở màn 1080) |
| Format | PNG nền trong suốt, sRGB; đóng gói vào một Sprite Atlas UI |
| Naming | `ui_khung_hud` |
| Texture Res | 256 (đồ nhỏ) / 512 (thẻ), không thêm bậc mới |
| Nền | trong suốt (prompt dùng nền kem để tách, rồi xoá nền) |

**Visual Description:**
Khung nhỏ cho HUD khi đi bộ: tiền, exp, cấp. Viền **mỏng**, dáng chữ nhật bo góc vừa, giấy ngà `#F3E7C9`, viền nâu gỗ `#5A3A28`, phẳng, không đổ bóng. Chứa đủ chỗ cho icon ASSET-039/040 và chữ Be Vietnam Pro Regular. Thanh exp là fill riêng dùng màu vàng thóc `#E2A93A` (một sprite 9-slice nền thanh gộp vào khung này).

**Art Bible Anchors:**
- §3 Ngữ pháp UI: icon vẽ tay, viền nâu dày, tô phẳng, không emoji
- §4: UI so với thế giới: nền giấy `#F3E7C9`, chữ nâu sẫm `#3B2618`, phẳng, không đổ bóng
- §7: icon vẽ tay; chuyển động 150–250 ms (cho animation sau)
- §7 Khung (`owner`): HUD khi đi bộ viền mỏng, nhỏ
- §7 UX: HUD ở mép trên, không che joystick và nút

**Flags (cần xử lý trước khi chốt):**
- Bảng "tiền/exp/cấp" trên HUD cần chữ Be Vietnam Pro Regular/Thin (đã có OFL.txt, M0). Không bake chữ vào sprite (ADR-0005: VI/EN).

**Generation Prompt:**
`Flat hand-drawn game UI icon, thick warm-brown outline (#5A3A28), flat fills with a little paper texture, no gradients, no gloss, no glass blur, no drop shadow, slightly irregular hand-inked line, centred on a plain warm cream background (#F3E7C9). Mid-1990s northern Vietnam village feel. No text, no numbers, no emoji, no five-pointed star, no watermark. Subject: a thin hand-drawn rounded-rectangle UI panel, off-white paper (#F3E7C9) with a thin warm-brown (#5A3A28) border, flat, no shadow, 9-slice friendly, empty inside. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no emoji, no five-pointed star, no red-and-yellow-star combination, no real banknote reproduction, no denomination numbers, no word 'dong', no portrait or emblem, no polymer, no coin, no LED, no smartphone, no glossy pill buttons, no text.`

**Status:** Needed

---

## ASSET-055: Khung menu dày (9-slice)

| Field | Value |
|-------|-------|
| Category | UI / 2D sprite |
| Dimensions | 512×512, 9-slice, biên cắt 64 px |
| Format | PNG nền trong suốt, sRGB; đóng gói vào một Sprite Atlas UI |
| Naming | `ui_khung_menu` |
| Texture Res | 256 (đồ nhỏ) / 512 (thẻ), không thêm bậc mới |
| Nền | trong suốt (prompt dùng nền kem để tách, rồi xoá nền) |

**Visual Description:**
Khung cho menu, cửa hàng, màn vắng mặt (#13/#31): viền gỗ **dày**, dáng biển gỗ kẻ tay, giấy nâu-ngà ở trong, đóng đinh nhỏ ở bốn góc. Không bo kiểu viên thuốc bóng, không kính mờ (art bible §3).

**Art Bible Anchors:**
- §3 Ngữ pháp UI: icon vẽ tay, viền nâu dày, tô phẳng, không emoji
- §4: UI so với thế giới: nền giấy `#F3E7C9`, chữ nâu sẫm `#3B2618`, phẳng, không đổ bóng
- §7: icon vẽ tay; chuyển động 150–250 ms (cho animation sau)
- §7 Khung (`owner`): viền gỗ dày chỉ ở menu, thẻ, cửa hàng
- §3 Ngữ pháp UI: biển gỗ kẻ tay, không viên thuốc bóng

**Generation Prompt:**
`Flat hand-drawn game UI icon, thick warm-brown outline (#5A3A28), flat fills with a little paper texture, no gradients, no gloss, no glass blur, no drop shadow, slightly irregular hand-inked line, centred on a plain warm cream background (#F3E7C9). Mid-1990s northern Vietnam village feel. No text, no numbers, no emoji, no five-pointed star, no watermark. Subject: a thick hand-drawn wooden signboard frame, warm-brown (#5A3A28) planks with small nail heads at the corners, off-white (#F3E7C9) paper inside, flat, 9-slice friendly, empty inside. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no emoji, no five-pointed star, no red-and-yellow-star combination, no real banknote reproduction, no denomination numbers, no word 'dong', no portrait or emblem, no polymer, no coin, no LED, no smartphone, no glossy pill buttons, no text.`

**Status:** Needed

---

## ASSET-056: Khung thẻ (tờ lịch bloc)

| Field | Value |
|-------|-------|
| Category | UI / 2D sprite |
| Dimensions | 512×768 (không 9-slice; có vùng tranh 512×512 ở trên và vùng chữ ở dưới) |
| Format | PNG nền trong suốt, sRGB; đóng gói vào một Sprite Atlas UI |
| Naming | `ui_khung_the` |
| Texture Res | 256 (đồ nhỏ) / 512 (thẻ), không thêm bậc mới |
| Nền | trong suốt (prompt dùng nền kem để tách, rồi xoá nền) |

**Visual Description:**
Khung cho thẻ 1 trong 3 (#12): tờ lịch bloc giấy trắng ngà, phẳng, hơi nghiêng 0° (không tilt, art bible §2 d), mép gấp nhẹ. **Không dải đỏ trên đầu, không lỗ treo** (owner 2026-12-05, tránh giống tờ lịch có chỗ điền ngày); khung giấy dó trơn. Phần dưới để tên công trình và dòng hành động (chữ do Be Vietnam Pro vẽ lúc chạy, không bake).

**Art Bible Anchors:**
- §3 Ngữ pháp UI: icon vẽ tay, viền nâu dày, tô phẳng, không emoji
- §4: UI so với thế giới: nền giấy `#F3E7C9`, chữ nâu sẫm `#3B2618`, phẳng, không đổ bóng
- §7: icon vẽ tay; chuyển động 150–250 ms (cho animation sau)
- §2 (d): thẻ như tờ lịch bloc, giấy trắng ngà, phẳng, không tilt-shift
- §7: viền gỗ dày ở thẻ

**Flags (cần xử lý trước khi chốt):**
- **[unsourced — stylized]** (D-016, orchestrator 2026-12-05): không có nguồn ảnh cho vật này; cách điệu theo hình khối Bắc Bộ chung. Vẫn phải qua CH-ERA (prompt và ảnh) để loại kiểu Trung, Nhật và lỗi thời đại.

**Generation Prompt:**
`Flat hand-drawn game UI icon, thick warm-brown outline (#5A3A28), flat fills with a little paper texture, no gradients, no gloss, no glass blur, no drop shadow, slightly irregular hand-inked line, centred on a plain warm cream background (#F3E7C9). Mid-1990s northern Vietnam village feel. No text, no numbers, no emoji, no five-pointed star, no watermark. Subject: a plain flat do-paper card frame, ivory paper (#F3E7C9), thin warm-brown hand-inked border, slightly folded edge, NO red header strip, NO hanging hole, NO date, NO calendar grid, empty picture area on top and empty text area below, flat, no shadow. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no emoji, no five-pointed star, no red-and-yellow-star combination, no real banknote reproduction, no denomination numbers, no word 'dong', no portrait or emblem, no polymer, no coin, no LED, no smartphone, no glossy pill buttons, no text. ALSO NO: Chinese-style red lucky calendar ornaments, zodiac wheel.`

**Status:** Needed

---

## ASSET-057: Nút chính (9-slice)

| Field | Value |
|-------|-------|
| Category | UI / 2D sprite |
| Dimensions | 256×128, 9-slice, biên cắt 32 px; ≥ 48 dp khi hiển thị |
| Format | PNG nền trong suốt, sRGB; đóng gói vào một Sprite Atlas UI |
| Naming | `ui_nut_chinh` |
| Texture Res | 256 (đồ nhỏ) / 512 (thẻ), không thêm bậc mới |
| Nền | trong suốt (prompt dùng nền kem để tách, rồi xoá nền) |

**Visual Description:**
Nút chính (Nhận, Mở, Chọn): chữ nhật bo vừa **đỏ ngói `#C65A3A`**, chữ trắng ngà (do UI vẽ). Trạng thái: bình thường, nhấn (tối hơn), xám (nâu đất dịu, **không đỏ gắt**, `tien-va-exp.md` quy tắc 7). Gồm 3 sprite.

**Art Bible Anchors:**
- §3 Ngữ pháp UI: icon vẽ tay, viền nâu dày, tô phẳng, không emoji
- §4: UI so với thế giới: nền giấy `#F3E7C9`, chữ nâu sẫm `#3B2618`, phẳng, không đổ bóng
- §7: icon vẽ tay; chuyển động 150–250 ms (cho animation sau)
- §4 UI so với thế giới: nút chính màu đỏ ngói
- §7 UX: vùng chạm ≥ 44 pt
- Đỏ ngói khác đỏ cờ `#DA251D` (art bible §4): không dùng đỏ cờ trong UI

**Generation Prompt:**
`Flat hand-drawn game UI icon, thick warm-brown outline (#5A3A28), flat fills with a little paper texture, no gradients, no gloss, no glass blur, no drop shadow, slightly irregular hand-inked line, centred on a plain warm cream background (#F3E7C9). Mid-1990s northern Vietnam village feel. No text, no numbers, no emoji, no five-pointed star, no watermark. Subject: a flat hand-drawn rounded-rectangle button in tile red (#C65A3A) with a thin brown outline, empty, plus a pressed darker version and a muted earthy-brown disabled version. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no emoji, no five-pointed star, no red-and-yellow-star combination, no real banknote reproduction, no denomination numbers, no word 'dong', no portrait or emblem, no polymer, no coin, no LED, no smartphone, no glossy pill buttons, no text.`

**Status:** Needed

---

