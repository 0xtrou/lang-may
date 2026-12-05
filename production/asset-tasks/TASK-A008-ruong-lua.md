# TASK-A008: Ruộng lúa `ruong_lua` (lv1–3), model 3D

> Task mẫu (pilot) cho plan sản xuất asset M1a. Mỗi object là một task; cả ba cấp chung một task vì chung chân ô, state và animation.
> Trạng thái: **Ready for review** · Ngày: 2026-12-05 · Milestone: M1a · Spec gốc: ASSET-008, 009, 010 (`design/assets/specs/m1a-cong-trinh-assets.md`)
> Nhãn số: *(G)* = guessed, chỉnh ở spike giữa M1a; *(T)* = tính toán.

## 1. Cốt truyện và vai trò

- **Trong làng:** thửa ruộng ngay trước nhà ba gian. Đây là thứ đầu tiên người chơi thấy khi về xóm (story bible E0: "thửa F1 lúa chín, Sửu đứng ở bờ ruộng").
- **NPC phụ trách:** Sửu (trâu). Nhịp 1 của E0 là "Sửu dạy gặt". Câu đặc trưng: "Từ từ. Lúa nó biết đợi."
- **Cảm xúc cần đọc được:** ấm, chậm, tự hào nhỏ. Lúa chín vàng là "phần thưởng" đầu tiên của game.
- **Gameplay** (GDD `danh-muc-cong-trinh.md`, `san-xuat-idle.md`):
  - nhóm `ruong`; có sẵn ở ô F1 từ đầu; cho phép tối đa 4 bản (D-008);
  - giá nâng cấp `0 / 240 / 384` tien;
  - mỗi chu kỳ cho `6 / 11 / 19` tien và `4 / 7 / 13` exp; `cycle_s` 20, giữ nguyên qua các cấp.
- **Thời đại** (material bible): đồng bằng phẳng, hai vụ chiêm và mùa, không ruộng bậc thang, không máy gặt. Mọi đồ phụ (gàu, cầu ván, chòi canh, bù nhìn) là `[unsourced — stylized]` (D-016).

## 2. Hình dáng theo cấp

Ảnh concept đã duyệt: `design/concept/m1a/struct_ruonglua_lv1.png`, `_lv2.png`, `_lv3.png`.

| Cấp | Bóng dáng (phải đoán ra cấp khi tô đen ở 64 px) | Tam giác LOD0 |
|---|---|---|
| lv1 | Tấm phẳng thấp: bờ đất có cỏ, lúa non thẳng hàng, một cọc tre ở góc | ≤ 2.500 |
| lv2 | Bờ cao, rộng hơn; cầu ván tre phẳng qua mương nhỏ; lúa dày; gàu đan tre dựng ở bờ | ≤ 3.500 |
| lv3 | Lúa cao; ụ rơm và chòi canh mái rạ ở một góc; bù nhìn đội nón giữa ruộng | ≤ 5.000 |

## 3. States (khớp `san-xuat-idle.md`)

| State game | Hiển thị trên model | Thành phần bật |
|---|---|---|
| `Trong` | không có model (dùng `env_odat_trong_01`) | — |
| `Dung` (đang dựng, 1,2 s) *(G)* | model mọc từ đất (scale Y 0→1), có bụi đất | clip `build` |
| `Dang_chay` | lúa xanh, đung đưa theo gió | `rice_green`, gió bằng shader |
| `San_sang` | lúa chuyển vàng; bong bóng icon thóc (UI, không số) | `ready_overlay` (bông chín rũ `#E2B23A`), bong bóng |
| `Day` | như `San_sang`, bong bóng "đầy" màu nâu đất | `ready_overlay`, bong bóng đầy |
| `Thu` (chạm thu, tức thời) | nảy, hạt thóc bay về HUD | clip `harvest`, VFX `vfx_grain_fly` |
| `Cham_rong` (chạm khi kho rỗng) | rung nhẹ, không gì khác | clip `tap_empty` |
| `Nang_cap` | đổi mesh lvN sang lvN+1 sau ánh sáng ô | clip `upgrade_pop` |
| `Khoa_xem` (chế độ xem lô khác ở M2) | như trên, không nhận chạm | — |

## 4. Animation

Công trình **không có xương** (ADR-0003). Mọi chuyển động là transform con, Animator nhẹ, hoặc vertex shader.

