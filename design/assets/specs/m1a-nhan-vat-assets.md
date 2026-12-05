# Asset Specs: Nhân vật: người chơi chibi, NPC Sửu, Thân, Hợi, Tuất, vật nuôi (gà, cá)

> **Source**: design/narrative/story-bible.md §1, §3; design/gdd/danh-muc-cong-trinh.md (supervisor, quy tắc 7–8); design/art/art-bible.md §3, §5; production/decisions.md D-014
> **Art Bible**: design/art/art-bible.md (Draft; AD-ART-BIBLE CONCERNS accepted) · **Material Bible**: design/material/material-bible.md (CH-ERA: self-checked, chưa phải APPROVE) · **Ngân sách**: docs/architecture/adr-0003-ngan-sach-hieu-nang-mobile.md (Accepted, 60 fps, D-012)
> **Generated**: 2026-12-05 · **Review mode**: solo (`workflow: minimal`)
> **art-director and technical-artist skipped — Solo mode: specs derived in this session from the art bible, material bible and ADR-0003; technical constraints not validated by an agent.** Mọi số tam giác, texture, vật liệu, xương, LOD lấy từ bảng tài sản của ADR-0003 (nhãn *G* = guessed, chờ spike giữa M1a). Không tạo kích thước texture mới ngoài 1024/512/256 (art bible §8).
> **CH-ERA-ACCURACY: not run** — chưa chạy cổng `cultural-historian` cho các prompt này. **Phải chạy trước khi dùng bất kỳ prompt nào để sinh ảnh hàng loạt hoặc trả phí** (roadmap M1a: mỗi ảnh qua CH-ERA-ACCURACY). Mục `[unsourced]` của MB được gắn cờ ngay trong từng tài sản.
> **Status**: 8 assets specced / 0 approved / 0 in production / 0 done
> **Không đã làm ở đây**: không sinh ảnh, không gọi Tripo, không gọi ElevenLabs, không thêm package.

## Quy ước chung của tệp này

