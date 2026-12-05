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

Pipeline: `design/assets/models/forma/gen_ruonglua.py N [full|green|ready]` sinh `struct_ruonglua_lvN_gen.forma`, `npx forma-3d eval --scene --strict --critique` ra `.glb` (forma-3d 0.4.5, cài trong scratchpad, không vào dự án). Xem bằng `preview_view_zoom.html` (bản của `preview_view.html`, camera xa hơn cho cấp cao) qua Playwright + three.js. Renderer của Forma không dùng để chấm thẩm mỹ. Không dùng Tripo.

| Cấp | Tam giác LOD0 (base + rice_green) | Ngân sách | `ready_overlay` | Ghi chú hình |
|---|---|---|---|---|
| lv1 | 1.668 | ≤ 2.500 | 144 | Tường đất, nắp cỏ, nước, 36 cụm lúa non thẳng hàng, cọc tre có đốt và dây buộc |
| lv2 | 1.856 | ≤ 3.500 | 144 | Bờ cao hơn, mương dẫn nước với cầu ván tre phẳng, gàu đan treo trên giá ba chân tre |
| lv3 | 1.994 | ≤ 5.000 | 144 | Lúa cao hơn, chòi canh mái rạ, ụ rơm, bù nhìn đội nón, giữ cọc tre |

Tất cả part WT=ok, NM=0 (`--strict`). Hierarchy glTF: `struct_ruonglua_lvN` → `base` (nhóm các mesh dat, bo, co, bun, nuoc, coc, tuft...), `rice_green` (instance lá), `ready_overlay` (bông chín `#E2B23A`), `fx_anchor` (hộp 2 cm, cao 0,3 m). Pivot tâm chân ô, z = 0 (Forma Z-up, GLB tự đổi sang Y-up).

Vòng lặp lv1: 4 vòng (nháp phẳng và thưa → tường đất + nắp cỏ → lúa quá rậm → lúa thưa thẳng hàng, bỏ bậc thềm). lv2 và lv3: 3 vòng (lỗi `rot` quay quanh gốc toạ độ làm chân tripod và mái chòi văng ra; sửa bằng dựng ở gốc, xoay, rồi `move`; cầu ván thò ngoài ô, đã rút ngắn).

Chấm so với ảnh concept (tự chấm, chưa có mắt chủ dự án):
- Đạt: khối vát tròn, tường đất có nắp cỏ, nước thấy được, lúa thẳng hàng, cọc tre có đốt, ba cấp khác nhau ở bóng dáng 64 px (`preview/silhouette_64px.png`), không chữ.
- Chưa đạt: mặt nước phẳng màu xám xanh (ảnh concept có gợn và phản chiếu), tường đất không có vân đá cục, màu phẳng không có AO bake và vertex colour mask gió (chưa làm), lv1 và lv2 chỉ khác nhau nhẹ ở 64 px (lv2 chỉ có giá ba chân), cầu ván và gàu là đoán hình `[unsourced — stylized]`.
- Chưa làm: UV và texture 512, vertex colour, LOD1, FBX (cần Blender), 7 clip animation, material `LM/StylizedLit`, CH-ERA trên ảnh chụp model.

Ảnh xem trước: `design/assets/models/forma/preview/` (`contact_iso_3levels.png` là bảng 3 cấp × xanh/chín).