| Clip | Loại | Độ dài | Lặp | Mô tả | Sự kiện |
|---|---|---|---|---|---|
| `idle_wind` | vertex shader (shader chung, mask bằng vertex colour R) | — | lặp | Lá lúa lay biên độ nhỏ; đồng bộ hướng gió với tre trong lô | — |
| `build` | Animator, transform gốc | 1,2 s *(G)* | không | Scale Y 0 → 1,08 → 1, ease-out | `OnBuilt` ở cuối |
| `harvest` | Animator, transform gốc | 0,35 s | không | Nén Y 0,92 rồi nảy 1,05 → 1 | `OnHarvestFx` ở 0,1 s (phát VFX, SFX) |
| `tap_empty` | Animator, transform gốc | 0,2 s | không | Lắc ngang ±3° | — |
| `upgrade_pop` | Animator, transform gốc | 0,6 s | không | Đổi mesh ở khung giữa lúc scale 0,9, rồi nảy về 1 | `OnSwapMesh` |
| `ready_on` | Animator, child `ready_overlay` | 0,4 s | không | Bông chín mọc lên (scale Y 0 → 1) | — |
| `ready_off` | Animator, child `ready_overlay` | 0,25 s | không | Bông chín thu xuống khi thu xong | — |

- Animator Controller: `AC_struct_common`, dùng chung cho mọi công trình. Tham số `trigger Build / Harvest / TapEmpty / Upgrade`, `bool Ready`.
- Không dùng `Animator` nếu spike cho thấy tốn CPU khi đủ 12 ô. Phương án dự phòng là tween bằng code, ghi vào ADR riêng.

## 5. VFX và SFX đi kèm (task riêng, ghi để không quên)

- `vfx_grain_fly`: `clamp(ceil(pend_cycles), 3, 12)` hạt thóc, bay theo đường cong về icon tien và exp trên HUD. Particle dạng mesh nhỏ hoặc billboard 64 px, alpha-clip. Task VFX-001.
- `vfx_build_dust`: bụi đất mờ khi dựng. Task VFX-002.
- SFX:
  - `sfx_harvest_rice`: tiếng rơm sột soạt và hạt lách tách;
  - `sfx_tap_empty`: tiếng "bịch" nhẹ.

  Task audio riêng. ElevenLabs phải hỏi chủ dự án.

## 6. Khớp engine (Unity 6000.3, URP 17.3, ADR-0003)

| Mục | Yêu cầu |
|---|---|
| Đơn vị, trục | 1 unit = 1 m; Y-up; mặt chính hướng +Z về phía camera mặc định; xuất từ Blender với "Apply Transform", scale 1 |
| Kích thước | Nằm gọn trong chân ô: bao ≤ 0,9 W × 0,9 W; cao ≤ 0,5 / 0,7 / 0,9 W theo cấp *(G, W chốt ở spike)* |
| Pivot | Tâm chân ô, ở mặt đất (y = 0) |
| Định dạng | FBX. GLB chỉ dùng sau ADR-0006 (glTFast là package, phải hỏi chủ dự án) |
| Tam giác | Theo bảng §2; LOD1 ≈ 35% |
| LOD | `LODGroup` 2 mức, tắt cross-fade |
| Texture | 512, albedo và AO bake chung một ảnh; không normal, không metallic; ASTC 6x6 trên mobile; có mip |
| Vật liệu | 1 vật liệu, shader chung `LM/StylizedLit`; SRP Batcher bật |
| Lá, rơm, tre | Alpha-clip; **cấm alpha-blend** (overdraw) |
| Vertex colour | R = mask gió (0 ở gốc, 1 ở ngọn); G = AO phụ; B để trống |
| Hierarchy | `struct_ruonglua_lvN` (root, Animator) → `mesh_base`, `rice_green`, `ready_overlay` (mặc định tắt), `fx_anchor` (điểm phát VFX, đặt ở giữa ruộng, cao 0,3 W) |
| Collider | Một `BoxCollider` theo chân ô cho chạm (raycast); không collider vật lý |
| Bóng | Cast shadow: bật cho `mesh_base` và `rice_green`; `ready_overlay` tắt cast |
| Đặt tên tệp | `struct_ruonglua_lv1.fbx`, `struct_ruonglua_lv1_LOD1` (mesh con), `T_struct_ruonglua_lv1_albedo.png`, `M_struct_ruonglua_lv1.mat`, `P_struct_ruonglua_lv1.prefab` |
| Đường dẫn | `Assets/Art/Structures/ruong_lua/` (mesh, texture, material), `Assets/Prefabs/Structures/` (prefab) *(đề xuất; chốt khi lập cây thư mục Unity ở M1a)* |
| Prefab | Prefab gốc `P_struct_ruonglua`, ba biến thể `_lv1/_lv2/_lv3`; script logic (M1b) đọc `id = ruong_lua` từ danh mục, không gắn số vào prefab |
| Chữ | Không có chữ trên model hay texture. Tên hiển thị lấy từ bảng chuỗi VI/EN (ADR-0005) |

## 7. Cách làm (pipeline) và chi phí

