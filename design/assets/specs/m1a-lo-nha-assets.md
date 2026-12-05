# Asset Specs: Hệ thống: Lô nhà và ô đất (#2)

> **Source**: design/gdd/lo-nha-va-o-dat.md; design/concept/layout-plan.md; production/roadmap.md M1a
> **Art Bible**: design/art/art-bible.md (Draft; AD-ART-BIBLE CONCERNS accepted) · **Material Bible**: design/material/material-bible.md (CH-ERA: self-checked, chưa phải APPROVE) · **Ngân sách**: docs/architecture/adr-0003-ngan-sach-hieu-nang-mobile.md (Accepted, 60 fps, D-012)
> **Generated**: 2026-12-05 · **Review mode**: solo (`workflow: minimal`)
> **art-director and technical-artist skipped — Solo mode: specs derived in this session from the art bible, material bible and ADR-0003; technical constraints not validated by an agent.** Mọi số tam giác, texture, vật liệu, xương, LOD lấy từ bảng tài sản của ADR-0003 (nhãn *G* = guessed, chờ spike giữa M1a). Không tạo kích thước texture mới ngoài 1024/512/256 (art bible §8).
> **CH-ERA-ACCURACY: not run** — chưa chạy cổng `cultural-historian` cho các prompt này. **Phải chạy trước khi dùng bất kỳ prompt nào để sinh ảnh hàng loạt hoặc trả phí** (roadmap M1a: mỗi ảnh qua CH-ERA-ACCURACY). Mục `[unsourced]` của MB được gắn cờ ngay trong từng tài sản.
> **Status**: 7 assets specced / 0 approved / 0 in production / 0 done
> **Không đã làm ở đây**: không sinh ảnh, không gọi Tripo, không gọi ElevenLabs, không thêm package.

## Quy ước chung của tệp này

