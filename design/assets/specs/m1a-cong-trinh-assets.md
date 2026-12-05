# Asset Specs: Hệ thống: Danh mục công trình (#3): 8 công trình × 3 cấp

> **Source**: design/gdd/danh-muc-cong-trinh.md (bảng Data, kiểm thời đại); design/gdd/lo-nha-va-o-dat.md; ADR-0003
> **Art Bible**: design/art/art-bible.md (Draft; AD-ART-BIBLE CONCERNS accepted) · **Material Bible**: design/material/material-bible.md (CH-ERA: self-checked, chưa phải APPROVE) · **Ngân sách**: docs/architecture/adr-0003-ngan-sach-hieu-nang-mobile.md (Accepted, 60 fps, D-012)
> **Generated**: 2026-12-05 · **Review mode**: solo (`workflow: minimal`)
> **art-director and technical-artist skipped — Solo mode: specs derived in this session from the art bible, material bible and ADR-0003; technical constraints not validated by an agent.** Mọi số tam giác, texture, vật liệu, xương, LOD lấy từ bảng tài sản của ADR-0003 (nhãn *G* = guessed, chờ spike giữa M1a). Không tạo kích thước texture mới ngoài 1024/512/256 (art bible §8).
> **CH-ERA-ACCURACY: not run** — chưa chạy cổng `cultural-historian` cho các prompt này. **Phải chạy trước khi dùng bất kỳ prompt nào để sinh ảnh hàng loạt hoặc trả phí** (roadmap M1a: mỗi ảnh qua CH-ERA-ACCURACY). Mục `[unsourced]` của MB được gắn cờ ngay trong từng tài sản.
> **Status**: 24 assets specced / 0 approved / 0 in production / 0 done
> **Không đã làm ở đây**: không sinh ảnh, không gọi Tripo, không gọi ElevenLabs, không thêm package.

## Quy ước chung của tệp này