1. **Ảnh nguồn:** dùng 3 ảnh concept đã duyệt. Nếu Tripo cần nhiều góc thì sinh ảnh multi-view bằng Solo Engineer (miễn phí).
2. **Model:** Tripo `image_to_model` hoặc `multiview_to_model` cho mỗi cấp. **Tốn credit: phải hỏi chủ dự án trước** (CLAUDE.md quy tắc 4).
3. **Giảm lưới và dọn:** Tripo `smart_low_poly` hoặc Blender headless (skill `blender-cli`) về ngân sách. Tách child `rice_green` và `ready_overlay`; vẽ vertex colour mask gió; bake AO vào albedo 512.
4. **LOD1:** decimate còn ≈ 35%.
5. **Xuất FBX, import Unity** theo §6 (skill `unity-cli`), tạo prefab và Animator theo §4.
6. **Kiểm:** chụp 45° trong scene spike, đặt cạnh ảnh concept; đếm tam giác và draw call trong Frame Debugger.

## 8. Tiêu chí xong (acceptance)

- [ ] Ba cấp có tam giác LOD0 ≤ 2,5k / 3,5k / 5k, LOD1 ≈ 35%.
- [ ] Tô đen ở 64 px, người xem đoán đúng cấp cả 3 lần.
- [ ] Mỗi cấp 1 vật liệu, texture 512, không normal; SRP Batcher gom chung với công trình khác (Frame Debugger).
- [ ] Không có alpha-blend; lá và rơm là alpha-clip.
- [ ] Pivot ở tâm chân ô, y = 0; model nằm gọn trong 0,9 W.
- [ ] Đủ 7 clip ở §4 chạy đúng state; `ready_overlay` bật tắt theo `Ready`.
- [ ] Gió lay bằng shader, không tốn Animator.
- [ ] Khớp màu và hình khối ảnh concept; không có chữ.
- [ ] CH-ERA trên ảnh chụp model: không lỗi thời đại, không kiểu Trung hay Nhật.
- [ ] Đặt 12 bản lv3 trong scene spike: vẫn trong ngân sách M1 của ADR-0003 (≤ 40 SetPass, ≤ 150 draw call).

## 9. Phụ thuộc

- **Trước:**
  - scene spike giữa M1a (chốt W, shader `LM/StylizedLit`, cây thư mục `Assets/`);
  - chủ dự án duyệt credit Tripo.