**STYLE (đầu mọi prompt ảnh concept):** Stylized 3D game asset concept, hand-painted albedo look with baked ambient occlusion, soft rounded toy-like bevelled shapes, chunky readable silhouette, oversized countable details (roof tiles, bricks), 'old but warm': lived-in, mossy tile edges, uneven lime-wash, never dirty or shabby. Warm late-morning sun about 5000K, cool blue-violet shadows, camera at a high three-quarter 45 degree view, ONE object centred on a plain warm cream background (#F3E7C9), soft contact shadow only. An ordinary Red River Delta village in northern Vietnam, mid-1990s (1993-1997).

**NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no photoreal PBR, no tilt-shift, no text, no UI, no watermark, no logo.**

> Khác với `design/concept/scenes-v2/style.txt` (không dùng nguyên văn): bỏ "clean, no grime" (art bible §1 nguyên tắc 3: "cũ mà ấm"), bỏ "Unity HDRP / Unreal look" và bloom (pipeline là URP, bloom tắt, ADR-0003), bỏ "plush toy-like anthropomorphic animals with soft fur" (cư dân đứng hai chân, mặc áo cánh; vật nuôi bốn chân, không áo; MB §2 `owner`), bỏ tilt-shift (là hậu kỳ của camera, không nằm trong từng tài sản).

## ASSET-032: Nhân vật chibi người chơi: nam (~18 tuổi)

| Field | Value |
|-------|-------|
| Category | 3D, char (có rig và animation) |
| Dimensions | ≤ 4.000 tam giác LOD0, LOD1 ≈ 1.500 (ADR-0003 nhân vật chibi chung); cao ≥ 40 px ở zoom mặc định (art bible §3) |
| Format | FBX có rig; animation clip tách file hoặc cùng file (`_anim`) |
| Naming | `char_nguoichoi_nam` (+ `_LOD1`); clip: `char_nguoichoi_nam_idle`, `char_nguoichoi_nam_walk`, … |
| Texture Res | 512 (Art Bible §8 / ADR-0003), albedo + AO bake, không normal |
| Vật liệu | 1 |
| Xương | ≤ 40; skin ≤ 2 xương/đỉnh |
| LOD | 2 mức |
| Animation cần | idle, walk, run (tuỳ chọn), `wave` (chào, emote), `gat_tay` (chạm thu hoạch), `sit_eat` (bữa cơm ra mắt ở hiên, E0), 3 biểu cảm mặt (vui, ngạc nhiên, ngái ngủ: blendshape hoặc 3 texture mặt) |

**Visual Description:**
Biến thể **nam** (D-014: người chơi chọn nam hoặc nữ, cả hai khoảng 18 tuổi; chung bộ xương và clip với ASSET-058): chibi ấm, đầu to (đầu : thân ≈ 1 : 1,5 theo art bible §3 cho cư dân; người chibi giữ cùng tỉ lệ để cùng thế giới), mắt chấm, miệng đơn giản. Trang phục mặc định: **sơ mi cổ bẻ tay dài xắn tay màu nâu non** (D-016, 2026-12-05; sơ mi 1993–97 `[unsourced]`), cài khuy suốt thân, cổ bẻ, tay xắn tới khuỷu, quần sẫm chàm, dép nhựa, tóc cắt ngắn gọn, không nón. Không áo dài (chỉ ngày hội), không áo bà ba (Nam Bộ), không áo tứ thân khi làm việc (MB §2, §3). Đổi từ áo cánh sang sơ mi theo D-016; nữ giữ áo cánh chàm nhạt (nón lá là đồ thay, cửa hàng). Cao ≥ 40 px ở zoom mặc định. Khác nhau giữa người chơi ở giới, bảng tên (hệ thống riêng), quần áo, phụ kiện: **mesh áo/đầu/phụ kiện tách khớp** để hoán đổi ở M3 (Tủ đồ), nhưng M1a chỉ làm bộ mặc định.

**Art Bible Anchors:**
- §5: nhân vật người chơi là người, chibi, một thiết kế chung (`owner`); áo cánh, quần sẫm, dép nhựa
- §5 LOD: zoom mặc định chỉ cần bóng dáng, nét đầu, mảng màu áo; không hoa văn vải nhỏ
- §5 màu áo: nâu non, trắng ngà, chàm sẫm, xanh cốm nhạt; mặc định người chơi = nâu non (nam) / chàm nhạt (nữ); không trùng đỏ gạch, vàng thóc, nâu gỗ của thẻ tên
- §8 và ADR-0003: nhân vật 512, LOD 2, xương ≤ 35–40

**Flags (cần xử lý trước khi chốt):**
- Áo nâu non của nam cùng tông áo Sửu (ASSET-033) và gần nâu gỗ thẻ tên (art bible §5 cấm trùng): người chơi phải nổi nhờ bóng dáng (người, không sừng, không nón) và quần chàm; kiểm trên ảnh. Màu áo mặc định là cách điệu: ảnh tham khảo chỉ cho thấy áo làm đồng tối màu tay dài.
- **D-014:** người chơi chọn nam hoặc nữ, ~18 tuổi; cần ảnh concept để chủ dự án duyệt nét mặt và tóc. **Chi phí ngân sách (ADR-0003):** hai mesh, mỗi mesh ≤ 4k tam giác, 512, ≤ 40 xương, **chung một skeleton và bộ clip** (retarget); M1 chỉ một người chơi hiện nên không thêm SetPass; M2 (≤ 8 người) có thể thêm 1 vật liệu/SetPass cho biến thể thứ hai: nằm trong trần 80 (G), kiểm ở spike giữa M1a.
- MB §2 Trang phục: áo cánh `[unsourced]`; dép Tiền Phong có nguồn. Trẻ con áo phông quần soóc chân đất cũng `[unsourced]`: không dùng cho bản mặc định.
- CH-ERA-ACCURACY (ASSET-032–036): áo cánh làm mặc định cho cả 5 là lựa chọn cách điệu của art bible §3, MB §2 ghi `[unsourced]`; năm 1993–97 nhiều đàn ông và người trẻ mặc sơ mi, áo phông. **Đã quyết (D-014):** Sửu và Hợi giữ áo cánh; Thân và Tuất mặc sơ mi cộc tay (cổ bẻ, khuy thường). Sơ mi 1993–97 vẫn `[unsourced]` ở MB. Cắt may áo cánh (cổ tròn, xẻ ngực, khuy vải) đã tả trong prompt; không cổ đứng, không khuy cài kiểu Tàu.
- CH-ERA lần 2 (F6, ASSET-032, 058): ảnh tham khảo duy nhất (`refs_open/ref_10`) cho thấy áo cánh làm đồng màu **tối**, tay dài; áo trắng ngà của người trẻ là lựa chọn của art bible, không có nguồn. Prompt đã thêm "long sleeves, untucked hem"; **ĐÃ QUYẾT (orchestrator 2026-12-05): nam áo nâu non, nữ áo chàm nhạt theo ảnh tham khảo; cần chạy lại CH-ERA cho spec này.**
- Biểu cảm: bảng tên và quần áo là hệ thống khác; không bake vào mesh mặc định.

**Generation Prompt:**
`Stylized 3D game asset concept, hand-painted albedo look with baked ambient occlusion, soft rounded toy-like bevelled shapes, chunky readable silhouette, simple readable clothing shapes, 'old but warm': lived-in, softly worn clothing, never dirty or shabby. Warm late-morning sun about 5000K, cool blue-violet shadows, camera at a high three-quarter 45 degree view, ONE object centred on a plain warm cream background (#F3E7C9), soft contact shadow only. An ordinary Red River Delta village in northern Vietnam, mid-1990s (1993-1997). Subject (full-body, front three-quarter turnaround feel, neutral A-pose-ish stance): a cute chibi young Vietnamese village man of about eighteen (human, not an animal), short tidy hair, big head, dot eyes, simple smile, a plain long-sleeve cotton shirt with a turned-down collar and a full front button placket, sleeves rolled up to the elbows, in warm tan-brown (a light yellowish earth brown, clearly lighter than a buffalo coat), hem loosely untucked, dark indigo trousers, plain flat plastic sandals with a simple horizontal strap in a dull muted colour, not fashion sandals, bare head, neutral standing pose with slightly oversized hands. Keep the clothing colour as the only clean flat patch on the body. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no photoreal PBR, no tilt-shift, no text, no UI, no watermark, no logo. ALSO NO: mandarin collar, frog buttons, ao tu than or khan mo qua worn for work, branded sneakers, Crocs, reflective vest, kimono, qipao. ALSO NO: t-shirt, jeans, necktie, suit jacket, mandarin collar, frog buttons, fur, animal ears. ALSO NO: plaid or checked pattern, denim shirt, chest flap pockets, epaulettes, polo, hoodie.`

**Status:** Needed

---

## ASSET-033: Sửu (trâu), cư dân

| Field | Value |
|-------|-------|
| Category | 3D, npc (có rig và animation) |
| Dimensions | ≤ 3.500 tam giác LOD0 (ADR-0003 NPC con giáp); cao ≥ 40 px ở zoom mặc định (art bible §3) |
| Format | FBX có rig; animation clip tách file hoặc cùng file (`_anim`) |
| Naming | `npc_suu` (+ `_LOD1`); clip: `npc_suu_idle`, `npc_suu_walk`, … |
| Texture Res | 512 (Art Bible §8 / ADR-0003), albedo + AO bake, không normal |
| Vật liệu | 1 |
| Xương | ≤ 35; skin ≤ 2 xương/đỉnh |
| LOD | 2 mức |
| Animation cần | idle, walk, `gat_lua` (gặt bằng liềm, vòng lặp, đọc được khi tô đen bóng dáng), `day_gat` (dạy người mới gặt, E0), `greet_wave`, `cheer` |

**Visual Description:**
Nông dân trâu, chậm chắc. **Đứng hai chân, mặc áo cánh nâu non, quần sẫm, đội nón lá** (Lá nón trắng ngà, 16 vòng tre; MB §5). Sừng lưỡi liềm rộng ra hai bên (nét đầu riêng của Sửu, art bible §3), thân quả lê, đầu to. Không bò, không bốn chân. Đứng ở bờ ruộng, tay cầm liềm.

**Art Bible Anchors:**
- §3 Cư dân con giáp: khối quả lê, đầu to, hai chân, áo cánh, quần sẫm; nét đầu riêng
- §5 LOD: zoom mặc định chỉ cần bóng dáng, nét đầu, mảng màu áo; không hoa văn vải nhỏ
- §5 màu áo: nâu non, trắng ngà, chàm sẫm, xanh cốm nhạt; mặc định người chơi = nâu non (nam) / chàm nhạt (nữ); không trùng đỏ gạch, vàng thóc, nâu gỗ của thẻ tên
- §8 và ADR-0003: nhân vật 512, LOD 2, xương ≤ 35–40

**Flags (cần xử lý trước khi chốt):**
- **Sửa ảnh `design/concept/scenes-v2/upgraded.png` (Sửu đi hai chân, mặc áo)** là hạng mục riêng của checklist M1a, chưa làm ở đây.
- Phân biệt với trâu cày vật nuôi (khác ba điểm: ngang/dọc, áo, nón; art bible §3). Trâu cày là tài sản sau, không ở M1a.

**Generation Prompt:**
`Stylized 3D game asset concept, hand-painted albedo look with baked ambient occlusion, soft rounded toy-like bevelled shapes, chunky readable silhouette, simple readable clothing shapes, 'old but warm': lived-in, softly worn clothing, never dirty or shabby. Warm late-morning sun about 5000K, cool blue-violet shadows, camera at a high three-quarter 45 degree view, ONE object centred on a plain warm cream background (#F3E7C9), soft contact shadow only. An ordinary Red River Delta village in northern Vietnam, mid-1990s (1993-1997). Subject (full-body, front three-quarter turnaround feel, neutral A-pose-ish stance): an anthropomorphic water buffalo villager standing upright on two legs, wearing a brown loose cotton shirt with a round collar and plain buttons, dark trousers and a white conical palm-leaf hat, wide crescent horns, pear-shaped body, large head, holding a sickle, calm slow expression. Residents stand on two legs and always wear a shirt; no fur-plush toy look. Keep the clothing colour as the only clean flat patch on the body. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no photoreal PBR, no tilt-shift, no text, no UI, no watermark, no logo. ALSO NO: mandarin collar, frog buttons, ao tu than or khan mo qua worn for work, branded sneakers, Crocs, reflective vest, kimono, qipao.`

**Status:** Needed

---

## ASSET-034: Thân (khỉ), cư dân

| Field | Value |
|-------|-------|
| Category | 3D, npc (có rig và animation) |
| Dimensions | ≤ 3.500 tam giác LOD0 (ADR-0003 NPC con giáp); cao ≥ 40 px ở zoom mặc định (art bible §3) |
| Format | FBX có rig; animation clip tách file hoặc cùng file (`_anim`) |
| Naming | `npc_than` (+ `_LOD1`); clip: `npc_than_idle`, `npc_than_walk`, … |
| Texture Res | 512 (Art Bible §8 / ADR-0003), albedo + AO bake, không normal |
| Vật liệu | 1 |
| Xương | ≤ 35; skin ≤ 2 xương/đỉnh |
| LOD | 2 mức |
| Animation cần | idle, walk, `sua_may` (sửa máy, vòng lặp), `thao_lap` (tháo ra lắp vào một lần cho vui, E0), `greet_wave`, `cheer` |

**Visual Description:**
Thợ sửa đài, máy tuốt, ăng-ten; lém lỉnh, tự tin quá. **Hai chân, sơ mi cộc tay xanh cốm nhạt (hơi sờn, cổ bẻ, khuy thường; D-014), quần sẫm**, dép nhựa, túi vải đựng tua vít bên hông, đuôi cuộn ra sau. Tai tròn lớn, mặt bầu lộ ra (nét đầu riêng). Mang theo cái khăn vắt vai, tua vít trong tay.

**Art Bible Anchors:**
- §3 Cư dân con giáp: khối quả lê, đầu to, hai chân, áo cánh, quần sẫm; nét đầu riêng
- §5 LOD: zoom mặc định chỉ cần bóng dáng, nét đầu, mảng màu áo; không hoa văn vải nhỏ
- §5 màu áo: nâu non, trắng ngà, chàm sẫm, xanh cốm nhạt; mặc định người chơi = nâu non (nam) / chàm nhạt (nữ); không trùng đỏ gạch, vàng thóc, nâu gỗ của thẻ tên
- §8 và ADR-0003: nhân vật 512, LOD 2, xương ≤ 35–40

**Flags (cần xử lý trước khi chốt):**
- Không vẽ vôn kế, TV màu, đài bán dẫn đời sau trong tay; chỉ dụng cụ cầm tay đơn giản (MB §2 Điện, TV).
- **[unsourced — stylized]** (D-016, orchestrator 2026-12-05): không có nguồn ảnh cho vật này; cách điệu theo hình khối Bắc Bộ chung. Vẫn phải qua CH-ERA (prompt và ảnh) để loại kiểu Trung, Nhật và lỗi thời đại.

**Generation Prompt:**
`Stylized 3D game asset concept, hand-painted albedo look with baked ambient occlusion, soft rounded toy-like bevelled shapes, chunky readable silhouette, simple readable clothing shapes, 'old but warm': lived-in, softly worn clothing, never dirty or shabby. Warm late-morning sun about 5000K, cool blue-violet shadows, camera at a high three-quarter 45 degree view, ONE object centred on a plain warm cream background (#F3E7C9), soft contact shadow only. An ordinary Red River Delta village in northern Vietnam, mid-1990s (1993-1997). Subject (full-body, front three-quarter turnaround feel, neutral A-pose-ish stance): an anthropomorphic monkey villager standing upright on two legs, pale young-rice green plain short-sleeve cotton shirt with a turned-down collar and plain buttons down the full front, slightly worn, dark trousers, plastic sandals, a cloth tool pouch at the hip, curled tail, large round ears, holding a screwdriver, cheeky confident grin. Residents stand on two legs and always wear a shirt; no fur-plush toy look. Keep the clothing colour as the only clean flat patch on the body. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no photoreal PBR, no tilt-shift, no text, no UI, no watermark, no logo. ALSO NO: mandarin collar, frog buttons, ao tu than or khan mo qua worn for work, branded sneakers, Crocs, reflective vest, kimono, qipao. ALSO NO: polo, Hawaiian or aloha print, checked pattern, necktie.`

**Status:** Needed

---

## ASSET-035: Hợi (lợn), cư dân

| Field | Value |
|-------|-------|
| Category | 3D, npc (có rig và animation) |
| Dimensions | ≤ 3.500 tam giác LOD0 (ADR-0003 NPC con giáp); cao ≥ 40 px ở zoom mặc định (art bible §3) |
| Format | FBX có rig; animation clip tách file hoặc cùng file (`_anim`) |
| Naming | `npc_hoi` (+ `_LOD1`); clip: `npc_hoi_idle`, `npc_hoi_walk`, … |
| Texture Res | 512 (Art Bible §8 / ADR-0003), albedo + AO bake, không normal |
| Vật liệu | 1 |
| Xương | ≤ 35; skin ≤ 2 xương/đỉnh |
| LOD | 2 mức |
| Animation cần | idle, walk, `bung_mam` (bê mâm cỗ, E0 "bữa cơm ra mắt"), `tia_rau` (tỉa rau, vòng lặp), `greet_wave`, `cheer` |

**Visual Description:**
Đầu bếp nấu cỗ, giữ vườn rau; hồn hậu, giục ăn. **Hai chân, áo cánh chàm sẫm, tạp dề trắng ngà, quần sẫm**; mũi hồng to, tai cụp (nét đầu riêng), đầu to. Cầm mâm đồng hoặc rổ rau. Không phải lợn vật nuôi (lợn vật nuôi là tài sản sau).

**Art Bible Anchors:**
- §3 Cư dân con giáp: khối quả lê, đầu to, hai chân, áo cánh, quần sẫm; nét đầu riêng
- §5 LOD: zoom mặc định chỉ cần bóng dáng, nét đầu, mảng màu áo; không hoa văn vải nhỏ
- §5 màu áo: nâu non, trắng ngà, chàm sẫm, xanh cốm nhạt; mặc định người chơi = nâu non (nam) / chàm nhạt (nữ); không trùng đỏ gạch, vàng thóc, nâu gỗ của thẻ tên
- §8 và ADR-0003: nhân vật 512, LOD 2, xương ≤ 35–40

**Flags (cần xử lý trước khi chốt):**
- Mâm đồng, nồi gang có nguồn ở MB §2 Đồ vật (VnExpress). OK.

**Generation Prompt:**
`Stylized 3D game asset concept, hand-painted albedo look with baked ambient occlusion, soft rounded toy-like bevelled shapes, chunky readable silhouette, simple readable clothing shapes, 'old but warm': lived-in, softly worn clothing, never dirty or shabby. Warm late-morning sun about 5000K, cool blue-violet shadows, camera at a high three-quarter 45 degree view, ONE object centred on a plain warm cream background (#F3E7C9), soft contact shadow only. An ordinary Red River Delta village in northern Vietnam, mid-1990s (1993-1997). Subject (full-body, front three-quarter turnaround feel, neutral A-pose-ish stance): an anthropomorphic pig villager standing upright on two legs, dark indigo loose cotton shirt with a round collar, off-white apron, dark trousers, large pink snout, floppy ears, big head, carrying a round brass tray, kind welcoming smile. Residents stand on two legs and always wear a shirt; no fur-plush toy look. Keep the clothing colour as the only clean flat patch on the body. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no photoreal PBR, no tilt-shift, no text, no UI, no watermark, no logo. ALSO NO: mandarin collar, frog buttons, ao tu than or khan mo qua worn for work, branded sneakers, Crocs, reflective vest, kimono, qipao.`

**Status:** Needed

---

## ASSET-036: Tuất (chó), cư dân

| Field | Value |
|-------|-------|
| Category | 3D, npc (có rig và animation) |
| Dimensions | ≤ 3.500 tam giác LOD0 (ADR-0003 NPC con giáp); cao ≥ 40 px ở zoom mặc định (art bible §3) |
| Format | FBX có rig; animation clip tách file hoặc cùng file (`_anim`) |
| Naming | `npc_tuat` (+ `_LOD1`); clip: `npc_tuat_idle`, `npc_tuat_walk`, … |
| Texture Res | 512 (Art Bible §8 / ADR-0003), albedo + AO bake, không normal |
| Vật liệu | 1 |
| Xương | ≤ 35; skin ≤ 2 xương/đỉnh |
| LOD | 2 mức |
| Animation cần | idle, walk, `canh_gac` (đứng canh, nghiêng đầu, vòng lặp), `sua` (sủa theo nhịp, E3), `greet_wave`, `cheer` |

**Visual Description:**
Bảo vệ kho thóc hợp tác xã, tuần đêm; cảnh giác rồi mừng rỡ. **Hai chân, sơ mi cộc tay nâu non (cổ bẻ, khuy thường; D-014), quần sẫm**, dép nhựa; tai cụp, đuôi vẫy, đầu to; xách đèn bão (MB §2 Đồ vật). Không đội mũ cối ở bản đầu (mũ cối `[unsourced]`).

**Art Bible Anchors:**
- §3 Cư dân con giáp: khối quả lê, đầu to, hai chân, áo cánh, quần sẫm; nét đầu riêng
- §5 LOD: zoom mặc định chỉ cần bóng dáng, nét đầu, mảng màu áo; không hoa văn vải nhỏ
- §5 màu áo: nâu non, trắng ngà, chàm sẫm, xanh cốm nhạt; mặc định người chơi = nâu non (nam) / chàm nhạt (nữ); không trùng đỏ gạch, vàng thóc, nâu gỗ của thẻ tên
- §8 và ADR-0003: nhân vật 512, LOD 2, xương ≤ 35–40

**Flags (cần xử lý trước khi chốt):**
- CH-ERA-ACCURACY: "kho thóc hợp tác xã": sau 1988 và Luật HTX 1996 HTX nông nghiệp chuyển sang dịch vụ; ghi là "kho thóc của xóm" hoặc HTX dịch vụ, không dựng lối sống tập thể cũ. Chỉ là mô tả vai, không vẽ thành vật.
- Tuất chỉ định "chỉ việc chuồng trại" là *(guessed)* trong story bible; chủ dự án đã chốt D-009 cho M1. Hồ sơ đầy đủ ở story bible §3.
- Mũ cối `[unsourced]`: chờ nguồn mới thêm.
- **[unsourced — stylized]** (D-016, orchestrator 2026-12-05): không có nguồn ảnh cho vật này; cách điệu theo hình khối Bắc Bộ chung. Vẫn phải qua CH-ERA (prompt và ảnh) để loại kiểu Trung, Nhật và lỗi thời đại.

**Generation Prompt:**
`Stylized 3D game asset concept, hand-painted albedo look with baked ambient occlusion, soft rounded toy-like bevelled shapes, chunky readable silhouette, simple readable clothing shapes, 'old but warm': lived-in, softly worn clothing, never dirty or shabby. Warm late-morning sun about 5000K, cool blue-violet shadows, camera at a high three-quarter 45 degree view, ONE object centred on a plain warm cream background (#F3E7C9), soft contact shadow only. An ordinary Red River Delta village in northern Vietnam, mid-1990s (1993-1997). Subject (full-body, front three-quarter turnaround feel, neutral A-pose-ish stance): an anthropomorphic dog villager standing upright on two legs, light brown plain short-sleeve cotton shirt with a turned-down collar and plain buttons down the full front, dark trousers, plain plastic sandals, floppy ears, wagging tail, big head, holding a kerosene storm lantern, alert then cheerful expression. Residents stand on two legs and always wear a shirt; no fur-plush toy look. Keep the clothing colour as the only clean flat patch on the body. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no photoreal PBR, no tilt-shift, no text, no UI, no watermark, no logo. ALSO NO: mandarin collar, frog buttons, ao tu than or khan mo qua worn for work, branded sneakers, Crocs, reflective vest, kimono, qipao. ALSO NO: polo, Hawaiian or aloha print, checked pattern, necktie.`

**Status:** Needed

---

## ASSET-058: Nhân vật chibi người chơi: nữ (~18 tuổi)

| Field | Value |
|-------|-------|
| Category | 3D, char (có rig và animation) |
| Dimensions | ≤ 4.000 tam giác LOD0, LOD1 ≈ 1.500 (ADR-0003 nhân vật chibi chung); cao ≥ 40 px ở zoom mặc định (art bible §3) |
| Format | FBX có rig; animation clip tách file hoặc cùng file (`_anim`) |
| Naming | `char_nguoichoi_nu` (+ `_LOD1`); clip: `char_nguoichoi_nu_idle`, `char_nguoichoi_nu_walk`, … |
| Texture Res | 512 (Art Bible §8 / ADR-0003), albedo + AO bake, không normal |
| Vật liệu | 1 |
| Xương | ≤ 40 (cùng skeleton với ASSET-032); skin ≤ 2 xương/đỉnh |
| LOD | 2 mức |
| Animation cần | dùng chung toàn bộ clip của ASSET-032 (idle, walk, run, `wave`, `gat_tay`, `sit_eat`, 3 biểu cảm); chỉ thêm blendshape/texture mặt riêng nếu cần |

**Visual Description:**
Biến thể **nữ** (D-014), cùng tỉ lệ chibi, cùng bộ xương, cùng clip với ASSET-032 để retarget. Khoảng 18 tuổi, tóc đen buộc đuôi thấp (hoặc tết một bím), mắt chấm, miệng đơn giản. Trang phục mặc định: áo cánh **chàm nhạt** tay dài, rộng, vạt thả (cổ tròn, xẻ ngực ngắn, khuy vải: chi tiết cắt may `[unsourced]`), quần nâu đen khác sắc với áo, dép nhựa, không nón (nón lá là đồ thay); tóc đen buộc đuôi thấp. Màu áo: orchestrator 2026-12-05, theo ảnh tham khảo áo làm đồng; sắc chàm nhạt (xanh xám phai) sáng hơn ảnh là cách điệu của art bible Không áo dài (chỉ ngày hội), không áo bà ba (Nam Bộ), không áo tứ thân khi làm việc (MB §2, §3). Cao ≥ 40 px ở zoom mặc định.

**Art Bible Anchors:**
- §5: nhân vật người chơi là người, chibi, một thiết kế chung (`owner`); áo cánh, quần sẫm, dép nhựa
- §5 LOD: zoom mặc định chỉ cần bóng dáng, nét đầu, mảng màu áo; không hoa văn vải nhỏ
- §5 màu áo: nâu non, trắng ngà, chàm sẫm, xanh cốm nhạt; mặc định người chơi = nâu non (nam) / chàm nhạt (nữ); không trùng đỏ gạch, vàng thóc, nâu gỗ của thẻ tên
- §8 và ADR-0003: nhân vật 512, LOD 2, xương ≤ 35–40

**Flags (cần xử lý trước khi chốt):**
- CH-ERA lần 2 (F6): màu áo trắng ngà không có nguồn (ảnh `refs_open/ref_10`: áo làm đồng tối màu, tay dài); nâu non hoặc chàm nhạt khớp ảnh hơn. **Đã quyết (orchestrator 2026-12-05):** nam áo nâu non, nữ áo chàm nhạt, theo ảnh tham khảo; art bible §5 cập nhật; cần chạy lại CH-ERA cho spec này.
- **D-014:** biến thể thứ hai của người chơi. Phải khác rõ biến thể nam ở bóng dáng (tóc), không chỉ màu. Chung skeleton và clip: không tính thêm animation (ADR-0003: chi phí nằm ở 1 mesh + 1 texture 512).
- Cần ảnh concept để chủ dự án duyệt nét mặt, tóc.

**Generation Prompt:**
`Stylized 3D game asset concept, hand-painted albedo look with baked ambient occlusion, soft rounded toy-like bevelled shapes, chunky readable silhouette, simple readable clothing shapes, 'old but warm': lived-in, softly worn clothing, never dirty or shabby. Warm late-morning sun about 5000K, cool blue-violet shadows, camera at a high three-quarter 45 degree view, ONE object centred on a plain warm cream background (#F3E7C9), soft contact shadow only. An ordinary Red River Delta village in northern Vietnam, mid-1990s (1993-1997). Subject (full-body, front three-quarter turnaround feel, neutral A-pose-ish stance): a cute chibi young Vietnamese village woman of about eighteen (human, not an animal), black hair in a low ponytail, big head, dot eyes, simple smile, a traditional northern Vietnamese ao canh style loose cotton blouse of faded indigo-dyed cotton in slate grey-blue (not violet, not purple), long sleeves, plain round collar without piping or trim, a short plain chest opening with three flat cloth-covered round buttons, no side slits, untucked hem, dark brown-black trousers, plain flat plastic sandals with a simple horizontal strap in a dull muted colour, not fashion sandals, bare head, neutral standing pose with slightly oversized hands. Keep the clothing colour as the only clean flat patch on the body. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no photoreal PBR, no tilt-shift, no text, no UI, no watermark, no logo. ALSO NO: mandarin collar, frog buttons, ao tu than or khan mo qua worn for work, branded sneakers, Crocs, reflective vest, kimono, qipao. ALSO NO: western dress shirt, pointed shirt collar, t-shirt, jeans, fur, animal ears.`

**Status:** Needed

---

## ASSET-037: Gà mái (vật nuôi)

| Field | Value |
|-------|-------|
| Category | 3D, pet (vật nuôi) |
| Dimensions | ≤ 1.200 tam giác (ADR-0003 vật nuôi) |
| Format | FBX có rig đơn giản |
| Naming | `pet_ga` (+ `pet_ga_idle`, …) |
| Texture Res | 256 (ADR-0003 vật nuôi) |
| Vật liệu | 1 |
| Xương | ≤ 20 |
| LOD | 1 mức |
| Animation cần | idle_mo (mổ thóc), walk, quay đầu |

**Visual Description:**
Gà mái nâu, thú không áo, không nói, thân nằm ngang, bão hoà thấp hơn cư dân (art bible §3). Phải khác rõ với **Dậu** (cư dân gà, hai chân đứng thẳng mặc áo): gà vật nuôi đi thấp, chúi đầu mổ. Có biến thể gà con (cùng mesh co 40%, đổi vertex colour vàng) để Tuất và chuồng có "mẹ con" như ảnh concept.

**Art Bible Anchors:**
- §3 Vật vật nuôi: khối nằm ngang, không áo, bão hoà thấp hơn cư dân
- MB §2 Vật nuôi (`owner`)
- §8 và ADR-0003: vật nuôi ≤ 1,2k tam giác, 256, 1 mức LOD

**Flags (cần xử lý trước khi chốt):**
- MB §2 Vật nuôi: "thú bốn chân, không quần áo, không nói"; gà là chim hai chân. Đề xuất (danh mục câu 3): gà là vật nuôi không áo, không nói, không đứng thẳng. Art-director xác nhận dáng khi có concept.

**Generation Prompt:**
`Stylized 3D game asset concept, hand-painted albedo look with baked ambient occlusion, soft rounded toy-like bevelled shapes, chunky readable silhouette, oversized countable details (roof tiles, bricks), 'old but warm': lived-in, mossy tile edges, uneven lime-wash, never dirty or shabby. Warm late-morning sun about 5000K, cool blue-violet shadows, camera at a high three-quarter 45 degree view, ONE object centred on a plain warm cream background (#F3E7C9), soft contact shadow only. An ordinary Red River Delta village in northern Vietnam, mid-1990s (1993-1997). Subject: a plain brown hen walking low to the ground, natural plumage, no clothes, no human features, low-saturation feathers, a small red comb, simple dot eye. Livestock: no clothes, not anthropomorphic. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no photoreal PBR, no tilt-shift, no text, no UI, no watermark, no logo.`

**Status:** Needed

---

## ASSET-038: Cá (vật nuôi trong ao)

| Field | Value |
|-------|-------|
| Category | 3D, pet (vật nuôi) |
| Dimensions | ≤ 1.200 tam giác (ADR-0003 vật nuôi) |
| Format | FBX có rig đơn giản |
| Naming | `pet_ca` (+ `pet_ca_idle`, …) |
| Texture Res | 256 (ADR-0003 vật nuôi) |
| Vật liệu | 1 |
| Xương | ≤ 8 (hoặc chuyển động bằng vertex shader) |
| LOD | 1 mức |
| Animation cần | swim (vòng lặp), quẫy đuôi; chuyển động bằng vertex shader là phương án rẻ hơn skeleton |

**Visual Description:**
Cá chép/cá trắm thường màu xám bạc ngả vàng nâu, thân thon, vây tròn. **Không phải cá koi** (koi là gốc Nhật, MB §2 Vùng: không hình thức Nhật); chữ "koi" chỉ nằm ở NEGATIVE, không ở phần tích cực của prompt. Hiện dưới mặt nước ao, bơi vòng; không áo, không nói.

**Art Bible Anchors:**
- §3 Vật vật nuôi: khối nằm ngang, không áo, bão hoà thấp hơn cư dân
- MB §2 Vật nuôi (`owner`)
- §8 và ADR-0003: vật nuôi ≤ 1,2k tam giác, 256, 1 mức LOD

**Flags (cần xử lý trước khi chốt):**
- Có thể gộp 3 cá vào một mesh để giảm draw call; kiểm ở spike.

**Generation Prompt:**
`Stylized 3D game asset concept, hand-painted albedo look with baked ambient occlusion, soft rounded toy-like bevelled shapes, chunky readable silhouette, oversized countable details (roof tiles, bricks), 'old but warm': lived-in, mossy tile edges, uneven lime-wash, never dirty or shabby. Warm late-morning sun about 5000K, cool blue-violet shadows, camera at a high three-quarter 45 degree view, ONE object centred on a plain warm cream background (#F3E7C9), soft contact shadow only. An ordinary Red River Delta village in northern Vietnam, mid-1990s (1993-1997). Subject: a plain common carp, silver-grey with a golden-brown back, slim body, rounded fins, uniform colour, viewed from above and slightly side. Livestock: no clothes, not anthropomorphic. NEGATIVE: no text, no letters, no numbers, no writing, no signage text, no watermark, no signature. no rabbit, no ox, no sheep, no Chinese or Japanese roofs, no koi, no torii, no ao ba ba, no ao dai at work, no scooters, no Honda Wave, no cars, no smartphones, no satellite dishes, no solar panels, no LED lights, no polymer banknotes, no corrugated metal roofs, no concrete tube houses, no printed vinyl signs, no photoreal PBR, no tilt-shift, no text, no UI, no watermark, no logo.`

**Status:** Needed

---