**STYLE (đầu mọi prompt ảnh concept):** Stylized 3D game asset concept, hand-painted albedo look with baked ambient occlusion, soft rounded toy-like bevelled shapes, chunky readable silhouette, oversized countable details (roof tiles, bricks), 'old but warm': lived-in, mossy tile edges, uneven lime-wash, never dirty or shabby. Warm late-morning sun about 5000K, cool blue-violet shadows, camera at a high three-quarter 45 degree view, ONE object centred on a plain warm cream background (#F3E7C9), soft contact shadow only. An ordinary Red River Delta village in northern Vietnam, mid-1990s (1993-1997).

**NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no photoreal PBR, no tilt-shift, no text, no UI, no watermark, no logo.**

> Khác với `design/concept/scenes-v2/style.txt` (không dùng nguyên văn): bỏ "clean, no grime" (art bible §1 nguyên tắc 3: "cũ mà ấm"), bỏ "Unity HDRP / Unreal look" và bloom (pipeline là URP, bloom tắt, ADR-0003), bỏ "plush toy-like anthropomorphic animals with soft fur" (cư dân đứng hai chân, mặc áo cánh; vật nuôi bốn chân, không áo; MB §2 `owner`), bỏ tilt-shift (là hậu kỳ của camera, không nằm trong từng tài sản).

## ASSET-008: Ruộng lúa lv1

| Field | Value |
|-------|-------|
| Category | 3D, struct (công trình trên ô) |
| Dimensions | LOD0 ≤ 2500 tam giác (ADR-0003 công trình lv1), đã gồm mọi bộ phận con; **nằm gọn trong chân ô**: bao ≤ 0,9 W × 0,9 W (W = cạnh ô, đặt ở spike), cao ≤ 0,5 W *(provisional, chỉnh ở spike)*; pivot ở tâm chân ô, mặt chính hướng +Z (về phía camera mặc định) |
| Format | FBX (GLB chỉ sau ADR-0006) |
| Naming | `struct_ruonglua_lv1` (+ `_LOD1`) |
| Texture Res | 512 (Art Bible §8 / ADR-0003: công trình); albedo + AO bake chung, không normal, không metallic |
| Vật liệu | 1 (shader chung, chỉ khác texture) |
| LOD | 2 mức (LOD1 ≈ 35%) |
| Skeleton | không; bộ phận chuyển động là transform con (ADR-0003: không SkinnedMeshRenderer cho công trình) |
| Bộ phận chuyển động / lớp phủ | `ready_overlay` (bông lúa chín rũ, bật khi có lượng chờ thu) |
| Chân ô | cùng chân với lv khác của công trình này; nâng cấp đổi **bóng dáng** (kiểm: tô đen ở 64 px phải đoán ra cấp) |

**Visual Description:**
Một thửa ruộng vuông nhỏ trong bờ đất đắp thấp; lúa non xanh `#8DB84A` cấy thẳng hàng; một cọc tre cắm ở góc. Bóng dáng: tấm phẳng thấp. NPC phụ trách đứng cạnh: Sửu.

**Art Bible Anchors:**
- §1 nguyên tắc 2 ("mỗi ngày một đẹp thêm" đọc được ở góc 45°): mỗi cấp đổi khối và màu trong ô cố định
- §3: khối mềm như đồ chơi, vát cạnh tròn; công trình và mọi cấp nằm gọn trong ô, không tràn viền
- §6 và danh mục: đồng bằng phẳng, không bậc thang (danh mục: Đạt)
- §8 và ADR-0003: công trình 512, 1 vật liệu, LOD 2; lá, tre, rạ dùng alpha-clip, không alpha-blend

**Flags (cần xử lý trước khi chốt):**
- Chi tiết phụ của cấp này (bù nhìn, chòi canh, gàu đan tre, phản tre, ấm tích, bao tải dệt, nong, giần sàng, rau muống thả…) chưa có dòng nguồn riêng ở MB §2/§5; CH-ERA-ACCURACY phải duyệt prompt trước khi sinh ảnh. Không thêm đồ ngoài mô tả.
- Mô hình Tripo (nếu dùng) phải giảm lưới về ngân sách trước khi nhập; hỏi chủ dự án trước mỗi đợt credit Tripo (CLAUDE.md luật 4).

**Generation Prompt:**
`Stylized 3D game asset concept, hand-painted albedo look with baked ambient occlusion, soft rounded toy-like bevelled shapes, chunky readable silhouette, chunky simple details, 'old but warm': lived-in, softly weathered, never dirty or shabby. Warm late-morning sun about 5000K, cool blue-violet shadows, camera at a high three-quarter 45 degree view, ONE object centred on a plain warm cream background (#F3E7C9), soft contact shadow only. An ordinary Red River Delta village in northern Vietnam, mid-1990s (1993-1997). Subject: a small square rice paddy with low grassy earthen bunds (soil and grass, not stone, not brick) and young green rice rows (#8DB84A), one bamboo stake at a corner. Level 1 of 3 for a single square village plot, same footprint as the other levels, only the silhouette grows. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no photoreal PBR, no tilt-shift, no text, no UI, no watermark, no logo. ALSO NO: combine harvester, motorised thresher, engine, belt or pulley, rice transplanter, plastic monobloc chairs, Japanese or Chinese garden bridge, pailou or paifang gate, pagoda or temple roof, stone lanterns, terraced fields, stilt houses, and no OTHER house, building, wall, fence or jar besides what the subject lists: the structure stands alone on its own bare square earth plot.`

**Status:** Needed

---

## ASSET-009: Ruộng lúa lv2

| Field | Value |
|-------|-------|
| Category | 3D, struct (công trình trên ô) |
| Dimensions | LOD0 ≤ 3500 tam giác (ADR-0003 công trình lv2), đã gồm mọi bộ phận con; **nằm gọn trong chân ô**: bao ≤ 0,9 W × 0,9 W (W = cạnh ô, đặt ở spike), cao ≤ 0,7 W *(provisional, chỉnh ở spike)*; pivot ở tâm chân ô, mặt chính hướng +Z (về phía camera mặc định) |
| Format | FBX (GLB chỉ sau ADR-0006) |
| Naming | `struct_ruonglua_lv2` (+ `_LOD1`) |
| Texture Res | 512 (Art Bible §8 / ADR-0003: công trình); albedo + AO bake chung, không normal, không metallic |
| Vật liệu | 1 (shader chung, chỉ khác texture) |
| LOD | 2 mức (LOD1 ≈ 35%) |
| Skeleton | không; bộ phận chuyển động là transform con (ADR-0003: không SkinnedMeshRenderer cho công trình) |
| Bộ phận chuyển động / lớp phủ | `ready_overlay` (bông lúa chín rũ, bật khi có lượng chờ thu) |
| Chân ô | cùng chân với lv khác của công trình này; nâng cấp đổi **bóng dáng** (kiểm: tô đen ở 64 px phải đoán ra cấp) |

**Visual Description:**
Cùng chân ô: bờ cao và rộng hơn có cỏ, một cầu ván tre bắc qua mương nước nhỏ, lúa dày hơn, thêm một cái gàu đan tre dựng bên bờ. NPC phụ trách đứng cạnh: Sửu.

**Art Bible Anchors:**
- §1 nguyên tắc 2 ("mỗi ngày một đẹp thêm" đọc được ở góc 45°): mỗi cấp đổi khối và màu trong ô cố định
- §3: khối mềm như đồ chơi, vát cạnh tròn; công trình và mọi cấp nằm gọn trong ô, không tràn viền
- §6 và danh mục: đồng bằng phẳng, không bậc thang (danh mục: Đạt)
- §8 và ADR-0003: công trình 512, 1 vật liệu, LOD 2; lá, tre, rạ dùng alpha-clip, không alpha-blend

**Flags (cần xử lý trước khi chốt):**
- Chi tiết phụ của cấp này (bù nhìn, chòi canh, gàu đan tre, phản tre, ấm tích, bao tải dệt, nong, giần sàng, rau muống thả…) chưa có dòng nguồn riêng ở MB §2/§5; CH-ERA-ACCURACY phải duyệt prompt trước khi sinh ảnh. Không thêm đồ ngoài mô tả.
- **[unsourced — stylized]** (D-016, orchestrator 2026-12-05): không có nguồn ảnh cho vật này; cách điệu theo hình khối Bắc Bộ chung. Vẫn phải qua CH-ERA (prompt và ảnh) để loại kiểu Trung, Nhật và lỗi thời đại.

**Generation Prompt:**
`Stylized 3D game asset concept, hand-painted albedo look with baked ambient occlusion, soft rounded toy-like bevelled shapes, chunky readable silhouette, chunky simple details, 'old but warm': lived-in, softly weathered, never dirty or shabby. Warm late-morning sun about 5000K, cool blue-violet shadows, camera at a high three-quarter 45 degree view, ONE object centred on a plain warm cream background (#F3E7C9), soft contact shadow only. An ordinary Red River Delta village in northern Vietnam, mid-1990s (1993-1997). Subject: a rice paddy with low single-level grassy earthen bunds (no stepped tiers, no terraces, flat water), a small flat bamboo plank bridge (no arch, no railing) over a narrow water channel, denser rice, a woven bamboo water scoop leaning by the bund. Level 2 of 3 for a single square village plot, same footprint as the other levels, only the silhouette grows. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no photoreal PBR, no tilt-shift, no text, no UI, no watermark, no logo. ALSO NO: combine harvester, motorised thresher, engine, belt or pulley, rice transplanter, plastic monobloc chairs, Japanese or Chinese garden bridge, pailou or paifang gate, pagoda or temple roof, stone lanterns, terraced fields, stilt houses, and no OTHER house, building, wall, fence or jar besides what the subject lists: the structure stands alone on its own bare square earth plot.`

**Status:** Needed

---

## ASSET-010: Ruộng lúa lv3

| Field | Value |
|-------|-------|
| Category | 3D, struct (công trình trên ô) |
| Dimensions | LOD0 ≤ 5000 tam giác (ADR-0003 công trình lv3), đã gồm mọi bộ phận con; **nằm gọn trong chân ô**: bao ≤ 0,9 W × 0,9 W (W = cạnh ô, đặt ở spike), cao ≤ 0,9 W *(provisional, chỉnh ở spike)*; pivot ở tâm chân ô, mặt chính hướng +Z (về phía camera mặc định) |
| Format | FBX (GLB chỉ sau ADR-0006) |
| Naming | `struct_ruonglua_lv3` (+ `_LOD1`) |
| Texture Res | 512 (Art Bible §8 / ADR-0003: công trình); albedo + AO bake chung, không normal, không metallic |
| Vật liệu | 1 (shader chung, chỉ khác texture) |
| LOD | 2 mức (LOD1 ≈ 35%) |
| Skeleton | không; bộ phận chuyển động là transform con (ADR-0003: không SkinnedMeshRenderer cho công trình) |
| Bộ phận chuyển động / lớp phủ | `ready_overlay` (bông lúa chín rũ, bật khi có lượng chờ thu) |
| Chân ô | cùng chân với lv khác của công trình này; nâng cấp đổi **bóng dáng** (kiểm: tô đen ở 64 px phải đoán ra cấp) |

**Visual Description:**
Cùng chân ô: lúa dày cao, một ụ rơm nhỏ và một chòi canh nhỏ mái rạ ở góc (nâng bóng dáng), bù nhìn rơm cắm giữa ruộng; bông chín rũ vàng `#E2B23A` khi sẵn sàng thu. NPC phụ trách đứng cạnh: Sửu.

**Art Bible Anchors:**
- §1 nguyên tắc 2 ("mỗi ngày một đẹp thêm" đọc được ở góc 45°): mỗi cấp đổi khối và màu trong ô cố định
- §3: khối mềm như đồ chơi, vát cạnh tròn; công trình và mọi cấp nằm gọn trong ô, không tràn viền
- §6 và danh mục: đồng bằng phẳng, không bậc thang (danh mục: Đạt)
- §8 và ADR-0003: công trình 512, 1 vật liệu, LOD 2; lá, tre, rạ dùng alpha-clip, không alpha-blend

**Flags (cần xử lý trước khi chốt):**
- Chi tiết phụ của cấp này (bù nhìn, chòi canh, gàu đan tre, phản tre, ấm tích, bao tải dệt, nong, giần sàng, rau muống thả…) chưa có dòng nguồn riêng ở MB §2/§5; CH-ERA-ACCURACY phải duyệt prompt trước khi sinh ảnh. Không thêm đồ ngoài mô tả.
- **[unsourced — stylized]** (D-016, orchestrator 2026-12-05): không có nguồn ảnh cho vật này; cách điệu theo hình khối Bắc Bộ chung. Vẫn phải qua CH-ERA (prompt và ảnh) để loại kiểu Trung, Nhật và lỗi thời đại.

**Generation Prompt:**
`Stylized 3D game asset concept, hand-painted albedo look with baked ambient occlusion, soft rounded toy-like bevelled shapes, chunky readable silhouette, chunky simple details, 'old but warm': lived-in, softly weathered, never dirty or shabby. Warm late-morning sun about 5000K, cool blue-violet shadows, camera at a high three-quarter 45 degree view, ONE object centred on a plain warm cream background (#F3E7C9), soft contact shadow only. An ordinary Red River Delta village in northern Vietnam, mid-1990s (1993-1997). Subject: a lush tall rice paddy with a small rice-straw stack and a tiny ground-level thatched lean-to watch shelter on bamboo poles as part of the plot in one corner, a simple straw-and-bamboo scarecrow wearing a conical hat (no kakashi, no straw rain cape), ripe golden drooping rice ears (#E2B23A). Level 3 of 3 for a single square village plot, same footprint as the other levels, only the silhouette grows. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no photoreal PBR, no tilt-shift, no text, no UI, no watermark, no logo. ALSO NO: combine harvester, motorised thresher, engine, belt or pulley, rice transplanter, plastic monobloc chairs, Japanese or Chinese garden bridge, pailou or paifang gate, pagoda or temple roof, stone lanterns, terraced fields, stilt houses, and no OTHER house, building, wall, fence or jar besides what the subject lists: the structure stands alone on its own bare square earth plot.`

**Status:** Needed

---

## ASSET-011: Ruộng màu (ngô, khoai) lv1

| Field | Value |
|-------|-------|
| Category | 3D, struct (công trình trên ô) |
| Dimensions | LOD0 ≤ 2500 tam giác (ADR-0003 công trình lv1), đã gồm mọi bộ phận con; **nằm gọn trong chân ô**: bao ≤ 0,9 W × 0,9 W (W = cạnh ô, đặt ở spike), cao ≤ 0,5 W *(provisional, chỉnh ở spike)*; pivot ở tâm chân ô, mặt chính hướng +Z (về phía camera mặc định) |
| Format | FBX (GLB chỉ sau ADR-0006) |
| Naming | `struct_ruongmau_lv1` (+ `_LOD1`) |
| Texture Res | 512 (Art Bible §8 / ADR-0003: công trình); albedo + AO bake chung, không normal, không metallic |
| Vật liệu | 1 (shader chung, chỉ khác texture) |
| LOD | 2 mức (LOD1 ≈ 35%) |
| Skeleton | không; bộ phận chuyển động là transform con (ADR-0003: không SkinnedMeshRenderer cho công trình) |
| Bộ phận chuyển động / lớp phủ | `ready_overlay` (bắp ngô chín) |
| Chân ô | cùng chân với lv khác của công trình này; nâng cấp đổi **bóng dáng** (kiểm: tô đen ở 64 px phải đoán ra cấp) |

**Visual Description:**
Hai luống đất nâu có hàng ngô non và dây khoai lang bò thấp. Bóng dáng: luống thấp, vài mầm xanh. NPC phụ trách đứng cạnh: Sửu.

**Art Bible Anchors:**
- §1 nguyên tắc 2 ("mỗi ngày một đẹp thêm" đọc được ở góc 45°): mỗi cấp đổi khối và màu trong ô cố định
- §3: khối mềm như đồ chơi, vát cạnh tròn; công trình và mọi cấp nằm gọn trong ô, không tràn viền
- §6 và danh mục: ngô, khoai phổ biến ở đồng bằng (Đạt)
- §8 và ADR-0003: công trình 512, 1 vật liệu, LOD 2; lá, tre, rạ dùng alpha-clip, không alpha-blend

**Flags (cần xử lý trước khi chốt):**
- Chi tiết phụ của cấp này (bù nhìn, chòi canh, gàu đan tre, phản tre, ấm tích, bao tải dệt, nong, giần sàng, rau muống thả…) chưa có dòng nguồn riêng ở MB §2/§5; CH-ERA-ACCURACY phải duyệt prompt trước khi sinh ảnh. Không thêm đồ ngoài mô tả.
- Mô hình Tripo (nếu dùng) phải giảm lưới về ngân sách trước khi nhập; hỏi chủ dự án trước mỗi đợt credit Tripo (CLAUDE.md luật 4).

**Generation Prompt:**
`Stylized 3D game asset concept, hand-painted albedo look with baked ambient occlusion, soft rounded toy-like bevelled shapes, chunky readable silhouette, chunky simple details, 'old but warm': lived-in, softly weathered, never dirty or shabby. Warm late-morning sun about 5000K, cool blue-violet shadows, camera at a high three-quarter 45 degree view, ONE object centred on a plain warm cream background (#F3E7C9), soft contact shadow only. An ordinary Red River Delta village in northern Vietnam, mid-1990s (1993-1997). Subject: two raised brown earth rows with young maize seedlings and low creeping sweet-potato vines. Level 1 of 3 for a single square village plot, same footprint as the other levels, only the silhouette grows. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no photoreal PBR, no tilt-shift, no text, no UI, no watermark, no logo. ALSO NO: combine harvester, motorised thresher, engine, belt or pulley, rice transplanter, plastic monobloc chairs, Japanese or Chinese garden bridge, pailou or paifang gate, pagoda or temple roof, stone lanterns, terraced fields, stilt houses, and no OTHER house, building, wall, fence or jar besides what the subject lists: the structure stands alone on its own bare square earth plot.`

**Status:** Needed

---

## ASSET-012: Ruộng màu (ngô, khoai) lv2

| Field | Value |
|-------|-------|
| Category | 3D, struct (công trình trên ô) |
| Dimensions | LOD0 ≤ 3500 tam giác (ADR-0003 công trình lv2), đã gồm mọi bộ phận con; **nằm gọn trong chân ô**: bao ≤ 0,9 W × 0,9 W (W = cạnh ô, đặt ở spike), cao ≤ 0,7 W *(provisional, chỉnh ở spike)*; pivot ở tâm chân ô, mặt chính hướng +Z (về phía camera mặc định) |
| Format | FBX (GLB chỉ sau ADR-0006) |
| Naming | `struct_ruongmau_lv2` (+ `_LOD1`) |
| Texture Res | 512 (Art Bible §8 / ADR-0003: công trình); albedo + AO bake chung, không normal, không metallic |
| Vật liệu | 1 (shader chung, chỉ khác texture) |
| LOD | 2 mức (LOD1 ≈ 35%) |
| Skeleton | không; bộ phận chuyển động là transform con (ADR-0003: không SkinnedMeshRenderer cho công trình) |
| Bộ phận chuyển động / lớp phủ | `ready_overlay` (bắp ngô chín) |
| Chân ô | cùng chân với lv khác của công trình này; nâng cấp đổi **bóng dáng** (kiểm: tô đen ở 64 px phải đoán ra cấp) |

**Visual Description:**
Ngô cao ngang gối có bắp non, thêm cọc tre dẫn dây khoai, một cái rổ tre bên luống. NPC phụ trách đứng cạnh: Sửu.

**Art Bible Anchors:**
- §1 nguyên tắc 2 ("mỗi ngày một đẹp thêm" đọc được ở góc 45°): mỗi cấp đổi khối và màu trong ô cố định
- §3: khối mềm như đồ chơi, vát cạnh tròn; công trình và mọi cấp nằm gọn trong ô, không tràn viền
- §6 và danh mục: ngô, khoai phổ biến ở đồng bằng (Đạt)
- §8 và ADR-0003: công trình 512, 1 vật liệu, LOD 2; lá, tre, rạ dùng alpha-clip, không alpha-blend

**Flags (cần xử lý trước khi chốt):**
- Chi tiết phụ của cấp này (bù nhìn, chòi canh, gàu đan tre, phản tre, ấm tích, bao tải dệt, nong, giần sàng, rau muống thả…) chưa có dòng nguồn riêng ở MB §2/§5; CH-ERA-ACCURACY phải duyệt prompt trước khi sinh ảnh. Không thêm đồ ngoài mô tả.

**Generation Prompt:**
`Stylized 3D game asset concept, hand-painted albedo look with baked ambient occlusion, soft rounded toy-like bevelled shapes, chunky readable silhouette, chunky simple details, 'old but warm': lived-in, softly weathered, never dirty or shabby. Warm late-morning sun about 5000K, cool blue-violet shadows, camera at a high three-quarter 45 degree view, ONE object centred on a plain warm cream background (#F3E7C9), soft contact shadow only. An ordinary Red River Delta village in northern Vietnam, mid-1990s (1993-1997). Subject: knee-high maize with young cobs, bamboo stakes guiding the sweet-potato vines, a woven bamboo basket by the rows. Level 2 of 3 for a single square village plot, same footprint as the other levels, only the silhouette grows. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no photoreal PBR, no tilt-shift, no text, no UI, no watermark, no logo. ALSO NO: combine harvester, motorised thresher, engine, belt or pulley, rice transplanter, plastic monobloc chairs, Japanese or Chinese garden bridge, pailou or paifang gate, pagoda or temple roof, stone lanterns, terraced fields, stilt houses, and no OTHER house, building, wall, fence or jar besides what the subject lists: the structure stands alone on its own bare square earth plot.`

**Status:** Needed

---

## ASSET-013: Ruộng màu (ngô, khoai) lv3

| Field | Value |
|-------|-------|
| Category | 3D, struct (công trình trên ô) |
| Dimensions | LOD0 ≤ 5000 tam giác (ADR-0003 công trình lv3), đã gồm mọi bộ phận con; **nằm gọn trong chân ô**: bao ≤ 0,9 W × 0,9 W (W = cạnh ô, đặt ở spike), cao ≤ 0,9 W *(provisional, chỉnh ở spike)*; pivot ở tâm chân ô, mặt chính hướng +Z (về phía camera mặc định) |
| Format | FBX (GLB chỉ sau ADR-0006) |
| Naming | `struct_ruongmau_lv3` (+ `_LOD1`) |
| Texture Res | 512 (Art Bible §8 / ADR-0003: công trình); albedo + AO bake chung, không normal, không metallic |
| Vật liệu | 1 (shader chung, chỉ khác texture) |
| LOD | 2 mức (LOD1 ≈ 35%) |
| Skeleton | không; bộ phận chuyển động là transform con (ADR-0003: không SkinnedMeshRenderer cho công trình) |
| Bộ phận chuyển động / lớp phủ | `ready_overlay` (bắp ngô chín) |
| Chân ô | cùng chân với lv khác của công trình này; nâng cấp đổi **bóng dáng** (kiểm: tô đen ở 64 px phải đoán ra cấp) |

**Visual Description:**
Ngô cao có bắp vàng, dây khoai phủ kín, một nong ngô bắp phơi và một giá tre treo bắp (nâng bóng dáng cao nhất ô). NPC phụ trách đứng cạnh: Sửu.

**Art Bible Anchors:**
- §1 nguyên tắc 2 ("mỗi ngày một đẹp thêm" đọc được ở góc 45°): mỗi cấp đổi khối và màu trong ô cố định
- §3: khối mềm như đồ chơi, vát cạnh tròn; công trình và mọi cấp nằm gọn trong ô, không tràn viền
- §6 và danh mục: ngô, khoai phổ biến ở đồng bằng (Đạt)
- §8 và ADR-0003: công trình 512, 1 vật liệu, LOD 2; lá, tre, rạ dùng alpha-clip, không alpha-blend

**Flags (cần xử lý trước khi chốt):**
- Chi tiết phụ của cấp này (bù nhìn, chòi canh, gàu đan tre, phản tre, ấm tích, bao tải dệt, nong, giần sàng, rau muống thả…) chưa có dòng nguồn riêng ở MB §2/§5; CH-ERA-ACCURACY phải duyệt prompt trước khi sinh ảnh. Không thêm đồ ngoài mô tả.
- **[unsourced — stylized]** (D-016, orchestrator 2026-12-05): không có nguồn ảnh cho vật này; cách điệu theo hình khối Bắc Bộ chung. Vẫn phải qua CH-ERA (prompt và ảnh) để loại kiểu Trung, Nhật và lỗi thời đại.

**Generation Prompt:**
`Stylized 3D game asset concept, hand-painted albedo look with baked ambient occlusion, soft rounded toy-like bevelled shapes, chunky readable silhouette, chunky simple details, 'old but warm': lived-in, softly weathered, never dirty or shabby. Warm late-morning sun about 5000K, cool blue-violet shadows, camera at a high three-quarter 45 degree view, ONE object centred on a plain warm cream background (#F3E7C9), soft contact shadow only. An ordinary Red River Delta village in northern Vietnam, mid-1990s (1993-1997). Subject: tall maize with golden cobs, sweet-potato vines covering the soil, a flat bamboo tray of drying corn and a bamboo rack hung with cobs. Level 3 of 3 for a single square village plot, same footprint as the other levels, only the silhouette grows. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no photoreal PBR, no tilt-shift, no text, no UI, no watermark, no logo. ALSO NO: combine harvester, motorised thresher, engine, belt or pulley, rice transplanter, plastic monobloc chairs, Japanese or Chinese garden bridge, pailou or paifang gate, pagoda or temple roof, stone lanterns, terraced fields, stilt houses, and no OTHER house, building, wall, fence or jar besides what the subject lists: the structure stands alone on its own bare square earth plot.`

**Status:** Needed

---

## ASSET-014: Giàn mướp lv1

| Field | Value |
|-------|-------|
| Category | 3D, struct (công trình trên ô) |
| Dimensions | LOD0 ≤ 2500 tam giác (ADR-0003 công trình lv1), đã gồm mọi bộ phận con; **nằm gọn trong chân ô**: bao ≤ 0,9 W × 0,9 W (W = cạnh ô, đặt ở spike), cao ≤ 0,5 W *(provisional, chỉnh ở spike)*; pivot ở tâm chân ô, mặt chính hướng +Z (về phía camera mặc định) |
| Format | FBX (GLB chỉ sau ADR-0006) |
| Naming | `struct_ganmuop_lv1` (+ `_LOD1`) |
| Texture Res | 512 (Art Bible §8 / ADR-0003: công trình); albedo + AO bake chung, không normal, không metallic |
| Vật liệu | 1 (shader chung, chỉ khác texture) |
| LOD | 2 mức (LOD1 ≈ 35%) |
| Skeleton | không; bộ phận chuyển động là transform con (ADR-0003: không SkinnedMeshRenderer cho công trình) |
| Bộ phận chuyển động / lớp phủ | `ready_overlay` (quả mướp thêm, bật khi sẵn sàng) |
| Chân ô | cùng chân với lv khác của công trình này; nâng cấp đổi **bóng dáng** (kiểm: tô đen ở 64 px phải đoán ra cấp) |

**Visual Description:**
Một giàn tre thấp hình chữ A với dây mướp bò lên, vài hoa vàng và hai quả mướp xanh dài. NPC phụ trách đứng cạnh: Hợi.

**Art Bible Anchors:**
- §1 nguyên tắc 2 ("mỗi ngày một đẹp thêm" đọc được ở góc 45°): mỗi cấp đổi khối và màu trong ô cố định
- §3: khối mềm như đồ chơi, vát cạnh tròn; công trình và mọi cấp nằm gọn trong ô, không tràn viền
- §6 và danh mục: giàn tre, mướp (Đạt, tre: MB §5)
- §8 và ADR-0003: công trình 512, 1 vật liệu, LOD 2; lá, tre, rạ dùng alpha-clip, không alpha-blend

**Flags (cần xử lý trước khi chốt):**
- Chi tiết phụ của cấp này (bù nhìn, chòi canh, gàu đan tre, phản tre, ấm tích, bao tải dệt, nong, giần sàng, rau muống thả…) chưa có dòng nguồn riêng ở MB §2/§5; CH-ERA-ACCURACY phải duyệt prompt trước khi sinh ảnh. Không thêm đồ ngoài mô tả.
- Mô hình Tripo (nếu dùng) phải giảm lưới về ngân sách trước khi nhập; hỏi chủ dự án trước mỗi đợt credit Tripo (CLAUDE.md luật 4).

**Generation Prompt:**
`Stylized 3D game asset concept, hand-painted albedo look with baked ambient occlusion, soft rounded toy-like bevelled shapes, chunky readable silhouette, chunky simple details, 'old but warm': lived-in, softly weathered, never dirty or shabby. Warm late-morning sun about 5000K, cool blue-violet shadows, camera at a high three-quarter 45 degree view, ONE object centred on a plain warm cream background (#F3E7C9), soft contact shadow only. An ordinary Red River Delta village in northern Vietnam, mid-1990s (1993-1997). Subject: a low A-frame bamboo trellis with a loofah vine climbing it, a few small yellow flowers and two long green loofah gourds. Level 1 of 3 for a single square village plot, same footprint as the other levels, only the silhouette grows. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no photoreal PBR, no tilt-shift, no text, no UI, no watermark, no logo. ALSO NO: combine harvester, motorised thresher, engine, belt or pulley, rice transplanter, plastic monobloc chairs, Japanese or Chinese garden bridge, pailou or paifang gate, pagoda or temple roof, stone lanterns, terraced fields, stilt houses, and no OTHER house, building, wall, fence or jar besides what the subject lists: the structure stands alone on its own bare square earth plot.`

**Status:** Needed

---

## ASSET-015: Giàn mướp lv2

| Field | Value |
|-------|-------|
| Category | 3D, struct (công trình trên ô) |
| Dimensions | LOD0 ≤ 3500 tam giác (ADR-0003 công trình lv2), đã gồm mọi bộ phận con; **nằm gọn trong chân ô**: bao ≤ 0,9 W × 0,9 W (W = cạnh ô, đặt ở spike), cao ≤ 0,7 W *(provisional, chỉnh ở spike)*; pivot ở tâm chân ô, mặt chính hướng +Z (về phía camera mặc định) |
| Format | FBX (GLB chỉ sau ADR-0006) |
| Naming | `struct_ganmuop_lv2` (+ `_LOD1`) |
| Texture Res | 512 (Art Bible §8 / ADR-0003: công trình); albedo + AO bake chung, không normal, không metallic |
| Vật liệu | 1 (shader chung, chỉ khác texture) |
| LOD | 2 mức (LOD1 ≈ 35%) |
| Skeleton | không; bộ phận chuyển động là transform con (ADR-0003: không SkinnedMeshRenderer cho công trình) |
| Bộ phận chuyển động / lớp phủ | `ready_overlay` (quả mướp thêm, bật khi sẵn sàng) |
| Chân ô | cùng chân với lv khác của công trình này; nâng cấp đổi **bóng dáng** (kiểm: tô đen ở 64 px phải đoán ra cấp) |

**Visual Description:**
Giàn rộng hai hàng, lá dày hơn, nhiều hoa vàng, vài quả mướp lủng lẳng, thêm ghế đẩu tre dưới giàn. NPC phụ trách đứng cạnh: Hợi.

**Art Bible Anchors:**
- §1 nguyên tắc 2 ("mỗi ngày một đẹp thêm" đọc được ở góc 45°): mỗi cấp đổi khối và màu trong ô cố định
- §3: khối mềm như đồ chơi, vát cạnh tròn; công trình và mọi cấp nằm gọn trong ô, không tràn viền
- §6 và danh mục: giàn tre, mướp (Đạt, tre: MB §5)
- §8 và ADR-0003: công trình 512, 1 vật liệu, LOD 2; lá, tre, rạ dùng alpha-clip, không alpha-blend

**Flags (cần xử lý trước khi chốt):**
- Chi tiết phụ của cấp này (bù nhìn, chòi canh, gàu đan tre, phản tre, ấm tích, bao tải dệt, nong, giần sàng, rau muống thả…) chưa có dòng nguồn riêng ở MB §2/§5; CH-ERA-ACCURACY phải duyệt prompt trước khi sinh ảnh. Không thêm đồ ngoài mô tả.

**Generation Prompt:**
`Stylized 3D game asset concept, hand-painted albedo look with baked ambient occlusion, soft rounded toy-like bevelled shapes, chunky readable silhouette, chunky simple details, 'old but warm': lived-in, softly weathered, never dirty or shabby. Warm late-morning sun about 5000K, cool blue-violet shadows, camera at a high three-quarter 45 degree view, ONE object centred on a plain warm cream background (#F3E7C9), soft contact shadow only. An ordinary Red River Delta village in northern Vietnam, mid-1990s (1993-1997). Subject: a wider two-row bamboo trellis with denser leaves, many yellow flowers, several hanging loofah gourds, a small bamboo stool underneath. Level 2 of 3 for a single square village plot, same footprint as the other levels, only the silhouette grows. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no photoreal PBR, no tilt-shift, no text, no UI, no watermark, no logo. ALSO NO: combine harvester, motorised thresher, engine, belt or pulley, rice transplanter, plastic monobloc chairs, Japanese or Chinese garden bridge, pailou or paifang gate, pagoda or temple roof, stone lanterns, terraced fields, stilt houses, and no OTHER house, building, wall, fence or jar besides what the subject lists: the structure stands alone on its own bare square earth plot.`

**Status:** Needed

---

## ASSET-016: Giàn mướp lv3

| Field | Value |
|-------|-------|
| Category | 3D, struct (công trình trên ô) |
| Dimensions | LOD0 ≤ 5000 tam giác (ADR-0003 công trình lv3), đã gồm mọi bộ phận con; **nằm gọn trong chân ô**: bao ≤ 0,9 W × 0,9 W (W = cạnh ô, đặt ở spike), cao ≤ 0,9 W *(provisional, chỉnh ở spike)*; pivot ở tâm chân ô, mặt chính hướng +Z (về phía camera mặc định) |
| Format | FBX (GLB chỉ sau ADR-0006) |
| Naming | `struct_ganmuop_lv3` (+ `_LOD1`) |
| Texture Res | 512 (Art Bible §8 / ADR-0003: công trình); albedo + AO bake chung, không normal, không metallic |
| Vật liệu | 1 (shader chung, chỉ khác texture) |
| LOD | 2 mức (LOD1 ≈ 35%) |
| Skeleton | không; bộ phận chuyển động là transform con (ADR-0003: không SkinnedMeshRenderer cho công trình) |
| Bộ phận chuyển động / lớp phủ | `ready_overlay` (quả mướp thêm, bật khi sẵn sàng) |
| Chân ô | cùng chân với lv khác của công trình này; nâng cấp đổi **bóng dáng** (kiểm: tô đen ở 64 px phải đoán ra cấp) |

**Visual Description:**
Giàn mái vòm tre cao phủ lá thành bóng râm, nhiều quả mướp lủng lẳng, một chiếc phản tre nhỏ và ấm tích đất trong giỏ ủ dưới giàn (nâng bóng dáng thành mái vòm). NPC phụ trách đứng cạnh: Hợi.

**Art Bible Anchors:**
- §1 nguyên tắc 2 ("mỗi ngày một đẹp thêm" đọc được ở góc 45°): mỗi cấp đổi khối và màu trong ô cố định
- §3: khối mềm như đồ chơi, vát cạnh tròn; công trình và mọi cấp nằm gọn trong ô, không tràn viền
- §6 và danh mục: giàn tre, mướp (Đạt, tre: MB §5)
- §8 và ADR-0003: công trình 512, 1 vật liệu, LOD 2; lá, tre, rạ dùng alpha-clip, không alpha-blend

**Flags (cần xử lý trước khi chốt):**
- Chi tiết phụ của cấp này (bù nhìn, chòi canh, gàu đan tre, phản tre, ấm tích, bao tải dệt, nong, giần sàng, rau muống thả…) chưa có dòng nguồn riêng ở MB §2/§5; CH-ERA-ACCURACY phải duyệt prompt trước khi sinh ảnh. Không thêm đồ ngoài mô tả.
- **[unsourced — stylized]** (D-016, orchestrator 2026-12-05): không có nguồn ảnh cho vật này; cách điệu theo hình khối Bắc Bộ chung. Vẫn phải qua CH-ERA (prompt và ảnh) để loại kiểu Trung, Nhật và lỗi thời đại.

**Generation Prompt:**
`Stylized 3D game asset concept, hand-painted albedo look with baked ambient occlusion, soft rounded toy-like bevelled shapes, chunky readable silhouette, chunky simple details, 'old but warm': lived-in, softly weathered, never dirty or shabby. Warm late-morning sun about 5000K, cool blue-violet shadows, camera at a high three-quarter 45 degree view, ONE object centred on a plain warm cream background (#F3E7C9), soft contact shadow only. An ordinary Red River Delta village in northern Vietnam, mid-1990s (1993-1997). Subject: a flat-topped bamboo-pole pergola on tall posts tied with thin bamboo strips, covered in leaves, many long green luffa gourds hanging down (no arch), a small bamboo platform bed and a small brown eel-skin-glazed teapot (am tich) sitting in a woven straw tea-cosy basket, no Yixing teapot underneath. Level 3 of 3 for a single square village plot, same footprint as the other levels, only the silhouette grows. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no photoreal PBR, no tilt-shift, no text, no UI, no watermark, no logo. ALSO NO: combine harvester, motorised thresher, engine, belt or pulley, rice transplanter, plastic monobloc chairs, Japanese or Chinese garden bridge, pailou or paifang gate, pagoda or temple roof, stone lanterns, terraced fields, stilt houses, and no OTHER house, building, wall, fence or jar besides what the subject lists: the structure stands alone on its own bare square earth plot.`

**Status:** Needed

---

## ASSET-017: Vườn chuối lv1

| Field | Value |
|-------|-------|
| Category | 3D, struct (công trình trên ô) |
| Dimensions | LOD0 ≤ 2500 tam giác (ADR-0003 công trình lv1), đã gồm mọi bộ phận con; **nằm gọn trong chân ô**: bao ≤ 0,9 W × 0,9 W (W = cạnh ô, đặt ở spike), cao ≤ 0,5 W *(provisional, chỉnh ở spike)*; pivot ở tâm chân ô, mặt chính hướng +Z (về phía camera mặc định) |
| Format | FBX (GLB chỉ sau ADR-0006) |
| Naming | `struct_vuonchuoi_lv1` (+ `_LOD1`) |
| Texture Res | 512 (Art Bible §8 / ADR-0003: công trình); albedo + AO bake chung, không normal, không metallic |
| Vật liệu | 1 (shader chung, chỉ khác texture) |
| LOD | 2 mức (LOD1 ≈ 35%) |
| Skeleton | không; bộ phận chuyển động là transform con (ADR-0003: không SkinnedMeshRenderer cho công trình) |
| Bộ phận chuyển động / lớp phủ | `ready_overlay` (buồng chuối chín vàng) |
| Chân ô | cùng chân với lv khác của công trình này; nâng cấp đổi **bóng dáng** (kiểm: tô đen ở 64 px phải đoán ra cấp) |

**Visual Description:**
Hai cây chuối con trên đất nâu, lá còn cuộn. Bóng dáng: bụi thấp, lá vút lên. NPC phụ trách đứng cạnh: Hợi.

**Art Bible Anchors:**
- §1 nguyên tắc 2 ("mỗi ngày một đẹp thêm" đọc được ở góc 45°): mỗi cấp đổi khối và màu trong ô cố định
- §3: khối mềm như đồ chơi, vát cạnh tròn; công trình và mọi cấp nằm gọn trong ô, không tràn viền
- §6 và danh mục: chuối vườn nhà Bắc Bộ (Đạt)
- §8 và ADR-0003: công trình 512, 1 vật liệu, LOD 2; lá, tre, rạ dùng alpha-clip, không alpha-blend

**Flags (cần xử lý trước khi chốt):**
- Chi tiết phụ của cấp này (bù nhìn, chòi canh, gàu đan tre, phản tre, ấm tích, bao tải dệt, nong, giần sàng, rau muống thả…) chưa có dòng nguồn riêng ở MB §2/§5; CH-ERA-ACCURACY phải duyệt prompt trước khi sinh ảnh. Không thêm đồ ngoài mô tả.
- Mô hình Tripo (nếu dùng) phải giảm lưới về ngân sách trước khi nhập; hỏi chủ dự án trước mỗi đợt credit Tripo (CLAUDE.md luật 4).

**Generation Prompt:**
`Stylized 3D game asset concept, hand-painted albedo look with baked ambient occlusion, soft rounded toy-like bevelled shapes, chunky readable silhouette, chunky simple details, 'old but warm': lived-in, softly weathered, never dirty or shabby. Warm late-morning sun about 5000K, cool blue-violet shadows, camera at a high three-quarter 45 degree view, ONE object centred on a plain warm cream background (#F3E7C9), soft contact shadow only. An ordinary Red River Delta village in northern Vietnam, mid-1990s (1993-1997). Subject: two young banana plants on brown earth with rolled new leaves. Level 1 of 3 for a single square village plot, same footprint as the other levels, only the silhouette grows. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no photoreal PBR, no tilt-shift, no text, no UI, no watermark, no logo. ALSO NO: combine harvester, motorised thresher, engine, belt or pulley, rice transplanter, plastic monobloc chairs, Japanese or Chinese garden bridge, pailou or paifang gate, pagoda or temple roof, stone lanterns, terraced fields, stilt houses, and no OTHER house, building, wall, fence or jar besides what the subject lists: the structure stands alone on its own bare square earth plot.`

**Status:** Needed

---

## ASSET-018: Vườn chuối lv2

| Field | Value |
|-------|-------|
| Category | 3D, struct (công trình trên ô) |
| Dimensions | LOD0 ≤ 3500 tam giác (ADR-0003 công trình lv2), đã gồm mọi bộ phận con; **nằm gọn trong chân ô**: bao ≤ 0,9 W × 0,9 W (W = cạnh ô, đặt ở spike), cao ≤ 0,7 W *(provisional, chỉnh ở spike)*; pivot ở tâm chân ô, mặt chính hướng +Z (về phía camera mặc định) |
| Format | FBX (GLB chỉ sau ADR-0006) |
| Naming | `struct_vuonchuoi_lv2` (+ `_LOD1`) |
| Texture Res | 512 (Art Bible §8 / ADR-0003: công trình); albedo + AO bake chung, không normal, không metallic |
| Vật liệu | 1 (shader chung, chỉ khác texture) |
| LOD | 2 mức (LOD1 ≈ 35%) |
| Skeleton | không; bộ phận chuyển động là transform con (ADR-0003: không SkinnedMeshRenderer cho công trình) |
| Bộ phận chuyển động / lớp phủ | `ready_overlay` (buồng chuối chín vàng) |
| Chân ô | cùng chân với lv khác của công trình này; nâng cấp đổi **bóng dáng** (kiểm: tô đen ở 64 px phải đoán ra cấp) |

**Visual Description:**
Bốn cây chuối, lá xoè rộng, rách mép nhẹ, một buồng chuối xanh. NPC phụ trách đứng cạnh: Hợi.

**Art Bible Anchors:**
- §1 nguyên tắc 2 ("mỗi ngày một đẹp thêm" đọc được ở góc 45°): mỗi cấp đổi khối và màu trong ô cố định
- §3: khối mềm như đồ chơi, vát cạnh tròn; công trình và mọi cấp nằm gọn trong ô, không tràn viền
- §6 và danh mục: chuối vườn nhà Bắc Bộ (Đạt)
- §8 và ADR-0003: công trình 512, 1 vật liệu, LOD 2; lá, tre, rạ dùng alpha-clip, không alpha-blend

**Flags (cần xử lý trước khi chốt):**
- Chi tiết phụ của cấp này (bù nhìn, chòi canh, gàu đan tre, phản tre, ấm tích, bao tải dệt, nong, giần sàng, rau muống thả…) chưa có dòng nguồn riêng ở MB §2/§5; CH-ERA-ACCURACY phải duyệt prompt trước khi sinh ảnh. Không thêm đồ ngoài mô tả.

**Generation Prompt:**
`Stylized 3D game asset concept, hand-painted albedo look with baked ambient occlusion, soft rounded toy-like bevelled shapes, chunky readable silhouette, chunky simple details, 'old but warm': lived-in, softly weathered, never dirty or shabby. Warm late-morning sun about 5000K, cool blue-violet shadows, camera at a high three-quarter 45 degree view, ONE object centred on a plain warm cream background (#F3E7C9), soft contact shadow only. An ordinary Red River Delta village in northern Vietnam, mid-1990s (1993-1997). Subject: four banana plants with broad slightly torn leaves and one green banana bunch. Level 2 of 3 for a single square village plot, same footprint as the other levels, only the silhouette grows. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no photoreal PBR, no tilt-shift, no text, no UI, no watermark, no logo. ALSO NO: combine harvester, motorised thresher, engine, belt or pulley, rice transplanter, plastic monobloc chairs, Japanese or Chinese garden bridge, pailou or paifang gate, pagoda or temple roof, stone lanterns, terraced fields, stilt houses, and no OTHER house, building, wall, fence or jar besides what the subject lists: the structure stands alone on its own bare square earth plot.`

**Status:** Needed

---

## ASSET-019: Vườn chuối lv3

| Field | Value |
|-------|-------|
| Category | 3D, struct (công trình trên ô) |
| Dimensions | LOD0 ≤ 5000 tam giác (ADR-0003 công trình lv3), đã gồm mọi bộ phận con; **nằm gọn trong chân ô**: bao ≤ 0,9 W × 0,9 W (W = cạnh ô, đặt ở spike), cao ≤ 0,9 W *(provisional, chỉnh ở spike)*; pivot ở tâm chân ô, mặt chính hướng +Z (về phía camera mặc định) |
| Format | FBX (GLB chỉ sau ADR-0006) |
| Naming | `struct_vuonchuoi_lv3` (+ `_LOD1`) |
| Texture Res | 512 (Art Bible §8 / ADR-0003: công trình); albedo + AO bake chung, không normal, không metallic |
| Vật liệu | 1 (shader chung, chỉ khác texture) |
| LOD | 2 mức (LOD1 ≈ 35%) |
| Skeleton | không; bộ phận chuyển động là transform con (ADR-0003: không SkinnedMeshRenderer cho công trình) |
| Bộ phận chuyển động / lớp phủ | `ready_overlay` (buồng chuối chín vàng) |
| Chân ô | cùng chân với lv khác của công trình này; nâng cấp đổi **bóng dáng** (kiểm: tô đen ở 64 px phải đoán ra cấp) |

**Visual Description:**
Bụi chuối đầy đặn cao nhất ô, lá rách mép tự nhiên (cũ mà ấm), một buồng chuối chín vàng và một chồi con; lá dùng thẻ alpha-clip. NPC phụ trách đứng cạnh: Hợi.

**Art Bible Anchors:**
- §1 nguyên tắc 2 ("mỗi ngày một đẹp thêm" đọc được ở góc 45°): mỗi cấp đổi khối và màu trong ô cố định
- §3: khối mềm như đồ chơi, vát cạnh tròn; công trình và mọi cấp nằm gọn trong ô, không tràn viền
- §6 và danh mục: chuối vườn nhà Bắc Bộ (Đạt)
- §8 và ADR-0003: công trình 512, 1 vật liệu, LOD 2; lá, tre, rạ dùng alpha-clip, không alpha-blend

**Flags (cần xử lý trước khi chốt):**
- Chi tiết phụ của cấp này (bù nhìn, chòi canh, gàu đan tre, phản tre, ấm tích, bao tải dệt, nong, giần sàng, rau muống thả…) chưa có dòng nguồn riêng ở MB §2/§5; CH-ERA-ACCURACY phải duyệt prompt trước khi sinh ảnh. Không thêm đồ ngoài mô tả.

**Generation Prompt:**
`Stylized 3D game asset concept, hand-painted albedo look with baked ambient occlusion, soft rounded toy-like bevelled shapes, chunky readable silhouette, chunky simple details, 'old but warm': lived-in, softly weathered, never dirty or shabby. Warm late-morning sun about 5000K, cool blue-violet shadows, camera at a high three-quarter 45 degree view, ONE object centred on a plain warm cream background (#F3E7C9), soft contact shadow only. An ordinary Red River Delta village in northern Vietnam, mid-1990s (1993-1997). Subject: a dense tall banana grove with naturally torn leaf edges, one ripe yellow banana bunch and a small sucker shoot. Level 3 of 3 for a single square village plot, same footprint as the other levels, only the silhouette grows. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no photoreal PBR, no tilt-shift, no text, no UI, no watermark, no logo. ALSO NO: combine harvester, motorised thresher, engine, belt or pulley, rice transplanter, plastic monobloc chairs, Japanese or Chinese garden bridge, pailou or paifang gate, pagoda or temple roof, stone lanterns, terraced fields, stilt houses, and no OTHER house, building, wall, fence or jar besides what the subject lists: the structure stands alone on its own bare square earth plot.`

**Status:** Needed

---

## ASSET-020: Máy tuốt lúa đạp chân lv1

| Field | Value |
|-------|-------|
| Category | 3D, struct (công trình trên ô) |
| Dimensions | LOD0 ≤ 2500 tam giác (ADR-0003 công trình lv1), đã gồm mọi bộ phận con; **nằm gọn trong chân ô**: bao ≤ 0,9 W × 0,9 W (W = cạnh ô, đặt ở spike), cao ≤ 0,5 W *(provisional, chỉnh ở spike)*; pivot ở tâm chân ô, mặt chính hướng +Z (về phía camera mặc định) |
| Format | FBX (GLB chỉ sau ADR-0006) |
| Naming | `struct_maytuotdapchan_lv1` (+ `_LOD1`) |
| Texture Res | 512 (Art Bible §8 / ADR-0003: công trình); albedo + AO bake chung, không normal, không metallic |
| Vật liệu | 1 (shader chung, chỉ khác texture) |
| LOD | 2 mức (LOD1 ≈ 35%) |
| Skeleton | không; bộ phận chuyển động là transform con (ADR-0003: không SkinnedMeshRenderer cho công trình) |
| Bộ phận chuyển động / lớp phủ | `pedal` (bàn đạp lên xuống) và `drum` (trống tuốt quay); chỉ là transform con, không skeleton |
| Chân ô | cùng chân với lv khác của công trình này; nâng cấp đổi **bóng dáng** (kiểm: tô đen ở 64 px phải đoán ra cấp) |

**Visual Description:**
Máy tuốt đạp chân: khung gỗ, trống tuốt có răng sắt cong quay bằng bàn đạp, một bó lúa gác lên. Bóng dáng: cái khung thấp có bàn đạp. NPC phụ trách đứng cạnh: Thân.

**Art Bible Anchors:**
- §1 nguyên tắc 2 ("mỗi ngày một đẹp thêm" đọc được ở góc 45°): mỗi cấp đổi khối và màu trong ô cố định
- §3: khối mềm như đồ chơi, vát cạnh tròn; công trình và mọi cấp nằm gọn trong ô, không tràn viền
- §6 và danh mục: công cụ tuốt lúa đạp chân
- §8 và ADR-0003: công trình 512, 1 vật liệu, LOD 2; lá, tre, rạ dùng alpha-clip, không alpha-blend

**Flags (cần xử lý trước khi chốt):**
- MB §2 Nông nghiệp: công cụ `[unsourced]`; danh mục ghi "Đạt, nguồn chưa có". Tuyệt đối không động cơ (máy tuốt động cơ nhỏ cũng `[unsourced]`) và không máy gặt đập liên hợp (MB §3).
- Chi tiết phụ của cấp này (bù nhìn, chòi canh, gàu đan tre, phản tre, ấm tích, bao tải dệt, nong, giần sàng, rau muống thả…) chưa có dòng nguồn riêng ở MB §2/§5; CH-ERA-ACCURACY phải duyệt prompt trước khi sinh ảnh. Không thêm đồ ngoài mô tả.
- Mô hình Tripo (nếu dùng) phải giảm lưới về ngân sách trước khi nhập; hỏi chủ dự án trước mỗi đợt credit Tripo (CLAUDE.md luật 4).
- **[unsourced — stylized]** (D-016, orchestrator 2026-12-05): không có nguồn ảnh cho vật này; cách điệu theo hình khối Bắc Bộ chung. Vẫn phải qua CH-ERA (prompt và ảnh) để loại kiểu Trung, Nhật và lỗi thời đại.

**Generation Prompt:**
`Stylized 3D game asset concept, hand-painted albedo look with baked ambient occlusion, soft rounded toy-like bevelled shapes, chunky readable silhouette, chunky simple details, 'old but warm': lived-in, softly weathered, never dirty or shabby. Warm late-morning sun about 5000K, cool blue-violet shadows, camera at a high three-quarter 45 degree view, ONE object centred on a plain warm cream background (#F3E7C9), soft contact shadow only. An ordinary Red River Delta village in northern Vietnam, mid-1990s (1993-1997). Subject: a wooden foot-pedal rice threshing machine: low timber frame, a drum with bent iron teeth turned by a foot pedal, a bundle of golden rice resting on it. Level 1 of 3 for a single square village plot, same footprint as the other levels, only the silhouette grows. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no photoreal PBR, no tilt-shift, no text, no UI, no watermark, no logo. ALSO NO: combine harvester, motorised thresher, engine, belt or pulley, rice transplanter, plastic monobloc chairs, Japanese or Chinese garden bridge, pailou or paifang gate, pagoda or temple roof, stone lanterns, terraced fields, stilt houses, and no OTHER house, building, wall, fence or jar besides what the subject lists: the structure stands alone on its own bare square earth plot.`

**Status:** Needed

---

## ASSET-021: Máy tuốt lúa đạp chân lv2

| Field | Value |
|-------|-------|
| Category | 3D, struct (công trình trên ô) |
| Dimensions | LOD0 ≤ 3500 tam giác (ADR-0003 công trình lv2), đã gồm mọi bộ phận con; **nằm gọn trong chân ô**: bao ≤ 0,9 W × 0,9 W (W = cạnh ô, đặt ở spike), cao ≤ 0,7 W *(provisional, chỉnh ở spike)*; pivot ở tâm chân ô, mặt chính hướng +Z (về phía camera mặc định) |
| Format | FBX (GLB chỉ sau ADR-0006) |
| Naming | `struct_maytuotdapchan_lv2` (+ `_LOD1`) |
| Texture Res | 512 (Art Bible §8 / ADR-0003: công trình); albedo + AO bake chung, không normal, không metallic |
| Vật liệu | 1 (shader chung, chỉ khác texture) |
| LOD | 2 mức (LOD1 ≈ 35%) |
| Skeleton | không; bộ phận chuyển động là transform con (ADR-0003: không SkinnedMeshRenderer cho công trình) |
| Bộ phận chuyển động / lớp phủ | `pedal` (bàn đạp lên xuống) và `drum` (trống tuốt quay); chỉ là transform con, không skeleton |
| Chân ô | cùng chân với lv khác của công trình này; nâng cấp đổi **bóng dáng** (kiểm: tô đen ở 64 px phải đoán ra cấp) |

**Visual Description:**
Thêm tấm che bằng phên tre chắn thóc bắn, rổ hứng thóc, bàn đạp có tay quay lớn hơn. NPC phụ trách đứng cạnh: Thân.

**Art Bible Anchors:**
- §1 nguyên tắc 2 ("mỗi ngày một đẹp thêm" đọc được ở góc 45°): mỗi cấp đổi khối và màu trong ô cố định
- §3: khối mềm như đồ chơi, vát cạnh tròn; công trình và mọi cấp nằm gọn trong ô, không tràn viền
- §6 và danh mục: công cụ tuốt lúa đạp chân
- §8 và ADR-0003: công trình 512, 1 vật liệu, LOD 2; lá, tre, rạ dùng alpha-clip, không alpha-blend

**Flags (cần xử lý trước khi chốt):**
- Chi tiết phụ của cấp này (bù nhìn, chòi canh, gàu đan tre, phản tre, ấm tích, bao tải dệt, nong, giần sàng, rau muống thả…) chưa có dòng nguồn riêng ở MB §2/§5; CH-ERA-ACCURACY phải duyệt prompt trước khi sinh ảnh. Không thêm đồ ngoài mô tả.
- **[unsourced — stylized]** (D-016, orchestrator 2026-12-05): không có nguồn ảnh cho vật này; cách điệu theo hình khối Bắc Bộ chung. Vẫn phải qua CH-ERA (prompt và ảnh) để loại kiểu Trung, Nhật và lỗi thời đại.

**Generation Prompt:**
`Stylized 3D game asset concept, hand-painted albedo look with baked ambient occlusion, soft rounded toy-like bevelled shapes, chunky readable silhouette, chunky simple details, 'old but warm': lived-in, softly weathered, never dirty or shabby. Warm late-morning sun about 5000K, cool blue-violet shadows, camera at a high three-quarter 45 degree view, ONE object centred on a plain warm cream background (#F3E7C9), soft contact shadow only. An ordinary Red River Delta village in northern Vietnam, mid-1990s (1993-1997). Subject: the same pedal thresher with a woven bamboo splash screen, a basket catching grain, a larger pedal crank. Level 2 of 3 for a single square village plot, same footprint as the other levels, only the silhouette grows. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no photoreal PBR, no tilt-shift, no text, no UI, no watermark, no logo. ALSO NO: combine harvester, motorised thresher, engine, belt or pulley, rice transplanter, plastic monobloc chairs, Japanese or Chinese garden bridge, pailou or paifang gate, pagoda or temple roof, stone lanterns, terraced fields, stilt houses, and no OTHER house, building, wall, fence or jar besides what the subject lists: the structure stands alone on its own bare square earth plot.`

**Status:** Needed

---

## ASSET-022: Máy tuốt lúa đạp chân lv3

| Field | Value |
|-------|-------|
| Category | 3D, struct (công trình trên ô) |
| Dimensions | LOD0 ≤ 5000 tam giác (ADR-0003 công trình lv3), đã gồm mọi bộ phận con; **nằm gọn trong chân ô**: bao ≤ 0,9 W × 0,9 W (W = cạnh ô, đặt ở spike), cao ≤ 0,9 W *(provisional, chỉnh ở spike)*; pivot ở tâm chân ô, mặt chính hướng +Z (về phía camera mặc định) |
| Format | FBX (GLB chỉ sau ADR-0006) |
| Naming | `struct_maytuotdapchan_lv3` (+ `_LOD1`) |
| Texture Res | 512 (Art Bible §8 / ADR-0003: công trình); albedo + AO bake chung, không normal, không metallic |
| Vật liệu | 1 (shader chung, chỉ khác texture) |
| LOD | 2 mức (LOD1 ≈ 35%) |
| Skeleton | không; bộ phận chuyển động là transform con (ADR-0003: không SkinnedMeshRenderer cho công trình) |
| Bộ phận chuyển động / lớp phủ | `pedal` (bàn đạp lên xuống) và `drum` (trống tuốt quay); chỉ là transform con, không skeleton |
| Chân ô | cùng chân với lv khác của công trình này; nâng cấp đổi **bóng dáng** (kiểm: tô đen ở 64 px phải đoán ra cấp) |

**Visual Description:**
Thêm mái rạ nhỏ che máy trên bốn cột tre, một nong thóc phơi bên cạnh và bao tải dệt xếp góc (nâng bóng dáng có mái). NPC phụ trách đứng cạnh: Thân.

**Art Bible Anchors:**
- §1 nguyên tắc 2 ("mỗi ngày một đẹp thêm" đọc được ở góc 45°): mỗi cấp đổi khối và màu trong ô cố định
- §3: khối mềm như đồ chơi, vát cạnh tròn; công trình và mọi cấp nằm gọn trong ô, không tràn viền
- §6 và danh mục: công cụ tuốt lúa đạp chân
- §8 và ADR-0003: công trình 512, 1 vật liệu, LOD 2; lá, tre, rạ dùng alpha-clip, không alpha-blend

**Flags (cần xử lý trước khi chốt):**
- Chi tiết phụ của cấp này (bù nhìn, chòi canh, gàu đan tre, phản tre, ấm tích, bao tải dệt, nong, giần sàng, rau muống thả…) chưa có dòng nguồn riêng ở MB §2/§5; CH-ERA-ACCURACY phải duyệt prompt trước khi sinh ảnh. Không thêm đồ ngoài mô tả.
- **[unsourced — stylized]** (D-016, orchestrator 2026-12-05): không có nguồn ảnh cho vật này; cách điệu theo hình khối Bắc Bộ chung. Vẫn phải qua CH-ERA (prompt và ảnh) để loại kiểu Trung, Nhật và lỗi thời đại.

**Generation Prompt:**
`Stylized 3D game asset concept, hand-painted albedo look with baked ambient occlusion, soft rounded toy-like bevelled shapes, chunky readable silhouette, chunky simple details, 'old but warm': lived-in, softly weathered, never dirty or shabby. Warm late-morning sun about 5000K, cool blue-violet shadows, camera at a high three-quarter 45 degree view, ONE object centred on a plain warm cream background (#F3E7C9), soft contact shadow only. An ordinary Red River Delta village in northern Vietnam, mid-1990s (1993-1997). Subject: the pedal thresher under a small thatched roof on four bamboo posts, a flat bamboo tray of drying grain and plain woven sacks stacked in the corner. Level 3 of 3 for a single square village plot, same footprint as the other levels, only the silhouette grows. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no photoreal PBR, no tilt-shift, no text, no UI, no watermark, no logo. ALSO NO: combine harvester, motorised thresher, engine, belt or pulley, rice transplanter, plastic monobloc chairs, Japanese or Chinese garden bridge, pailou or paifang gate, pagoda or temple roof, stone lanterns, terraced fields, stilt houses, and no OTHER house, building, wall, fence or jar besides what the subject lists: the structure stands alone on its own bare square earth plot.`

**Status:** Needed

---

## ASSET-023: Cối xay thóc lv1

| Field | Value |
|-------|-------|
| Category | 3D, struct (công trình trên ô) |
| Dimensions | LOD0 ≤ 2500 tam giác (ADR-0003 công trình lv1), đã gồm mọi bộ phận con; **nằm gọn trong chân ô**: bao ≤ 0,9 W × 0,9 W (W = cạnh ô, đặt ở spike), cao ≤ 0,5 W *(provisional, chỉnh ở spike)*; pivot ở tâm chân ô, mặt chính hướng +Z (về phía camera mặc định) |
| Format | FBX (GLB chỉ sau ADR-0006) |
| Naming | `struct_coixaythoc_lv1` (+ `_LOD1`) |
| Texture Res | 512 (Art Bible §8 / ADR-0003: công trình); albedo + AO bake chung, không normal, không metallic |
| Vật liệu | 1 (shader chung, chỉ khác texture) |
| LOD | 2 mức (LOD1 ≈ 35%) |
| Skeleton | không; bộ phận chuyển động là transform con (ADR-0003: không SkinnedMeshRenderer cho công trình) |
| Bộ phận chuyển động / lớp phủ | `handle` (cần đẩy kéo treo dây) và `upper_stone` (cối trên quay); transform con |
| Chân ô | cùng chân với lv khác của công trình này; nâng cấp đổi **bóng dáng** (kiểm: tô đen ở 64 px phải đoán ra cấp) |

**Visual Description:**
Cối xay thóc quay tay: hai tảng cối gỗ trát đất sét trên giá gỗ thấp, một cần gỗ dài đẩy kéo treo dây, cái rổ tre hứng gạo bên dưới. NPC phụ trách đứng cạnh: Thân.

**Art Bible Anchors:**
- §1 nguyên tắc 2 ("mỗi ngày một đẹp thêm" đọc được ở góc 45°): mỗi cấp đổi khối và màu trong ô cố định
- §3: khối mềm như đồ chơi, vát cạnh tròn; công trình và mọi cấp nằm gọn trong ô, không tràn viền
- §6 và danh mục: cối xay quay tay hoặc cối gỗ (không động cơ)
- §8 và ADR-0003: công trình 512, 1 vật liệu, LOD 2; lá, tre, rạ dùng alpha-clip, không alpha-blend

**Flags (cần xử lý trước khi chốt):**
- CH-ERA-ACCURACY: cơ cấu cối (cần đẩy kéo treo dây, răng gỗ) **chưa có nguồn xác nhận**; cần Bảo tàng Dân tộc học hoặc cultural-historian kiểm trước khi sinh ảnh. Năm 1993–97 máy xay xát chạy điện/dầu đã phổ biến nên cối tay hợp là đồ cũ trong xóm. Hình dáng cối xay cần art kiểm (danh mục: "hình dáng cần art kiểm"); MB không có dòng nguồn riêng. Spec chọn cối xay **đẩy kéo bằng tay (cần gỗ treo dây), không trâu kéo** (câu hỏi mở 5 của danh mục); chủ dự án đổi thì thêm một vật nuôi.
- Chi tiết phụ của cấp này (bù nhìn, chòi canh, gàu đan tre, phản tre, ấm tích, bao tải dệt, nong, giần sàng, rau muống thả…) chưa có dòng nguồn riêng ở MB §2/§5; CH-ERA-ACCURACY phải duyệt prompt trước khi sinh ảnh. Không thêm đồ ngoài mô tả.
- Mô hình Tripo (nếu dùng) phải giảm lưới về ngân sách trước khi nhập; hỏi chủ dự án trước mỗi đợt credit Tripo (CLAUDE.md luật 4).
- **[unsourced — stylized]** (D-016, orchestrator 2026-12-05): không có nguồn ảnh cho vật này; cách điệu theo hình khối Bắc Bộ chung. Vẫn phải qua CH-ERA (prompt và ảnh) để loại kiểu Trung, Nhật và lỗi thời đại.

**Generation Prompt:**
`Stylized 3D game asset concept, hand-painted albedo look with baked ambient occlusion, soft rounded toy-like bevelled shapes, chunky readable silhouette, chunky simple details, 'old but warm': lived-in, softly weathered, never dirty or shabby. Warm late-morning sun about 5000K, cool blue-violet shadows, camera at a high three-quarter 45 degree view, ONE object centred on a plain warm cream background (#F3E7C9), soft contact shadow only. An ordinary Red River Delta village in northern Vietnam, mid-1990s (1993-1997). Subject: a hand-pushed rice mill: two clay-and-wood millstones with wooden teeth on a low wooden stand, a long wooden push-pull handle hanging from a rope, a woven bamboo basket catching rice below. Level 1 of 3 for a single square village plot, same footprint as the other levels, only the silhouette grows. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no photoreal PBR, no tilt-shift, no text, no UI, no watermark, no logo. ALSO NO: combine harvester, motorised thresher, engine, belt or pulley, rice transplanter, plastic monobloc chairs, Japanese or Chinese garden bridge, pailou or paifang gate, pagoda or temple roof, stone lanterns, terraced fields, stilt houses, and no OTHER house, building, wall, fence or jar besides what the subject lists: the structure stands alone on its own bare square earth plot. ALSO NO: granite or carved stone quern, L-shaped crank handle, donkey or ox, water wheel.`

**Status:** Needed

---

## ASSET-024: Cối xay thóc lv2

| Field | Value |
|-------|-------|
| Category | 3D, struct (công trình trên ô) |
| Dimensions | LOD0 ≤ 3500 tam giác (ADR-0003 công trình lv2), đã gồm mọi bộ phận con; **nằm gọn trong chân ô**: bao ≤ 0,9 W × 0,9 W (W = cạnh ô, đặt ở spike), cao ≤ 0,7 W *(provisional, chỉnh ở spike)*; pivot ở tâm chân ô, mặt chính hướng +Z (về phía camera mặc định) |
| Format | FBX (GLB chỉ sau ADR-0006) |
| Naming | `struct_coixaythoc_lv2` (+ `_LOD1`) |
| Texture Res | 512 (Art Bible §8 / ADR-0003: công trình); albedo + AO bake chung, không normal, không metallic |
| Vật liệu | 1 (shader chung, chỉ khác texture) |
| LOD | 2 mức (LOD1 ≈ 35%) |
| Skeleton | không; bộ phận chuyển động là transform con (ADR-0003: không SkinnedMeshRenderer cho công trình) |
| Bộ phận chuyển động / lớp phủ | `handle` (cần đẩy kéo treo dây) và `upper_stone` (cối trên quay); transform con |
| Chân ô | cùng chân với lv khác của công trình này; nâng cấp đổi **bóng dáng** (kiểm: tô đen ở 64 px phải đoán ra cấp) |

**Visual Description:**
Giá gỗ cao hơn có sàn đứng, cần đẩy kéo dài cho hai người, thêm cái nia và chổi rơm bên cối. NPC phụ trách đứng cạnh: Thân.

**Art Bible Anchors:**
- §1 nguyên tắc 2 ("mỗi ngày một đẹp thêm" đọc được ở góc 45°): mỗi cấp đổi khối và màu trong ô cố định
- §3: khối mềm như đồ chơi, vát cạnh tròn; công trình và mọi cấp nằm gọn trong ô, không tràn viền
- §6 và danh mục: cối xay quay tay hoặc cối gỗ (không động cơ)
- §8 và ADR-0003: công trình 512, 1 vật liệu, LOD 2; lá, tre, rạ dùng alpha-clip, không alpha-blend

**Flags (cần xử lý trước khi chốt):**
- Chi tiết phụ của cấp này (bù nhìn, chòi canh, gàu đan tre, phản tre, ấm tích, bao tải dệt, nong, giần sàng, rau muống thả…) chưa có dòng nguồn riêng ở MB §2/§5; CH-ERA-ACCURACY phải duyệt prompt trước khi sinh ảnh. Không thêm đồ ngoài mô tả.
- **[unsourced — stylized]** (D-016, orchestrator 2026-12-05): không có nguồn ảnh cho vật này; cách điệu theo hình khối Bắc Bộ chung. Vẫn phải qua CH-ERA (prompt và ảnh) để loại kiểu Trung, Nhật và lỗi thời đại.

**Generation Prompt:**
`Stylized 3D game asset concept, hand-painted albedo look with baked ambient occlusion, soft rounded toy-like bevelled shapes, chunky readable silhouette, chunky simple details, 'old but warm': lived-in, softly weathered, never dirty or shabby. Warm late-morning sun about 5000K, cool blue-violet shadows, camera at a high three-quarter 45 degree view, ONE object centred on a plain warm cream background (#F3E7C9), soft contact shadow only. An ordinary Red River Delta village in northern Vietnam, mid-1990s (1993-1997). Subject: the same rice mill standing on a low brick base close to the ground (no raised wooden platform, no ladder) with a long two-person push-pull handle on ropes, a flat round bamboo tray (nia) and a straw broom beside it. Level 2 of 3 for a single square village plot, same footprint as the other levels, only the silhouette grows. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no photoreal PBR, no tilt-shift, no text, no UI, no watermark, no logo. ALSO NO: combine harvester, motorised thresher, engine, belt or pulley, rice transplanter, plastic monobloc chairs, Japanese or Chinese garden bridge, pailou or paifang gate, pagoda or temple roof, stone lanterns, terraced fields, stilt houses, and no OTHER house, building, wall, fence or jar besides what the subject lists: the structure stands alone on its own bare square earth plot. ALSO NO: granite or carved stone quern, L-shaped crank handle, donkey or ox, water wheel.`

**Status:** Needed

---

## ASSET-025: Cối xay thóc lv3

| Field | Value |
|-------|-------|
| Category | 3D, struct (công trình trên ô) |
| Dimensions | LOD0 ≤ 5000 tam giác (ADR-0003 công trình lv3), đã gồm mọi bộ phận con; **nằm gọn trong chân ô**: bao ≤ 0,9 W × 0,9 W (W = cạnh ô, đặt ở spike), cao ≤ 0,9 W *(provisional, chỉnh ở spike)*; pivot ở tâm chân ô, mặt chính hướng +Z (về phía camera mặc định) |
| Format | FBX (GLB chỉ sau ADR-0006) |
| Naming | `struct_coixaythoc_lv3` (+ `_LOD1`) |
| Texture Res | 512 (Art Bible §8 / ADR-0003: công trình); albedo + AO bake chung, không normal, không metallic |
| Vật liệu | 1 (shader chung, chỉ khác texture) |
| LOD | 2 mức (LOD1 ≈ 35%) |
| Skeleton | không; bộ phận chuyển động là transform con (ADR-0003: không SkinnedMeshRenderer cho công trình) |
| Bộ phận chuyển động / lớp phủ | `handle` (cần đẩy kéo treo dây) và `upper_stone` (cối trên quay); transform con |
| Chân ô | cùng chân với lv khác của công trình này; nâng cấp đổi **bóng dáng** (kiểm: tô đen ở 64 px phải đoán ra cấp) |

**Visual Description:**
Cối đặt dưới rạp mái rạ bốn cột, thêm sàng, giần và bao tải dệt đựng thóc, một cái chum sành chứa gạo (nâng bóng dáng có rạp). NPC phụ trách đứng cạnh: Thân.

**Art Bible Anchors:**
- §1 nguyên tắc 2 ("mỗi ngày một đẹp thêm" đọc được ở góc 45°): mỗi cấp đổi khối và màu trong ô cố định
- §3: khối mềm như đồ chơi, vát cạnh tròn; công trình và mọi cấp nằm gọn trong ô, không tràn viền
- §6 và danh mục: cối xay quay tay hoặc cối gỗ (không động cơ)
- §8 và ADR-0003: công trình 512, 1 vật liệu, LOD 2; lá, tre, rạ dùng alpha-clip, không alpha-blend

**Flags (cần xử lý trước khi chốt):**
- Chi tiết phụ của cấp này (bù nhìn, chòi canh, gàu đan tre, phản tre, ấm tích, bao tải dệt, nong, giần sàng, rau muống thả…) chưa có dòng nguồn riêng ở MB §2/§5; CH-ERA-ACCURACY phải duyệt prompt trước khi sinh ảnh. Không thêm đồ ngoài mô tả.
- **[unsourced — stylized]** (D-016, orchestrator 2026-12-05): không có nguồn ảnh cho vật này; cách điệu theo hình khối Bắc Bộ chung. Vẫn phải qua CH-ERA (prompt và ảnh) để loại kiểu Trung, Nhật và lỗi thời đại.

**Generation Prompt:**
`Stylized 3D game asset concept, hand-painted albedo look with baked ambient occlusion, soft rounded toy-like bevelled shapes, chunky readable silhouette, chunky simple details, 'old but warm': lived-in, softly weathered, never dirty or shabby. Warm late-morning sun about 5000K, cool blue-violet shadows, camera at a high three-quarter 45 degree view, ONE object centred on a plain warm cream background (#F3E7C9), soft contact shadow only. An ordinary Red River Delta village in northern Vietnam, mid-1990s (1993-1997). Subject: the rice mill under a four-post thatched shelter, sieves and woven sacks of grain, a brown glazed clay jar of rice. Level 3 of 3 for a single square village plot, same footprint as the other levels, only the silhouette grows. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no photoreal PBR, no tilt-shift, no text, no UI, no watermark, no logo. ALSO NO: combine harvester, motorised thresher, engine, belt or pulley, rice transplanter, plastic monobloc chairs, Japanese or Chinese garden bridge, pailou or paifang gate, pagoda or temple roof, stone lanterns, terraced fields, stilt houses, and no OTHER house, building, wall, fence or jar besides what the subject lists: the structure stands alone on its own bare square earth plot. ALSO NO: granite or carved stone quern, L-shaped crank handle, donkey or ox, water wheel.`

**Status:** Needed

---

## ASSET-026: Chuồng gà lv1

| Field | Value |
|-------|-------|
| Category | 3D, struct (công trình trên ô) |
| Dimensions | LOD0 ≤ 2500 tam giác (ADR-0003 công trình lv1), đã gồm mọi bộ phận con; **nằm gọn trong chân ô**: bao ≤ 0,9 W × 0,9 W (W = cạnh ô, đặt ở spike), cao ≤ 0,5 W *(provisional, chỉnh ở spike)*; pivot ở tâm chân ô, mặt chính hướng +Z (về phía camera mặc định) |
| Format | FBX (GLB chỉ sau ADR-0006) |
| Naming | `struct_chuongga_lv1` (+ `_LOD1`) |
| Texture Res | 512 (Art Bible §8 / ADR-0003: công trình); albedo + AO bake chung, không normal, không metallic |
| Vật liệu | 1 (shader chung, chỉ khác texture) |
| LOD | 2 mức (LOD1 ≈ 35%) |
| Skeleton | không; bộ phận chuyển động là transform con (ADR-0003: không SkinnedMeshRenderer cho công trình) |
| Bộ phận chuyển động / lớp phủ | không có (gà là tài sản `pet_ga` riêng, sinh ra quanh chuồng) |
| Chân ô | cùng chân với lv khác của công trình này; nâng cấp đổi **bóng dáng** (kiểm: tô đen ở 64 px phải đoán ra cấp) |

**Visual Description:**
Chuồng gà nhỏ bằng tre đan, mái rạ, một thang tre nhỏ, một máng ăn bằng ống tre. NPC phụ trách đứng cạnh: Tuất.

**Art Bible Anchors:**
- §1 nguyên tắc 2 ("mỗi ngày một đẹp thêm" đọc được ở góc 45°): mỗi cấp đổi khối và màu trong ô cố định
- §3: khối mềm như đồ chơi, vát cạnh tròn; công trình và mọi cấp nằm gọn trong ô, không tràn viền
- §6 và danh mục: chuồng tre, mái rạ hoặc ngói; không lồng sắt công nghiệp
- §8 và ADR-0003: công trình 512, 1 vật liệu, LOD 2; lá, tre, rạ dùng alpha-clip, không alpha-blend

**Flags (cần xử lý trước khi chốt):**
- Chi tiết phụ của cấp này (bù nhìn, chòi canh, gàu đan tre, phản tre, ấm tích, bao tải dệt, nong, giần sàng, rau muống thả…) chưa có dòng nguồn riêng ở MB §2/§5; CH-ERA-ACCURACY phải duyệt prompt trước khi sinh ảnh. Không thêm đồ ngoài mô tả.
- Mô hình Tripo (nếu dùng) phải giảm lưới về ngân sách trước khi nhập; hỏi chủ dự án trước mỗi đợt credit Tripo (CLAUDE.md luật 4).
- **[unsourced — stylized]** (D-016, orchestrator 2026-12-05): không có nguồn ảnh cho vật này; cách điệu theo hình khối Bắc Bộ chung. Vẫn phải qua CH-ERA (prompt và ảnh) để loại kiểu Trung, Nhật và lỗi thời đại.

**Generation Prompt:**
`Stylized 3D game asset concept, hand-painted albedo look with baked ambient occlusion, soft rounded toy-like bevelled shapes, chunky readable silhouette, chunky simple details, 'old but warm': lived-in, softly weathered, never dirty or shabby. Warm late-morning sun about 5000K, cool blue-violet shadows, camera at a high three-quarter 45 degree view, ONE object centred on a plain warm cream background (#F3E7C9), soft contact shadow only. An ordinary Red River Delta village in northern Vietnam, mid-1990s (1993-1997). Subject: a small woven-bamboo chicken coop with a thatched roof, a single short step, the coop low on short legs at knee height (no tall stilts) and a bamboo-tube feeder. Level 1 of 3 for a single square village plot, same footprint as the other levels, only the silhouette grows. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no photoreal PBR, no tilt-shift, no text, no UI, no watermark, no logo. ALSO NO: combine harvester, motorised thresher, engine, belt or pulley, rice transplanter, plastic monobloc chairs, Japanese or Chinese garden bridge, pailou or paifang gate, pagoda or temple roof, stone lanterns, terraced fields, stilt houses, and no OTHER house, building, wall, fence or jar besides what the subject lists: the structure stands alone on its own bare square earth plot. ALSO NO: iron wire-mesh cage, European gabled henhouse with nest boxes, red barn, picket fence, stilt house, balcony railing.`

**Status:** Needed

---

## ASSET-027: Chuồng gà lv2

| Field | Value |
|-------|-------|
| Category | 3D, struct (công trình trên ô) |
| Dimensions | LOD0 ≤ 3500 tam giác (ADR-0003 công trình lv2), đã gồm mọi bộ phận con; **nằm gọn trong chân ô**: bao ≤ 0,9 W × 0,9 W (W = cạnh ô, đặt ở spike), cao ≤ 0,7 W *(provisional, chỉnh ở spike)*; pivot ở tâm chân ô, mặt chính hướng +Z (về phía camera mặc định) |
| Format | FBX (GLB chỉ sau ADR-0006) |
| Naming | `struct_chuongga_lv2` (+ `_LOD1`) |
| Texture Res | 512 (Art Bible §8 / ADR-0003: công trình); albedo + AO bake chung, không normal, không metallic |
| Vật liệu | 1 (shader chung, chỉ khác texture) |
| LOD | 2 mức (LOD1 ≈ 35%) |
| Skeleton | không; bộ phận chuyển động là transform con (ADR-0003: không SkinnedMeshRenderer cho công trình) |
| Bộ phận chuyển động / lớp phủ | không có (gà là tài sản `pet_ga` riêng, sinh ra quanh chuồng) |
| Chân ô | cùng chân với lv khác của công trình này; nâng cấp đổi **bóng dáng** (kiểm: tô đen ở 64 px phải đoán ra cấp) |

**Visual Description:**
Chuồng lớn hơn hai ngăn, thang tre dài hơn, ổ rơm, sân nhỏ quây phên tre. NPC phụ trách đứng cạnh: Tuất.

**Art Bible Anchors:**
- §1 nguyên tắc 2 ("mỗi ngày một đẹp thêm" đọc được ở góc 45°): mỗi cấp đổi khối và màu trong ô cố định
- §3: khối mềm như đồ chơi, vát cạnh tròn; công trình và mọi cấp nằm gọn trong ô, không tràn viền
- §6 và danh mục: chuồng tre, mái rạ hoặc ngói; không lồng sắt công nghiệp
- §8 và ADR-0003: công trình 512, 1 vật liệu, LOD 2; lá, tre, rạ dùng alpha-clip, không alpha-blend

**Flags (cần xử lý trước khi chốt):**
- Chi tiết phụ của cấp này (bù nhìn, chòi canh, gàu đan tre, phản tre, ấm tích, bao tải dệt, nong, giần sàng, rau muống thả…) chưa có dòng nguồn riêng ở MB §2/§5; CH-ERA-ACCURACY phải duyệt prompt trước khi sinh ảnh. Không thêm đồ ngoài mô tả.
- **[unsourced — stylized]** (D-016, orchestrator 2026-12-05): không có nguồn ảnh cho vật này; cách điệu theo hình khối Bắc Bộ chung. Vẫn phải qua CH-ERA (prompt và ảnh) để loại kiểu Trung, Nhật và lỗi thời đại.

**Generation Prompt:**
`Stylized 3D game asset concept, hand-painted albedo look with baked ambient occlusion, soft rounded toy-like bevelled shapes, chunky readable silhouette, chunky simple details, 'old but warm': lived-in, softly weathered, never dirty or shabby. Warm late-morning sun about 5000K, cool blue-violet shadows, camera at a high three-quarter 45 degree view, ONE object centred on a plain warm cream background (#F3E7C9), soft contact shadow only. An ordinary Red River Delta village in northern Vietnam, mid-1990s (1993-1997). Subject: a larger two-compartment bamboo coop standing almost on the ground (legs under 30 cm), closed woven phen walls, one small hen door with a short ramp, no balcony, no railing, no veranda, straw nests and a small yard fenced with woven bamboo panels only. Level 2 of 3 for a single square village plot, same footprint as the other levels, only the silhouette grows. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no photoreal PBR, no tilt-shift, no text, no UI, no watermark, no logo. ALSO NO: combine harvester, motorised thresher, engine, belt or pulley, rice transplanter, plastic monobloc chairs, Japanese or Chinese garden bridge, pailou or paifang gate, pagoda or temple roof, stone lanterns, terraced fields, stilt houses, and no OTHER house, building, wall, fence or jar besides what the subject lists: the structure stands alone on its own bare square earth plot. ALSO NO: iron wire-mesh cage, European gabled henhouse with nest boxes, red barn, picket fence, stilt house, balcony railing.`

**Status:** Needed

---

## ASSET-028: Chuồng gà lv3

| Field | Value |
|-------|-------|
| Category | 3D, struct (công trình trên ô) |
| Dimensions | LOD0 ≤ 5000 tam giác (ADR-0003 công trình lv3), đã gồm mọi bộ phận con; **nằm gọn trong chân ô**: bao ≤ 0,9 W × 0,9 W (W = cạnh ô, đặt ở spike), cao ≤ 0,9 W *(provisional, chỉnh ở spike)*; pivot ở tâm chân ô, mặt chính hướng +Z (về phía camera mặc định) |
| Format | FBX (GLB chỉ sau ADR-0006) |
| Naming | `struct_chuongga_lv3` (+ `_LOD1`) |
| Texture Res | 512 (Art Bible §8 / ADR-0003: công trình); albedo + AO bake chung, không normal, không metallic |
| Vật liệu | 1 (shader chung, chỉ khác texture) |
| LOD | 2 mức (LOD1 ≈ 35%) |
| Skeleton | không; bộ phận chuyển động là transform con (ADR-0003: không SkinnedMeshRenderer cho công trình) |
| Bộ phận chuyển động / lớp phủ | không có (gà là tài sản `pet_ga` riêng, sinh ra quanh chuồng) |
| Chân ô | cùng chân với lv khác của công trình này; nâng cấp đổi **bóng dáng** (kiểm: tô đen ở 64 px phải đoán ra cấp) |

**Visual Description:**
Chuồng mái ngói thấp trên chân gạch, sân quây phên tre rộng, giàn đậu cao cho gà (nâng bóng dáng có mái ngói). NPC phụ trách đứng cạnh: Tuất.

**Art Bible Anchors:**
- §1 nguyên tắc 2 ("mỗi ngày một đẹp thêm" đọc được ở góc 45°): mỗi cấp đổi khối và màu trong ô cố định
- §3: khối mềm như đồ chơi, vát cạnh tròn; công trình và mọi cấp nằm gọn trong ô, không tràn viền
- §6 và danh mục: chuồng tre, mái rạ hoặc ngói; không lồng sắt công nghiệp
- §8 và ADR-0003: công trình 512, 1 vật liệu, LOD 2; lá, tre, rạ dùng alpha-clip, không alpha-blend

**Flags (cần xử lý trước khi chốt):**
- Chi tiết phụ của cấp này (bù nhìn, chòi canh, gàu đan tre, phản tre, ấm tích, bao tải dệt, nong, giần sàng, rau muống thả…) chưa có dòng nguồn riêng ở MB §2/§5; CH-ERA-ACCURACY phải duyệt prompt trước khi sinh ảnh. Không thêm đồ ngoài mô tả.
- **[unsourced — stylized]** (D-016, orchestrator 2026-12-05): không có nguồn ảnh cho vật này; cách điệu theo hình khối Bắc Bộ chung. Vẫn phải qua CH-ERA (prompt và ảnh) để loại kiểu Trung, Nhật và lỗi thời đại.

**Generation Prompt:**
`Stylized 3D game asset concept, hand-painted albedo look with baked ambient occlusion, soft rounded toy-like bevelled shapes, chunky readable silhouette, chunky simple details, 'old but warm': lived-in, softly weathered, never dirty or shabby. Warm late-morning sun about 5000K, cool blue-violet shadows, camera at a high three-quarter 45 degree view, ONE object centred on a plain warm cream background (#F3E7C9), soft contact shadow only. An ordinary Red River Delta village in northern Vietnam, mid-1990s (1993-1997). Subject: a low clay-tile roofed coop (low pitch, straight ridge, no ridge ornaments, no upturned eaves) on a brick base with a wide bamboo-fenced yard and a high bamboo roost. Level 3 of 3 for a single square village plot, same footprint as the other levels, only the silhouette grows. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no photoreal PBR, no tilt-shift, no text, no UI, no watermark, no logo. ALSO NO: combine harvester, motorised thresher, engine, belt or pulley, rice transplanter, plastic monobloc chairs, Japanese or Chinese garden bridge, pailou or paifang gate, pagoda or temple roof, stone lanterns, terraced fields, stilt houses, and no OTHER house, building, wall, fence or jar besides what the subject lists: the structure stands alone on its own bare square earth plot. ALSO NO: iron wire-mesh cage, European gabled henhouse with nest boxes, red barn, picket fence, stilt house, balcony railing.`

**Status:** Needed

---

## ASSET-029: Ao cá lv1

| Field | Value |
|-------|-------|
| Category | 3D, struct (công trình trên ô) |
| Dimensions | LOD0 ≤ 2500 tam giác (ADR-0003 công trình lv1), đã gồm mọi bộ phận con; **nằm gọn trong chân ô**: bao ≤ 0,9 W × 0,9 W (W = cạnh ô, đặt ở spike), cao ≤ 0,5 W *(provisional, chỉnh ở spike)*; pivot ở tâm chân ô, mặt chính hướng +Z (về phía camera mặc định) |
| Format | FBX (GLB chỉ sau ADR-0006) |
| Naming | `struct_aoca_lv1` (+ `_LOD1`) |
| Texture Res | 512 (Art Bible §8 / ADR-0003: công trình); albedo + AO bake chung, không normal, không metallic |
| Vật liệu | 1 (shader chung, chỉ khác texture) |
| LOD | 2 mức (LOD1 ≈ 35%) |
| Skeleton | không; bộ phận chuyển động là transform con (ADR-0003: không SkinnedMeshRenderer cho công trình) |
| Bộ phận chuyển động / lớp phủ | `water` (mặt nước cuộn UV; mặt nước là mesh đục phẳng tô màu, không alpha-blend) |
| Chân ô | cùng chân với lv khác của công trình này; nâng cấp đổi **bóng dáng** (kiểm: tô đen ở 64 px phải đoán ra cấp) |

**Visual Description:**
Ao vuông nhỏ bờ đất, vài bậc gạch xuống nước, một đám bèo, nước xanh đục. NPC phụ trách đứng cạnh: Tuất.

**Art Bible Anchors:**
- §1 nguyên tắc 2 ("mỗi ngày một đẹp thêm" đọc được ở góc 45°): mỗi cấp đổi khối và màu trong ô cố định
- §3: khối mềm như đồ chơi, vát cạnh tròn; công trình và mọi cấp nằm gọn trong ô, không tràn viền
- §6 và danh mục: ao trước nhà, bờ gạch hoặc đất; không bể xi măng
- §8 và ADR-0003: công trình 512, 1 vật liệu, LOD 2; lá, tre, rạ dùng alpha-clip, không alpha-blend

**Flags (cần xử lý trước khi chốt):**
- Mặt nước và sen: không có dòng nguồn riêng ở MB (art bible §6 nhắc "ao sen"). Chấp nhận.
- Chi tiết phụ của cấp này (bù nhìn, chòi canh, gàu đan tre, phản tre, ấm tích, bao tải dệt, nong, giần sàng, rau muống thả…) chưa có dòng nguồn riêng ở MB §2/§5; CH-ERA-ACCURACY phải duyệt prompt trước khi sinh ảnh. Không thêm đồ ngoài mô tả.
- Mô hình Tripo (nếu dùng) phải giảm lưới về ngân sách trước khi nhập; hỏi chủ dự án trước mỗi đợt credit Tripo (CLAUDE.md luật 4).
- **[unsourced — stylized]** (D-016, orchestrator 2026-12-05): không có nguồn ảnh cho vật này; cách điệu theo hình khối Bắc Bộ chung. Vẫn phải qua CH-ERA (prompt và ảnh) để loại kiểu Trung, Nhật và lỗi thời đại.

**Generation Prompt:**
`Stylized 3D game asset concept, hand-painted albedo look with baked ambient occlusion, soft rounded toy-like bevelled shapes, chunky readable silhouette, chunky simple details, 'old but warm': lived-in, softly weathered, never dirty or shabby. Warm late-morning sun about 5000K, cool blue-violet shadows, camera at a high three-quarter 45 degree view, ONE object centred on a plain warm cream background (#F3E7C9), soft contact shadow only. An ordinary Red River Delta village in northern Vietnam, mid-1990s (1993-1997). Subject: a small square village fish pond with earthen banks, a few brick steps down to murky green water and a patch of duckweed. Level 1 of 3 for a single square village plot, same footprint as the other levels, only the silhouette grows. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no photoreal PBR, no tilt-shift, no text, no UI, no watermark, no logo. ALSO NO: combine harvester, motorised thresher, engine, belt or pulley, rice transplanter, plastic monobloc chairs, Japanese or Chinese garden bridge, pailou or paifang gate, pagoda or temple roof, stone lanterns, terraced fields, stilt houses, and no OTHER house, building, wall, fence or jar besides what the subject lists: the structure stands alone on its own bare square earth plot. ALSO NO: orange or gold fish; plain grey-brown pond fish only if any.`

**Status:** Needed

---

## ASSET-030: Ao cá lv2

| Field | Value |
|-------|-------|
| Category | 3D, struct (công trình trên ô) |
| Dimensions | LOD0 ≤ 3500 tam giác (ADR-0003 công trình lv2), đã gồm mọi bộ phận con; **nằm gọn trong chân ô**: bao ≤ 0,9 W × 0,9 W (W = cạnh ô, đặt ở spike), cao ≤ 0,7 W *(provisional, chỉnh ở spike)*; pivot ở tâm chân ô, mặt chính hướng +Z (về phía camera mặc định) |
| Format | FBX (GLB chỉ sau ADR-0006) |
| Naming | `struct_aoca_lv2` (+ `_LOD1`) |
| Texture Res | 512 (Art Bible §8 / ADR-0003: công trình); albedo + AO bake chung, không normal, không metallic |
| Vật liệu | 1 (shader chung, chỉ khác texture) |
| LOD | 2 mức (LOD1 ≈ 35%) |
| Skeleton | không; bộ phận chuyển động là transform con (ADR-0003: không SkinnedMeshRenderer cho công trình) |
| Bộ phận chuyển động / lớp phủ | `water` (mặt nước cuộn UV; mặt nước là mesh đục phẳng tô màu, không alpha-blend) |
| Chân ô | cùng chân với lv khác của công trình này; nâng cấp đổi **bóng dáng** (kiểm: tô đen ở 64 px phải đoán ra cấp) |

**Visual Description:**
Bờ ao lát gạch, cầu ao bằng ván tre và gạch, cây chuối con ở bờ, bèo và rong. NPC phụ trách đứng cạnh: Tuất.

**Art Bible Anchors:**
- §1 nguyên tắc 2 ("mỗi ngày một đẹp thêm" đọc được ở góc 45°): mỗi cấp đổi khối và màu trong ô cố định
- §3: khối mềm như đồ chơi, vát cạnh tròn; công trình và mọi cấp nằm gọn trong ô, không tràn viền
- §6 và danh mục: ao trước nhà, bờ gạch hoặc đất; không bể xi măng
- §8 và ADR-0003: công trình 512, 1 vật liệu, LOD 2; lá, tre, rạ dùng alpha-clip, không alpha-blend

**Flags (cần xử lý trước khi chốt):**
- Chi tiết phụ của cấp này (bù nhìn, chòi canh, gàu đan tre, phản tre, ấm tích, bao tải dệt, nong, giần sàng, rau muống thả…) chưa có dòng nguồn riêng ở MB §2/§5; CH-ERA-ACCURACY phải duyệt prompt trước khi sinh ảnh. Không thêm đồ ngoài mô tả.
- **[unsourced — stylized]** (D-016, orchestrator 2026-12-05): không có nguồn ảnh cho vật này; cách điệu theo hình khối Bắc Bộ chung. Vẫn phải qua CH-ERA (prompt và ảnh) để loại kiểu Trung, Nhật và lỗi thời đại.

**Generation Prompt:**
`Stylized 3D game asset concept, hand-painted albedo look with baked ambient occlusion, soft rounded toy-like bevelled shapes, chunky readable silhouette, chunky simple details, 'old but warm': lived-in, softly weathered, never dirty or shabby. Warm late-morning sun about 5000K, cool blue-violet shadows, camera at a high three-quarter 45 degree view, ONE object centred on a plain warm cream background (#F3E7C9), soft contact shadow only. An ordinary Red River Delta village in northern Vietnam, mid-1990s (1993-1997). Subject: a pond with brick-paved banks, a short pond landing (cau ao) of a few brick steps and one flat bamboo plank, no railing, no arch, no pier, a small banana plant on the bank, duckweed. Level 2 of 3 for a single square village plot, same footprint as the other levels, only the silhouette grows. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no photoreal PBR, no tilt-shift, no text, no UI, no watermark, no logo. ALSO NO: combine harvester, motorised thresher, engine, belt or pulley, rice transplanter, plastic monobloc chairs, Japanese or Chinese garden bridge, pailou or paifang gate, pagoda or temple roof, stone lanterns, terraced fields, stilt houses, and no OTHER house, building, wall, fence or jar besides what the subject lists: the structure stands alone on its own bare square earth plot. ALSO NO: rock garden, pavilion, ornamental rocks, stone or arched bridge.`

**Status:** Needed

---

## ASSET-031: Ao cá lv3

| Field | Value |
|-------|-------|
| Category | 3D, struct (công trình trên ô) |
| Dimensions | LOD0 ≤ 5000 tam giác (ADR-0003 công trình lv3), đã gồm mọi bộ phận con; **nằm gọn trong chân ô**: bao ≤ 0,9 W × 0,9 W (W = cạnh ô, đặt ở spike), cao ≤ 0,9 W *(provisional, chỉnh ở spike)*; pivot ở tâm chân ô, mặt chính hướng +Z (về phía camera mặc định) |
| Format | FBX (GLB chỉ sau ADR-0006) |
| Naming | `struct_aoca_lv3` (+ `_LOD1`) |
| Texture Res | 512 (Art Bible §8 / ADR-0003: công trình); albedo + AO bake chung, không normal, không metallic |
| Vật liệu | 1 (shader chung, chỉ khác texture) |
| LOD | 2 mức (LOD1 ≈ 35%) |
| Skeleton | không; bộ phận chuyển động là transform con (ADR-0003: không SkinnedMeshRenderer cho công trình) |
| Bộ phận chuyển động / lớp phủ | `water` (mặt nước cuộn UV; mặt nước là mesh đục phẳng tô màu, không alpha-blend) |
| Chân ô | cùng chân với lv khác của công trình này; nâng cấp đổi **bóng dáng** (kiểm: tô đen ở 64 px phải đoán ra cấp) |

**Visual Description:**
Ao sen: bờ gạch có bậc đá, cầu ao, vài lá sen và hoa sen hồng, cần câu tre gác bờ, rau muống thả mặt nước ven ao (nâng bóng dáng có sen cao). NPC phụ trách đứng cạnh: Tuất.

**Art Bible Anchors:**
- §1 nguyên tắc 2 ("mỗi ngày một đẹp thêm" đọc được ở góc 45°): mỗi cấp đổi khối và màu trong ô cố định
- §3: khối mềm như đồ chơi, vát cạnh tròn; công trình và mọi cấp nằm gọn trong ô, không tràn viền
- §6 và danh mục: ao trước nhà, bờ gạch hoặc đất; không bể xi măng
- §8 và ADR-0003: công trình 512, 1 vật liệu, LOD 2; lá, tre, rạ dùng alpha-clip, không alpha-blend

**Flags (cần xử lý trước khi chốt):**
- Chi tiết phụ của cấp này (bù nhìn, chòi canh, gàu đan tre, phản tre, ấm tích, bao tải dệt, nong, giần sàng, rau muống thả…) chưa có dòng nguồn riêng ở MB §2/§5; CH-ERA-ACCURACY phải duyệt prompt trước khi sinh ảnh. Không thêm đồ ngoài mô tả.
- **[unsourced — stylized]** (D-016, orchestrator 2026-12-05): không có nguồn ảnh cho vật này; cách điệu theo hình khối Bắc Bộ chung. Vẫn phải qua CH-ERA (prompt và ảnh) để loại kiểu Trung, Nhật và lỗi thời đại.

**Generation Prompt:**
`Stylized 3D game asset concept, hand-painted albedo look with baked ambient occlusion, soft rounded toy-like bevelled shapes, chunky readable silhouette, chunky simple details, 'old but warm': lived-in, softly weathered, never dirty or shabby. Warm late-morning sun about 5000K, cool blue-violet shadows, camera at a high three-quarter 45 degree view, ONE object centred on a plain warm cream background (#F3E7C9), soft contact shadow only. An ordinary Red River Delta village in northern Vietnam, mid-1990s (1993-1997). Subject: a lotus pond dug into the ground with sloping grassy earth banks and only a small brick-and-stone landing of a few steps at one side and grey-blue stone steps, a short pond landing of a few steps and one flat bamboo plank (no railing, no arch, no pier), a few lotus leaves and pink lotus flowers, a bamboo fishing rod resting on the bank, water spinach floating on the water along the edge. Level 3 of 3 for a single square village plot, same footprint as the other levels, only the silhouette grows. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no photoreal PBR, no tilt-shift, no text, no UI, no watermark, no logo. ALSO NO: combine harvester, motorised thresher, engine, belt or pulley, rice transplanter, plastic monobloc chairs, Japanese or Chinese garden bridge, pailou or paifang gate, pagoda or temple roof, stone lanterns, terraced fields, stilt houses, and no OTHER house, building, wall, fence or jar besides what the subject lists: the structure stands alone on its own bare square earth plot. ALSO NO: rock garden, pavilion, ornamental rocks, stone or arched bridge, pagoda, raised rectangular brick tank.`

**Status:** Needed

---