- **Song song:** VFX-001, VFX-002, task SFX, bong bóng UI (`ui_icon_nhom_ruong` dùng làm icon thóc).
- **Sau:** M1b gắn script sản xuất idle (#9) vào prefab.

## 10. Câu hỏi mở

1. `build` 1,2 s có quá dài khi mở thẻ liên tục không? Playtest M1.
2. Gió bằng shader cần shader chung có tham số gió. Chốt ở spike; nếu đổi thì cập nhật mọi task công trình.

## 11. Nhật ký

- 2026-12-05: chủ dự án duyệt **một** lần dùng credit Tripo cho lv1 (chọn "Dựng thật model lv1 bằng Tripo"). `image_to_model` từ `struct_ruonglua_lv1.png`, Smart Mesh Nexus v2, tam giác, `face_limit` 2500, texture standard (2K, sẽ hạ về 512 khi bake), delight bật. Khoá idempotency `langmay-struct-ruonglua-lv1-v1`.
- 2026-12-05: Tripo xong trong ~30 s. File gốc `design/assets/models/src/struct_ruonglua_lv1_tripo_meshopt.glb` (meshopt), ảnh 4 góc `struct_ruonglua_lv1_tripo_views.jpg`. Đo bằng gltf-transform:
  - **1.571 tam giác** (≤ 2.500: đạt);
  - 1 mesh, 1 vật liệu (đạt);
  - texture 2048 JPEG (phải hạ về 512);
  - bao 0,98 × 0,35 × 1,0 (cao 0,35 W ≤ 0,5 W: đạt);
  - **pivot ở tâm khối**, không ở mặt đất (phải dời lên y = 0);
  - lúa và bờ dính chung một mesh (phải tách `rice_green`, `ready_overlay`);
  - chưa có vertex colour gió, chưa có LOD1;
  - mặt ruộng màu bùn, không có lớp nước.
- Việc còn lại cho lv1 (Blender headless, không tốn credit Tripo):
  1. dời pivot;
  2. tách lúa thành child;
  3. vẽ mask gió;
  4. thêm mặt nước phẳng;
  5. bake 512;
  6. LOD1 ≈ 35%;
  7. xuất FBX;
  8. import Unity.
- 2026-12-05: chủ dự án chê model Tripo xấu ("model 3d này xấu quá") và chọn dựng model bằng code với Forma (https://github.com/wrong-nebula/forma, npm `forma-3d`, công cụ ngoài, không phải package Unity). Bản nháp đầu: `design/assets/models/forma/struct_ruonglua_lv1.forma` (nền đất bo tròn, bờ cỏ, bùn, mặt nước, 150 lá lúa instanced, cọc tre có đốt). Việc dựng tiếp giao cho phiên cloud thiết kế Forma, orchestrator quản lý.

## 10. Nhật ký dựng Forma (2026-12-05, phiên M1a-review-assets)

Pipeline: `design/assets/models/forma/gen_ruonglua_soft.py N [full|green]` sinh `struct_ruonglua_lvN_soft.forma`; `npx forma-3d eval --scene --strict --critique` ra `.glb` (forma-3d 0.4.5 cài trong scratchpad, không vào dự án); `postprocess_glb.py` thêm node rỗng `fx_anchor` (0, 0,3 m, Y-up). Xem bằng `preview_view_soft.html` (ACES 1,1, nắng ấm, hemisphere trời/đất, sàn nhận bóng, 1200×900) qua Playwright + three.js. Tam giác đo từ chỉ số index của GLB, không phải số F của Forma (không cài gltf-transform). Không dùng Tripo.

**Vòng 1 (bản thô, bị chê "gen thô quá, nhọn cứng"):** các file `*_gen.*`, `gen_ruonglua.py`, `preview/`, `tri_count.py`, `preview_view_zoom.html` là của bản này. Đã thay bằng bản soft, nên xoá khi được phép.

**Vòng 2, làm lại theo `design/art/forma-style-guide.md` (chỉ lv1), 5 vòng:** nền "bánh đất" bevel 4 đoạn; bờ bo hai mép (khối cắt loe miệng vì bevel sau cut tự cắt mặt); nước ngọc nhạt có hai vệt sáng; 12 khóm lúa hàng thẳng, 4 lá tròn mỗi khóm bằng revolve scale; 8 búi cỏ tròn; cọc tre đầu bo, hai đốt và dây buộc bằng cyl smooth (torus 1.024 tam giác, sphere 960 nên không dùng); `smooth(angle=85)`.

| Part | Tam giác |
|---|---|
| base + tuft (đất, bờ, bùn, nước, cọc, cỏ) | 1.092 |
| rice_green (lá) | 1.152 |
| **LOD0 (green)** | **2.244** (≤ 2.500) |
| ready_overlay (4 bông) | 192 |
| tổng khi chín | 2.436 |

Tự chấm 7 mục của style guide §7 (đặt cạnh ảnh concept: `preview_soft/compare_concept_green_ready.png`):
1. Không đỉnh nhọn, cạnh sắc: **chưa đạt**. Nền, bờ, búi cỏ, cọc tròn mượt, nhưng lá lúa còn nhìn như mảnh tinh thể có cạnh (revolve 6 cạnh, ngọn nhọn nhẹ).
2. Màu sáng, ấm: **đạt một phần**. Bờ, nước, đất sáng; lá phía bóng còn xám olive.
3. Bóng dáng đọc được ở 64 px: **đạt** (khối phẳng, một cọc).
4. Chi tiết to, ít, có nhịp: **đạt**.
5. Ngân sách: **đạt** (2.244 / 2.436).
6. Không khối debug, không chữ: **đạt** (`fx_anchor` là node rỗng).
7. Cozy ngang ảnh concept: **chưa đạt**. Concept dày lá mảnh cong và bờ rậm cỏ, bản Forma thưa và dày chắc, bông chín quá nhỏ để thấy.

Chưa làm: lv2, lv3 (chờ duyệt lv1), UV/texture 512, AO, vertex colour gió, LOD1, FBX, 7 clip animation, CH-ERA trên ảnh chụp model.

**Vòng 3 (lv1–lv3 theo hướng dẫn phong cách và phản hồi #13):** lá lúa dựng bằng `sweep` tiết diện thoi dọc `bezier` cong (36 tam giác mỗi lá, ngọn thu nhỏ 30%) thay cho revolve; lv1 9 khóm × 4 lá, lv2 12 khóm × 4 lá, lv3 12 khóm × 5 lá; nước ngọc nhạt thấy rõ; cỏ bờ là búi tròn. lv2: bỏ giá ba chân, bờ cao 0,13, bậc lối lên ở mép trước, cầu ván phẳng bo tròn, gàu tre đặt trên bờ. lv3: lều rạ thấp mái tròn (khối bo, không chóp), ụ rơm tròn như bánh bao, bù nhìn khối mềm đội nón, vẫn giữ cọc tre.

| Cấp | Tam giác xanh | Ngân sách | ready_overlay | Tổng khi chín |
|---|---|---|---|---|
| lv1 | 2.316 | ≤ 2.500 | 144 | 2.460 |
| lv2 | 3.048 | ≤ 3.500 | 288 | 3.336 |
| lv3 | 3.700 | ≤ 5.000 | 288 | 3.988 |

Ảnh: `preview_soft/contact_3levels_vs_concept.png` (hàng trên 3 cấp, hàng dưới ảnh concept lv1), `preview_soft/silhouette_64px_soft.png`. File: `struct_ruonglua_lv{1,2,3}_soft.forma` và `.glb` (có node rỗng `fx_anchor`).

Tự chấm §7 (cả ba cấp): 1 gần đạt (lá cong, đầu thu nhỏ nhưng còn cạnh nhẹ), 2 đạt, 3 **chưa đạt** (lv1 và lv2 gần như cùng bóng dáng ở 64 px, chỉ lv3 có chòi nhô lên), 4 đạt, 5 đạt, 6 đạt, 7 chưa đạt (concept lá dày và bờ rậm cỏ hơn). Bông chín dạng revolve hai chỗ phồng, chưa phải chuỗi hạt trên cuống cong. Chưa kiểm thị giác ảnh `ready` của lv2 và lv3.

**Vòng 4 (D-017, ngân sách 15.000, chỉ hình khối thật, chỉ lv1):** `gen_ruonglua_rich.py` sinh `struct_ruonglua_lv1_rich.forma`, GLB có node rỗng `fx_anchor`. 30 khóm × 6 lá `sweep` cong (hai độ cong), bờ có 20 khối rêu gợn mép + 16 búi cỏ tròn + 20 cụm lá bờ nằm toả (3 lá), thành đất 29 cục tròn hai tông + 8 đá tròn, 8 vòng gợn nước và 1 vệt sáng, cọc tre. `ready_overlay`: cuống cong + chuỗi 4 hạt, 55% khóm có bông.

| | Tam giác |
|---|---|
| Xanh (base, lá, cỏ, đất, nước) | 12.520 |
| ready_overlay (cuống 704 + hạt 1.536) | 2.240 |
| Tổng khi chín | 14.760 (≤ 15.000) |

Ảnh: `preview_rich/compare_concept_green_ready.png` (concept | xanh | chín), các góc 45°/trên/cạnh/trước cho cả xanh và chín. Tự chấm §7: 1 đạt một phần (ngọn lá cắt tròn nhỏ, còn vài cạnh), 2 đạt, 3 đạt, 4 đạt, 5 đạt, 6 đạt, 7 chưa trọn: concept dày rêu và lá nhỏ đều hơn, màu wall nhiều lớp hơn; bản Forma hơi thưa ở bờ trước. Chưa làm: lv2, lv3, UV/texture, FBX, animation.

## 12. Đóng gói ruộng lúa lv1 mẫu và lv2, lv3 (phiên M1a-review-assets, 2026-12-05)

Chủ dự án duyệt lv1 bản #32 ("đẹp chuẩn rồi đó", D-022): đây là object mẫu nhóm Ruộng. Mọi file trong `design/assets/models/forma/`.

**lv1 (mẫu, commit `76fb44f`):**
- `struct_ruonglua_lv1_v2.forma`, `struct_ruonglua_lv1_v2.glb` (node rỗng `fx_anchor`), sinh từ `kit/assemble_v2.py` với `kit/kit_lib.py`. Tam giác 168.380 (đếm index GLB; `ready_overlay` 5.040). Bố cục 6×7 khóm, tường 0,17, lòng nước 0,82, bờ đá 2 hàng, rêu lớp nền + gò + tua rủ, cọc tre ở góc sau.
- Ảnh: `preview_v2/cmp_3.png`, `cmp_overlay.png`, `lv1_top.png`, `lv1_side.png`, `lv1_iso_back.png`, `lv1_angles_top_side_iso.png`.
- Viewer (chuẩn chụp): `kit/viewer_target.html` + `kit/viewer_target_shot.js`: camera ortho, iso 45° nhìn xuống 30°, ACES exposure 1,0, nắng #FFE2B8 4,8 ở ~50°, hemisphere trời #DDEBFF / đất #9C8AB0 0,5, env gradient trời, GTAO (radius 0,06), saturation 1,10 + contrast 1,05; nước MeshStandard opacity 0,3 màu #7FA8B0, đáy bùn #B08A5A. Nền ảnh được thay bằng kem #F6E9CC sau khi xuất (tone mapping của OutputPass làm nền xám).
- Kit và script giữ nguyên làm chuẩn.

**lv2 và lv3, vòng 2 theo chấm #33:** tường đá và rêu lv1 giữ cho cả hai cấp (ô nâng cấp vẫn là một khối liên tục). `kit/assemble_rice.py [full|green] [1|2|3]`, `kit/render_level.sh N`. Khung chụp HW 0,95, CY 0,22 (cọc không bị cắt).

| Cấp | Tam giác (index GLB) | Nội dung |
|---|---|---|
| lv2 | 183.628 | khóm cao ~1,55× lv1 (10–11 lá rủ), lưới 7×7 sát hơn, 2–3 bông non `#C8D050` mỗi khóm (thuộc trạng thái xanh); mương nước chữ L ngoài tường (cạnh phải + trước, rộng 0,10) có bờ thấp phủ rêu; cầu bè tre 6 cây d=0,02 buộc 2 dây; gàu tre phễu ở góc trước-trái |
| lv3 | 182.482 | lúa chín vàng (lá `#C8C050` → `#E0C040`), khóm ~1,7× lv1, 4–5 bông vàng `#E8B830` to mỗi khóm; gò đất góc sau-phải có lều rạ (4 cột, chõng nan, mái hai dốc 7 lớp so le có tua), đống rơm nón 7 tầng quanh cọc, bù nhìn đội nón thật; vài cụm cỏ ở mép bờ |

Linh kiện mới (kit_lib.py): `kit_cau_van`, `kit_gau_tre`, `kit_u_rom`, `kit_leu_ra`, `kit_bu_nhin`; `kit_bong_lua_chin` nhận màu hạt và cỡ hạt. Ảnh cận: `kit/preview/kit_*_vs_concept.png` và `props_lv2_lv3_vs_concept.png`.

Sửa lỗi: cọc tre (`kit_coc_tre`) có đốt thứ hai đặt sai cao độ nên nổi thành một vật cam lơ lửng phía trên cọc (thấy ở ảnh lv1 từ #26 trở đi); đã sửa cho cả lv1, lv2, lv3 (lv1 sinh lại, số tam giác không đổi 168.380).

Tự chấm: lv2: mương và bờ phủ rêu, cầu bè, lúa cao có bông non đã gần concept; gàu còn nhỏ, rổ phễu chưa có vân đan thật. lv3: lúa vàng dày, lều rạ có dốc hai phía và chõng; bù nhìn và đống rơm bị lúa che một phần ở góc 45°; mái lều nhìn như một mảng khi nhìn từ xa (7 lớp chỉ rõ khi cận cảnh).

**lv2, lv3 vòng 3 (chấm #34):** lá lúa đổi sang lá mảnh dài (rộng ~0,008 sau scale, dài 0,21 lv2 và 0,225 lv3), 14–16 lá mỗi khóm, nhiều lá rủ; màu lv2 `#6FA83A` → `#B8D84A`, lv3 `#A8B840` → `#E0C850` (nâng sáng cho lá mảnh). Bông: lv2 `#C8D050` hạt to 1,9×, dài ~0,07, 2–3 bông; lv3 `#F0C030`, hạt 2,0×, 4–6 bông. Gàu: rổ húc 4 dải đan hai tông + vành tre + 2 dây (dây là ống mảnh thẳng, không phải dây võng). Lều rạ: 7 hàng chồng bậc mỗi mái, dày 0,012, tua mỗi hàng, cây tre nóc và 3 thanh tre ngang buộc dây. Đống rơm: 7 tầng, 2 lớp tua dày, màu `#E0B860`/`#C89848`, bó đỉnh buộc 2 vòng dây. Bù nhìn làm lại: cao 0,22, thân thùng buộc cổ và eo có váy tua, đầu tròn, nón nón thật (d 0,07, h 0,03, 3 vòng gân), tay có túm rơm; đặt ở vị trí trước-trái (-0,22, -0,16), xoá vùng lúa quanh nó.

| Cấp | Tam giác (index GLB) |
|---|---|
| lv2 | 212.376 |
| lv3 | 214.592 |

lv2 vượt mức 200k khoảng 12k; lv3 trong mức 230k. Nước mương lv2 dùng cùng vật liệu và cùng thông số viewer với lv1 #32.

**lv2 #35 và lv3 #36 đến #41 (vòng 4 đến 9, 2026-12-05):**

- Vòng 4 (#36, commit d17d70f): lv3 bông cong móc câu, vàng; bù nhìn cao 0,30 thân `#E0C070` tay ngang vai 0,16 nón phẳng 0,10; mái lều 7 dải rạ riêng mỗi mái, mép răng cưa, đè bậc 0,01, xen `#D9B060`/`#CFA555`, có tre nóc và thanh ngang (mái sau đã nghiêng đúng nhưng orchestrator chấm vẫn lơ lửng); rổ húc nón cụt vát miệng, ô đan hai tông, dây võng (orchestrator chấm: úp ngược, quai gãy góc). lv2 212.340 tam giác, lv3 207.120.
- Props (lều, bù nhìn, rổ húc) TẠM DỪNG theo orchestrator, chờ chủ dự án quyết Tripo hay Forma. Chưa dùng Tripo.
- Vòng 5 (#37, commit e21da36): khóm lúa thấp còn ~0,20 (lá 0,17, scale 1,15), bông ngắn ~0,05 và ít hơn. lv3 192.492.
- Vòng 6 (#38, commit 815d5ff): lưới khóm 8×8 (cách 0,105) phủ kín tới mép, chừa góc gò lều và chỗ bù nhìn; 5–6 bông, hạt 2,2×, 14 hạt, `#F5C838`; mầm xanh ở mép bờ đổi sang tông rêu. lv3 229.800.
- Vòng 7 (#39, commit fdddb13): chỉnh hue: bông `#F8D848` (R giảm ~8%), lá `#C0D050` đến `#E8D860`, cỏ mép sáng tông rêu. 229.800.
- Vòng 8 (#40, commit bcf8b0b): thêm hỗ trợ `emissive` vào `mat()` (kit_lib.py); bông emissive 0,32; lá `#C8D058` đến `#EEE070`. Vòng này tạm giảm AO viewer xuống 0,54 (đã bỏ ở vòng 9). 229.800.
- Vòng 9 (#41, commit 832d4e6, ỨNG VIÊN lv3): lá dưới `#CED870` đến trên `#F2E27A`, emissive lá 0,10 (`K.LEAF_EMIS`), bông `#FADC5A`; viewer chuẩn lv1 (AO 0,9). 229.800 tam giác. Đo cùng hộp trên cả hai ảnh (orchestrator): concept (179,147,28), model (154,116,31), lệch R −14%, G −21%; chấp nhận tạm, dừng chỉnh màu.

| Cấp | Tam giác (index GLB) | File |
|---|---|---|
| lv2 (#35) | 212.340 | `struct_ruonglua_lv2_v2.forma/.glb` |
| lv3 (#41) | 229.800 | `struct_ruonglua_lv3_v2.forma/.glb` |

Ảnh: `design/assets/models/forma/preview_v2/cmp_lv2.png`, `cmp_lv3.png`. Kit: `design/assets/models/forma/kit/` (`kit_lib.py`, `assemble_rice.py lv`). Lỗi props còn mở: mái sau lều tách rời, nón bù nhìn tách khỏi đầu và cọc xuyên nón, rổ húc úp ngược, dây quai gãy góc.

**Tripo bù nhìn và gàu sòng (2026-12-05, D-021, D-024):** nguồn là hai ảnh sạch sinh bằng Solo Engineer edit từ crop concept (`design/concept/m1a/tripo_src/bu_nhin_clean.png`, `gau_song_clean.png`), orchestrator đã duyệt. Tripo HD v3.1-20260211, chế độ tam giác, texture 2K, `face_limit` 150.000, key `ruong-bunhin-v1` và `ruong-gau-v1`, đúng 2 lần sinh, không thử lại, không decimate. Kết quả: bù nhìn 145.510 tam giác, gàu sòng 146.624 tam giác. Credit Tripo: công cụ MCP không trả con số credit, chưa ghi được. blender-cli không chạy được trong phiên cloud nên giải nén meshopt bằng `design/assets/models/forma/kit/tripo_unmeshopt.mjs` (decoder của three.js), file GLB không nén ở `design/assets/models/forma/tripo/`. Ghép vào scene bằng `kit/merge_glb.py` qua `kit/build_ruong_tripo.sh`: bù nhìn scale 0.48 sunk 0,09 vào bùn, đặt trước-trái; gàu tựa vào bờ trước-trái, scale 0.26. Bản mới: `struct_ruonglua_lv2_v3.glb` (358.136 tam giác) và `struct_ruonglua_lv3_v3.glb` (383.746 tam giác). Review lv3 r5: IoU 0,823 PASS.

**r6 lv3 (2026-12-05, D-025):** kit_bong_lua_chin v2 (hạt thoi 9 điểm, cuống tròn 8 cạnh cong 16 đoạn, 4 hàng quanh cuống) và lá 8 điểm x 16 đoạn; lv3 1.634.882 tam giác (gồm bù nhìn Tripo 145.510), IoU 0,863. Cao/rộng 0,694 vs 0,907 vẫn FAIL, rice dE 13,7 FAIL. File `struct_ruonglua_lv3_v3.glb`, review `design/assets/models/forma/review/struct_ruonglua_lv3/r6/`.

**lv1 dựng lại cho D-025 (2026-12-05):** 504.828 tam giác bằng cách làm mượt lá (tiết diện 8 điểm, 12 đoạn mỗi phần màu), giữ nguyên bố cục, màu, tỉ lệ của bản đã duyệt #32. review_asset lv1: PASS toàn bộ, IoU 0,924. File `struct_ruonglua_lv1_v3.forma/.glb`, review `design/assets/models/forma/review/struct_ruonglua_lv1/r1/`.

**r7 lv3 (2026-12-05):** bông chụm vòng cung ngắn (cuống ngắn, hạt phủ 62% đoạn cong, 18 trạm, hạt x1,2), lv3 2.855.490 tam giác (rất cao so với sàn 500k, cần LOD runtime). rice dE 8,2 PASS, IoU 0,870. Còn FAIL: cao/rộng, chưa có nhánh phụ ở gốc bông, lá chưa thêm cong ngoài/xoắn.

**lv1 v4 (2026-12-05, sau duyệt cận cảnh):** lá lại thành dải phẳng mỏng gập V (sửa lá ống), màu gradient 12 bước, ngọn nhọn, bông chín vàng ear v2, bỏ vệt nước trắng, bùn tròn mềm; 597.852 tam giác từ đá và rêu mượt hơn. review_asset PASS, rice dE 9,2. Còn: gốc khóm vẫn thấy gốc xanh xám dưới nước. File `struct_ruonglua_lv1_v4.forma/.glb`, review `design/assets/models/forma/review/struct_ruonglua_lv1/r2/`.

**lv2, lv3 lá dải phẳng (2026-12-05):** áp lá V mỏng gradient 12 bước cho lv2 (1.323.248 tam giác) và lv3 (2.860.506); gộp placement khóm thành một bộ inst mỗi biến thể (`clump_multi`) để không vượt giới hạn 4096 câu lệnh của Forma; sửa lỗi `build_ruong_tripo.sh` ghép nhầm GLB cũ khi Forma báo lỗi. Còn: mái/cột lều còn cam so với lúa vàng, cao/rộng lv3.

**lv1 v5 (2026-12-05):** lá hẹp hơn 25% và cong ngoài 30–50 độ, gốc lỗi gấp khúc là khung sweep không ổn định khi đường gần +z (nay sweep theo +x rồi xoay), ear v3 cho lúa non, khóm nâng sát mặt nước, sỏi bùn đổi cỡ. 660.572 tam giác, review PASS. lv2 (1.323.248) và lv3 (2.860.506) dựng lại với lá đã sửa khung. File `struct_ruonglua_lv1_v5.forma/.glb`, `struct_ruonglua_lv2_v3.glb`, `struct_ruonglua_lv3_v3.glb`.

**lv2 sửa theo duyệt (2026-12-05):** hạt bông nhám 0,88 hết lóe kim loại; cầu ván phóng (2,0 x 1,1 x 1,6) đặt vắt qua mương phải (0,585, -0,20); bờ ngoài và nền mương đổi sang đất bo tròn (bevel 0,035, cao 0,115) có tua rêu, đáy mương nâu đậm để nước hiện rõ. Còn lại: bờ ngoài vẫn là khối đất trơn, chưa có viền cỏ dày như concept; cầu chưa to bằng concept; lv1 giữ 660.572, lv2 1.323.248. File `struct_ruonglua_lv2_v3.glb`.

**lv2 vòng sau duyệt d0beb13 (2026-12-05):** lá nhám 0,95; cầu ván làm lại bằng 6 tấm ván xẻ + 2 thanh ngang, đặt lên bờ ngoài và mép bờ chính, nghiêng nhẹ; bỏ cọc góc ở lv2; bờ ngoài tuft rêu dày hơn (n=9), bevel 0,05, màu đất sáng hơn; cổ bùn dùng chung với lv1. Còn: bờ ngoài vẫn là tấm đất phẳng, chưa có hồ sơ mềm dốc xuống nước và một khối đất liền như concept. lv2 1.354.856 tam giác.

**lv1 v7 (2026-12-05):** cổ bùn nâng 3 mm trên mặt nước, lá có mảnh chồng 1,5% để giấu nắp khớp, cọc dày x1,3. 674.972 tam giác, review PASS. Còn: điểm trắng ở mép cổ bùn, dải màu mờ trên lá. File `struct_ruonglua_lv1_v7.forma/.glb`.

**lv2 r4 (2026-12-05):** `kit_dat_bac` (khối đất nền bo tròn cao 0,09 + sống nửa elip 9 điểm, gồm mép trước và phải); mương nâng bed 0,080, nước 0,112; màu cầu (0,80,0,70,0,54). 1.356.176 tam giác. review: IoU 0,865, wall 7,3/9,7, rice 7,8 PASS; cao/rộng -12,7% FAIL. File `struct_ruonglua_lv2_v3.glb`, review r4.

**lv3 r10 (2026-12-05):** lúa 10x10 khóm, cao hơn ~20% (cao/rộng -21,9% -> -16,3%), bỏ thảm rêu (14 cụm), sân đất dưới lều, vùng bỏ khóm rộng hơn. 4.013.718 tam giác. Chưa làm: đống rơm cao bằng lều, bù nhìn theo tỉ lệ, cọc góc, lớp màu lều trong spec.

**lv2 approved by orchestrator 2026-12-05, r7, exception: aspect (L footprint).** File `struct_ruonglua_lv2_v3.glb`, review `design/assets/models/forma/review/struct_ruonglua_lv2/r7/`.
- r12 (2026-12-05): ruộng lúa lv3 v4, 3.165.354 tam giác. Đống rơm cao 4 tầng (kit_dong_rom), mái lều dày + tua mép, trống 0,08 trước sân + khóm cạnh thấp 30%, viền đất trần ~6 chùm/cạnh, aspect INFO (chờ owner), hut/moss_rim INFO. IoU 0,830, Automatic PASS. lv2 dựng lại 1.438.720 (không đổi).
- Duyệt (2026-12-05): chủ dự án duyệt ruộng lúa lv1 v7 ("Oke anh thấy ok"), D-026: approved by owner, D-026. Câu hỏi chiều cao lúa lv3 vẫn mở.