**STYLE (đầu mọi prompt ảnh concept):** Stylized 3D game asset concept, hand-painted albedo look with baked ambient occlusion, soft rounded toy-like bevelled shapes, chunky readable silhouette, oversized countable details (roof tiles, bricks), 'old but warm': lived-in, mossy tile edges, uneven lime-wash, never dirty or shabby. Warm late-morning sun about 5000K, cool blue-violet shadows, camera at a high three-quarter 45 degree view, ONE object centred on a plain warm cream background (#F3E7C9), soft contact shadow only. An ordinary Red River Delta village in northern Vietnam, mid-1990s (1993-1997).

**NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no photoreal PBR, no tilt-shift, no text, no UI, no watermark, no logo.**

> Khác với `design/concept/scenes-v2/style.txt` (không dùng nguyên văn): bỏ "clean, no grime" (art bible §1 nguyên tắc 3: "cũ mà ấm"), bỏ "Unity HDRP / Unreal look" và bloom (pipeline là URP, bloom tắt, ADR-0003), bỏ "plush toy-like anthropomorphic animals with soft fur" (cư dân đứng hai chân, mặc áo cánh; vật nuôi bốn chân, không áo; MB §2 `owner`), bỏ tilt-shift (là hậu kỳ của camera, không nằm trong từng tài sản).

## ASSET-001: Nhà ba gian lv1

| Field | Value |
|-------|-------|
| Category | 3D, env (nhà chính) |
| Dimensions | LOD0 ≤ 6k tam giác (ADR-0003 nhà chính lv1); trong chân nhà cố định, pivot ở tâm nền nhà |
| Naming | `env_nhabagian_vang_lv1` (+ `_LOD1`, `_LOD2`) |
| Format | FBX (GLB chỉ sau ADR-0006: chưa có glTFast, chưa có meshopt.decompress) |
| Texture Res | 1024 (Art Bible §8 / ADR-0003: nhà chính); albedo + AO bake chung một texture, không normal, không metallic |
| Vật liệu | ≤ 2 (shader chung của dự án) |
| LOD | 3 mức: 100% / 40% / 12% (ADR-0003) |
| Chân ô | Nền nhà (footprint) giống hệt ở cả ba cấp: nâng cấp tại chỗ, giữ nền (`lo-nha-va-o-dat.md` quy tắc 2; layout-plan) |
| Status gate | Needed |

**Visual Description:**
Nhà ba gian (hai chái), mái ngói ta đỏ thấp, tường vôi vàng loang, cửa gỗ xoan, hiên nhỏ, nền thềm gạch bát bậc thấp. Cột gỗ trên chân tảng. Bóng dáng: hình chữ nhật thấp, mái hai nước, gian giữa cao hơn chút.

**Art Bible Anchors:**
- §1 nguyên tắc 1 (đúng thời trước, dễ thương sau): Ba gian, mái ngói đỏ thấp, viên ngói to đếm được, rêu ở mép ngói, hiên có chỗ cho ba điểm đặt `sk_hien_1..3`.
- §3 Môi trường: nhà ba gian mái thấp, bo cạnh, không góc sắc
- §4 Color System: đỏ ngói `#C65A3A`, vàng vôi ve `#E9C77E`, nâu gỗ `#5A3A28`
- §8: nhà chính 1024, LOD 3 mức; ADR-0003 bảng tài sản

**Flags (cần xử lý trước khi chốt):**
- MB §2 Kiến trúc: sân, cổng, giếng, ao, lũy tre là `[unsourced]`; ảnh kiến trúc chưa có ở MB §6: CH-ERA-ACCURACY ghi NOT ASSESSED cho phần này; cần ảnh/nguồn nhà ba gian (Bảo tàng Dân tộc học) trước khi sinh ảnh trả phí.
- Tường vôi vàng `#E9C77E`: MB §5 vôi ve và art bible §6 đều `[unsourced]`; nhà truyền thống hay tường gạch hoặc đất thô. Giữ vàng vôi như lựa chọn thẩm mỹ của art bible; có thể thêm biến thể tường gạch trần sau.
- Màu tường: M1a chỉ làm biến thể **vàng vôi ve `#E9C77E`**; ngà và xanh lơ (art bible §6) làm sau như biến thể texture 1024 riêng (chưa có GDD đổi màu tường).

**Generation Prompt:**
`Stylized 3D game asset concept, hand-painted albedo look with baked ambient occlusion, soft rounded toy-like bevelled shapes, chunky readable silhouette, oversized countable details (roof tiles, bricks), 'old but warm': lived-in, mossy tile edges, uneven lime-wash, never dirty or shabby. Warm late-morning sun about 5000K, cool blue-violet shadows, camera at a high three-quarter 45 degree view, ONE object centred on a plain warm cream background (#F3E7C9), soft contact shadow only. An ordinary Red River Delta village in northern Vietnam, mid-1990s (1993-1997). Subject: a traditional Red River Delta farmhouse with three bays in a row and a small room at each end, low red clay-tile roof (#C65A3A) with a plain straight ridge and no upturned corners, lime-washed yellow walls (#E9C77E) with soft uneven staining, brick-terrace porch, wooden pillars on stone bases, plain carved wooden panel doors. Level 1 variation: a modest porch with low brick steps and a plain tiled roof, nothing added. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no photoreal PBR, no tilt-shift, no text, no UI, no watermark, no logo. ALSO NO: multi-storey building, balcony railing, window shutters, flat concrete roof, tiered or stacked roofs, upturned roof corners, pagoda or temple roof.`

**Status:** Needed

---

## ASSET-002: Nhà ba gian lv2

| Field | Value |
|-------|-------|
| Category | 3D, env (nhà chính) |
| Dimensions | LOD0 ≤ 8k tam giác (ADR-0003 nhà chính lv2); trong chân nhà cố định, pivot ở tâm nền nhà |
| Naming | `env_nhabagian_vang_lv2` (+ `_LOD1`, `_LOD2`) |
| Format | FBX (GLB chỉ sau ADR-0006: chưa có glTFast, chưa có meshopt.decompress) |
| Texture Res | 1024 (Art Bible §8 / ADR-0003: nhà chính); albedo + AO bake chung một texture, không normal, không metallic |
| Vật liệu | ≤ 2 (shader chung của dự án) |
| LOD | 3 mức: 100% / 40% / 12% (ADR-0003) |
| Chân ô | Nền nhà (footprint) giống hệt ở cả ba cấp: nâng cấp tại chỗ, giữ nền (`lo-nha-va-o-dat.md` quy tắc 2; layout-plan) |
| Status gate | Needed |

**Visual Description:**
Cùng nền, cùng trục và **cùng đường bao** (hiên cùng độ rộng; chi tiết thêm nằm trong đường bao, không đè 15 điểm đặt, `nang-cap-nha.md` quy tắc 2): mái có thêm một lớp diềm ngói và bờ nóc đắp vữa, cửa bức bàn gỗ, hai chái xây thêm bậc thềm, một cây cau nhỏ ở mép hiên (nằm trong chân nhà). Bóng dáng khác lv1 rõ ở mái và hiên.

**Art Bible Anchors:**
- §1 nguyên tắc 1 (đúng thời trước, dễ thương sau): Nâng cấp phải đổi bóng dáng mái, không chỉ thêm chi tiết (art bible §3 Chính và phụ).
- §3 Môi trường: nhà ba gian mái thấp, bo cạnh, không góc sắc
- §4 Color System: đỏ ngói `#C65A3A`, vàng vôi ve `#E9C77E`, nâu gỗ `#5A3A28`
- §8: nhà chính 1024, LOD 3 mức; ADR-0003 bảng tài sản

**Flags (cần xử lý trước khi chốt):**
- MB §2 Kiến trúc: sân, cổng, giếng, ao, lũy tre là `[unsourced]`; ảnh kiến trúc chưa có ở MB §6: CH-ERA-ACCURACY ghi NOT ASSESSED cho phần này; cần ảnh/nguồn nhà ba gian (Bảo tàng Dân tộc học) trước khi sinh ảnh trả phí.
- **Bắt buộc ở M1 (D-013).** Luật nâng nhà ở `design/gdd/nang-cap-nha.md`: cùng nền, cùng 15 điểm đặt; mô hình lv2/lv3 phải khớp toạ độ điểm đặt của lv1.
- Cây cau ở mép hiên không có dòng nguồn ở MB và không có trong ảnh tham khảo (`[unsourced]`); prompt tả "slender areca palm" để không ra dừa. Bỏ nếu CH-ERA không chấp nhận.
- Tường vôi vàng `#E9C77E`: MB §5 vôi ve và art bible §6 đều `[unsourced]`; nhà truyền thống hay tường gạch hoặc đất thô. Giữ vàng vôi như lựa chọn thẩm mỹ của art bible; có thể thêm biến thể tường gạch trần sau.

**Generation Prompt:**
`Stylized 3D game asset concept, hand-painted albedo look with baked ambient occlusion, soft rounded toy-like bevelled shapes, chunky readable silhouette, oversized countable details (roof tiles, bricks), 'old but warm': lived-in, mossy tile edges, uneven lime-wash, never dirty or shabby. Warm late-morning sun about 5000K, cool blue-violet shadows, camera at a high three-quarter 45 degree view, ONE object centred on a plain warm cream background (#F3E7C9), soft contact shadow only. An ordinary Red River Delta village in northern Vietnam, mid-1990s (1993-1997). Subject: a traditional Red River Delta farmhouse with three bays in a row and a small room at each end, low red clay-tile roof (#C65A3A) with a plain straight ridge and no upturned corners, lime-washed yellow walls (#E9C77E) with soft uneven staining, brick-terrace porch, wooden pillars on stone bases, plain carved wooden panel doors. Level 2 variation: the same porch width, a plain straight ridge with a slightly thicker row of tiles along the eaves, plain panel doors, a slender areca palm (tall thin trunk, small crown, not a coconut palm) at the edge of the porch. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no photoreal PBR, no tilt-shift, no text, no UI, no watermark, no logo. ALSO NO: multi-storey building, balcony railing, window shutters, flat concrete roof, tiered or stacked roofs, upturned roof corners, pagoda or temple roof.`

**Status:** Needed

---

## ASSET-003: Nhà ba gian lv3

| Field | Value |
|-------|-------|
| Category | 3D, env (nhà chính) |
| Dimensions | LOD0 ≤ 10k tam giác (ADR-0003 nhà chính lv3); trong chân nhà cố định, pivot ở tâm nền nhà |
| Naming | `env_nhabagian_vang_lv3` (+ `_LOD1`, `_LOD2`) |
| Format | FBX (GLB chỉ sau ADR-0006: chưa có glTFast, chưa có meshopt.decompress) |
| Texture Res | 1024 (Art Bible §8 / ADR-0003: nhà chính); albedo + AO bake chung một texture, không normal, không metallic |
| Vật liệu | ≤ 2 (shader chung của dự án) |
| LOD | 3 mức: 100% / 40% / 12% (ADR-0003) |
| Chân ô | Nền nhà (footprint) giống hệt ở cả ba cấp: nâng cấp tại chỗ, giữ nền (`lo-nha-va-o-dat.md` quy tắc 2; layout-plan) |
| Status gate | Needed |

**Visual Description:**
Cùng nền và trục: **một bờ nóc liên tục cùng độ cao qua cả ba gian, không bậc, không khối mái nhô lên** (round 6 CH-ERA), bờ nóc **thẳng** đắp vữa đơn giản (nhà dân không có đầu đao; đầu đao chỉ của đình, MB §2), hiên mở có hàng cột gỗ, ngói đều màu hơn, cửa bức bàn gỗ, bàn thờ thấy được qua cửa gian giữa, ăng-ten râu trên cột tre cạnh nhà (nhà có TV đen trắng, MB §2). Giàu chi tiết nhưng vẫn là nhà nông thôn, không biệt thự.

**Art Bible Anchors:**
- §1 nguyên tắc 1 (đúng thời trước, dễ thương sau): Bờ nóc thẳng, không đầu đao (đầu đao chỉ là của đình, MB §2; cổng CH-ERA-ACCURACY 2026-12-05), không mái cong vút (MB §3). Mái vẫn lùn và ngói đỏ cam là hue mạnh nhất (art bible §4).
- §3 Môi trường: nhà ba gian mái thấp, bo cạnh, không góc sắc
- §4 Color System: đỏ ngói `#C65A3A`, vàng vôi ve `#E9C77E`, nâu gỗ `#5A3A28`
- §8: nhà chính 1024, LOD 3 mức; ADR-0003 bảng tài sản

**Flags (cần xử lý trước khi chốt):**
- MB §2 Kiến trúc: sân, cổng, giếng, ao, lũy tre là `[unsourced]`; ảnh kiến trúc chưa có ở MB §6: CH-ERA-ACCURACY ghi NOT ASSESSED cho phần này; cần ảnh/nguồn nhà ba gian (Bảo tàng Dân tộc học) trước khi sinh ảnh trả phí.
- **Bắt buộc ở M1 (D-013).** Luật nâng nhà ở `design/gdd/nang-cap-nha.md`: cùng nền, cùng 15 điểm đặt; mô hình lv2/lv3 phải khớp toạ độ điểm đặt của lv1.
- Đã **bỏ đầu đao, lan can, cửa chớp** khỏi nhà lv3 theo CH-ERA-ACCURACY (đầu đao chỉ của đình; lan can và cửa chớp không có nguồn, chớp gợi nhà Pháp). Muốn mái có đầu đao cách điệu thì chủ dự án phải ghi rõ.
- Tường vôi vàng `#E9C77E`: MB §5 vôi ve và art bible §6 đều `[unsourced]`; nhà truyền thống hay tường gạch hoặc đất thô. Giữ vàng vôi như lựa chọn thẩm mỹ của art bible; có thể thêm biến thể tường gạch trần sau.

**Generation Prompt:**
`Stylized 3D game asset concept, hand-painted albedo look with baked ambient occlusion, soft rounded toy-like bevelled shapes, chunky readable silhouette, oversized countable details (roof tiles, bricks), 'old but warm': lived-in, mossy tile edges, uneven lime-wash, never dirty or shabby. Warm late-morning sun about 5000K, cool blue-violet shadows, camera at a high three-quarter 45 degree view, ONE object centred on a plain warm cream background (#F3E7C9), soft contact shadow only. An ordinary Red River Delta village in northern Vietnam, mid-1990s (1993-1997). Subject: a traditional Red River Delta farmhouse with three bays in a row and a small room at each end, low red clay-tile roof (#C65A3A) with a plain straight ridge and no upturned corners, lime-washed yellow walls (#E9C77E) with soft uneven staining, brick-terrace porch, wooden pillars on stone bases, plain carved wooden panel doors. Level 3 variation: one single continuous roof with one straight ridge at the same height across all three bays and both end rooms, no step in the ridge or eaves, no raised central roof block, no tiered or stacked roof, no curved ridge ends, a row of wooden porch pillars, even tile colour, an open doorway showing a small family altar inside, a tall bamboo pole beside the house carrying a simple rabbit-ear TV aerial (two thin rods spread in a V, with a small cross-bar, NO dish, NO grid, NO multi-element yagi), no wires to the house. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no photoreal PBR, no tilt-shift, no text, no UI, no watermark, no logo. ALSO NO: multi-storey building, balcony railing, window shutters, flat concrete roof, tiered or stacked roofs, upturned roof corners, pagoda or temple roof. ALSO NO: stepped roof, raised central roof block, curved ridge ends.`

**Status:** Needed

---

## ASSET-004: Nền lô, sân gạch, lối vào và cổng ngõ

| Field | Value |
|-------|-------|
| Category | 3D, env (lô cố định) |
| Dimensions | LOD0 ≤ 5k tam giác (phần của ngân sách "Lô cố định ≤ 8k" của ADR-0003; lũy tre ≤ 3k), phủ nền cả lô; pivot ở góc cổng |
| Format | FBX |
| Naming | `env_lo_san_01` (+ `_LOD1`) |
| Texture Res | 1024, albedo + AO bake |
| Vật liệu | ≤ 2 |
| LOD | 2 mức |

**Visual Description:**
Nền lô, sân gạch phơi thóc, lối vào lát gạch từ cổng tới hiên, cổng ngõ gạch có mái ngói nhỏ ở chỗ **cố định giống mọi lô** (art bible §3). Sân đỏ gạch `#A9563F` ô vuông, mạch vữa xám, một vài viên sứt mẻ. Nền lô là đất nâu `#8A5B3C`. Không chứa 12 ô (ô là tài sản riêng), không chứa rào (rào do người chơi chọn, đồ trang trí sau). Chừa mặt phẳng cho 4 điểm đặt sân và 4 điểm ven lối.

**Art Bible Anchors:**
- §3: lưới ô; cổng cùng một chỗ ở mọi lô; vát cạnh tròn
- §4: đỏ gạch `#A9563F`, nâu đất `#8A5B3C`, vàng thóc `#E2A93A` chỉ cho thóc phơi
- §6: sân gạch phơi thóc, cổng ngõ
- §8: 1024 (lô cố định)

**Flags (cần xử lý trước khi chốt):**
- MB §2: sân, cổng là `[unsourced]`; gạch bát/gạch chỉ `[unsourced]` ở MB §5. Cần ảnh tham khảo (MB §6 còn thiếu).
- CH-ERA-ACCURACY (lần 2): **cổng ngõ nhà không có nguồn (NOT ASSESSED)**; hình khối lấy theo cổng làng Đường Lâm (`design/material/refs_open/ref_03`: hai trụ gạch vuông, mái ngói dốc nhẹ hai mái, bờ nóc thẳng, không đầu đao). Prompt đã sửa từ "nắp ngói phẳng" thành mái dốc nhẹ. Nếu muốn cổng làng thì tách asset riêng.
- Cổng ngõ nằm trong spec này vì layout-plan gọi "lối vào" là phần cố định; nếu muốn cổng là vật trang trí riêng thì tách ASSET sau.
- **[unsourced — stylized]** (D-016, orchestrator 2026-12-05): không có nguồn ảnh cho vật này; cách điệu theo hình khối Bắc Bộ chung. Vẫn phải qua CH-ERA (prompt và ảnh) để loại kiểu Trung, Nhật và lỗi thời đại.

**Generation Prompt:**
`Stylized 3D game asset concept, hand-painted albedo look with baked ambient occlusion, soft rounded toy-like bevelled shapes, chunky readable silhouette, oversized countable details (roof tiles, bricks), 'old but warm': lived-in, mossy tile edges, uneven lime-wash, never dirty or shabby. Warm late-morning sun about 5000K, cool blue-violet shadows, camera at a high three-quarter 45 degree view, ONE object centred on a plain warm cream background (#F3E7C9), soft contact shadow only. An ordinary Red River Delta village in northern Vietnam, mid-1990s (1993-1997). Subject: high three-quarter view of a flat brick courtyard (#A9563F square bricks with grey mortar) with a paved path to a plain village alley gate: two square brick pillars carrying a small gently sloped two-pitch clay-tile roof with a straight ridge, and two plain wooden plank door leaves standing slightly open between the pillars, no curved eaves and no upturned corners, packed brown earth around (#8A5B3C), a few rice grains drying on the bricks. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no photoreal PBR, no tilt-shift, no text, no UI, no watermark, no logo. ALSO NO: multi-storey building, balcony railing, window shutters, flat concrete roof, tiered or stacked roofs, upturned roof corners, pagoda or temple roof. ALSO NO: pailou or paifang, moon gate, red lacquer.`

**Status:** Needed

---

## ASSET-005: Lũy tre (3 đoạn mô-đun)

| Field | Value |
|-------|-------|
| Category | 3D, env (lô cố định) |
| Dimensions | Mỗi đoạn LOD0 ≤ 220 tam giác; một lô dùng ≤ 14 đoạn nên tổng ≤ 3k (cộng ASSET-004 ≤ 5k = 8k theo ADR-0003); GPU instancing |
| Format | FBX |
| Naming | `env_lo_luytre_a` (thẳng), `env_lo_luytre_b` (góc), `env_lo_luytre_c` (hở lối) |
| Texture Res | 512 chung cho cả ba đoạn (nhỏ hơn mức 1024 của dòng ADR vì chỉ là tre; chưa vượt trần) |
| Vật liệu | 1, alpha-clip (cấm alpha-blend cho cây cỏ, ADR-0003) |
| LOD | 2 mức (LOD1 ≈ 1 thẻ/đoạn) |

**Visual Description:**
Lũy tre bao phía sau và hai bên lô, làm từ **3 đoạn mô-đun lặp** (thẳng, góc, hở cho lối), gộp thành mảng, nhịp đường dọc. Xanh tre `#6F9440`, lùi ra sau (bão hoà thấp, không điểm nhấn: art bible §3 Phụ). Lá là thẻ alpha-clip, không alpha-blend. Không phải rào người chơi chọn; không đè viền ô.

**Art Bible Anchors:**
- §3: tre là nhịp đường dọc gộp thành mảng; Phụ: bão hoà thấp
- §4: xanh tre `#6F9440`
- §6: lũy tre bao làng; mật độ rìa thưa, gộp mảng
- §8/ADR-0003: alpha-clip, cấm alpha-blend

**Flags (cần xử lý trước khi chốt):**
- Lũy tre `[unsourced]` ở MB §2 (kiến trúc) nhưng tre là chất liệu có nguồn ở MB §5 (cột ăng-ten tre). Chấp nhận.
- **[unsourced — stylized]** (D-016, orchestrator 2026-12-05): không có nguồn ảnh cho vật này; cách điệu theo hình khối Bắc Bộ chung. Vẫn phải qua CH-ERA (prompt và ảnh) để loại kiểu Trung, Nhật và lỗi thời đại.

**Generation Prompt:**
`Stylized 3D game asset concept, hand-painted albedo look with baked ambient occlusion, soft rounded toy-like bevelled shapes, chunky readable silhouette, oversized countable details (roof tiles, bricks), 'old but warm': lived-in, mossy tile edges, uneven lime-wash, never dirty or shabby. Warm late-morning sun about 5000K, cool blue-violet shadows, camera at a high three-quarter 45 degree view, ONE object centred on a plain warm cream background (#F3E7C9), soft contact shadow only. An ordinary Red River Delta village in northern Vietnam, mid-1990s (1993-1997). Subject: a modular clump of green bamboo (tre, #6F9440), dense clumping thorny village bamboo (tre gai) with yellow-green stems and arching drooping tops merged into one soft mass. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no photoreal PBR, no tilt-shift, no text, no UI, no watermark, no logo. ALSO NO: Japanese bamboo grove, straight timber bamboo, bamboo fence, panda. `

**Status:** Needed

---

## ASSET-006: Ô đất khoá

| Field | Value |
|-------|-------|
| Category | 3D, env (ô đất) |
| Dimensions | LOD0 ≤ 400 tam giác (nhóm "đồ nhỏ" 150–600); chân ô = 1 ô (kích thước W đặt ở spike, mọi ô bằng nhau); 12 bản dựng bằng GPU instancing |
| Format | FBX |
| Naming | `env_odat_khoa_01` |
| Texture Res | 256 (đồ nhỏ) |
| Vật liệu | 1 |
| LOD | 1 mức |

**Visual Description:**
Ô vuông đất nhạt, bốn cọc tre buộc dây **chùng**, một biển gỗ nhỏ (không chữ trên mesh; số cấp yêu cầu vẽ bằng chữ Be Vietnam Pro trên một quad riêng của UI/world-space, vì i18n). Dây buộc giống hệt ở cả 11 ô (art bible §3).

**Art Bible Anchors:**
- §3: 12 ô vuông bằng nhau, viền cọc tre buộc dây giống hệt nhau; ô trống đọc là "đang chờ"
- §4: ô khoá đất nhạt dây chùng; ô mở đất sẫm dây căng dấu "+"
- §8: đồ nhỏ 256, LOD 1

**Flags (cần xử lý trước khi chốt):**
- Số cấp trên biển: render bằng text (ADR-0005), mesh biển để trống.

**Generation Prompt:**
`Stylized 3D game asset concept, hand-painted albedo look with baked ambient occlusion, soft rounded toy-like bevelled shapes, chunky readable silhouette, oversized countable details (roof tiles, bricks), 'old but warm': lived-in, mossy tile edges, uneven lime-wash, never dirty or shabby. Warm late-morning sun about 5000K, cool blue-violet shadows, camera at a high three-quarter 45 degree view, ONE object centred on a plain warm cream background (#F3E7C9), soft contact shadow only. An ordinary Red River Delta village in northern Vietnam, mid-1990s (1993-1997). Subject: a small square plot of pale dry earth marked by four bamboo stakes joined by a loose sagging rope, a tiny blank wooden sign leaning on one stake, waiting look, no crop. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no photoreal PBR, no tilt-shift, no text, no UI, no watermark, no logo.`

**Status:** Needed

---

## ASSET-007: Ô đất trống (đã mở)

| Field | Value |
|-------|-------|
| Category | 3D, env (ô đất) |
| Dimensions | LOD0 ≤ 400 tam giác (nhóm "đồ nhỏ" 150–600); chân ô = 1 ô (kích thước W đặt ở spike, mọi ô bằng nhau); 12 bản dựng bằng GPU instancing |
| Format | FBX |
| Naming | `env_odat_trong_01` |
| Texture Res | 256 (đồ nhỏ) |
| Vật liệu | 1 |
| LOD | 1 mức |

**Visual Description:**
Cùng ô vuông, đất xới sẫm `#8A5B3C` (nâu xám phù sa), **viền ô vuông vạch nhạt** trên đất và cọc tre **thấp** ở bốn góc, **không nối dây** (quyết định orchestrator 2026-12-05: bỏ dấu "+", cọc cao và dây; art bible §4 cập nhật). Công trình nằm gọn trong chân ô khi dựng lên (ẩn mesh này khi `built`).

**Art Bible Anchors:**
- §3: 12 ô vuông bằng nhau, viền cọc tre buộc dây giống hệt nhau; ô trống đọc là "đang chờ"
- §4: ô khoá đất nhạt dây chùng; ô mở đất sẫm dây căng dấu "+"
- §8: đồ nhỏ 256, LOD 1

**Flags (cần xử lý trước khi chốt):**
- Trạng thái `unlockable` (cọc dây sáng) làm bằng VFX ở M1b, chưa có spec; xem mục Khoảng trống cuối manifest.

**Generation Prompt:**
`Stylized 3D game asset concept, hand-painted albedo look with baked ambient occlusion, soft rounded toy-like bevelled shapes, chunky readable silhouette, oversized countable details (roof tiles, bricks), 'old but warm': lived-in, mossy tile edges, uneven lime-wash, never dirty or shabby. Warm late-morning sun about 5000K, cool blue-violet shadows, camera at a high three-quarter 45 degree view, ONE object centred on a plain warm cream background (#F3E7C9), soft contact shadow only. An ordinary Red River Delta village in northern Vietnam, mid-1990s (1993-1997). Subject: the same small square plot of freshly tilled brown-grey alluvial soil in parallel furrows, a thin pale square outline drawn on the soil along the plot edge, and four very short bamboo stakes (knee height or lower) at the corners with NO rope or cord between them, calm waiting look, no cross mark, no plus sign, no raised mound, no building, no wall, no plants, no pots, no other objects. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no photoreal PBR, no tilt-shift, no text, no UI, no watermark, no logo.`

**Status:** Needed

---

