# ADR-0003: Ngân sách hiệu năng mobile và cài đặt URP
## Status
Accepted (chủ dự án duyệt 2026-12-05 với **60 fps**, D-012; URP chốt)
## Amendment 2026-12-05 (D-017)
Chủ dự án chọn mức C: công trình dựng toàn bằng hình khối (Forma) cho giống concept, không dùng thẻ alpha cho lá cỏ. Công trình 15k/20k/25k tam giác; trần tam giác cảnh M1 400k, M2 600k. Rủi ro: 12 ô lv3 ≈ 300k tam giác có thể không giữ 60 fps trên máy tham chiếu. Biện pháp, theo thứ tự: LOD1 ~35% cho ô xa camera, GPU instancing cho khóm lá lặp, đo ở scene spike giữa M1a. Nếu spike không đạt 60 fps, dừng sản xuất hàng loạt và hỏi chủ dự án: hạ ngân sách, hạ fps (đổi D-012) hay giảm số ô LOD0. Agent không tự chọn.
## Amendment 2026-12-05 (D-019)
Thay D-017. Ngân sách tam giác mọi object 3D lấy theo `design/assets/baseline-3d.md` §1 (công trình 30k/40k/50k, nhà 40k/50k/60k, nhân vật và NPC 15k với ≤ 60 xương…). Trần cảnh M1 1,0 triệu, M2 1,5 triệu tam giác *(G)*. SetPass, draw call, texture, vật liệu giữ nguyên. Rủi ro 60 fps cao: scene spike giữa M1a là cổng bắt buộc trước khi sản xuất hàng loạt; nếu không đạt thì hỏi chủ dự án.
## Amendment 2026-12-05 (D-020)
Tách **bản nguồn** (chất lượng, ví dụ công trình lv1 100k tam giác) và **bản runtime** (giảm lưới từ bản nguồn). Bảng ngân sách tài sản ở trên là ngân sách **runtime**; ngân sách bản nguồn ở `design/assets/baseline-3d.md` §1. Bản nguồn không vào build.
## Date
2026-12-05 (Last Verified: 2026-12-05)
## Decision Makers
technical-director (đề xuất); chủ dự án (quyết)
## Summary
Art bible §8 NOT ASSESSED vì chưa có ngân sách. ADR đặt **60 fps** (chủ dự án, D-012), ngân sách cảnh và tài sản cho M1 (một lô) và M2 (xóm), giữ texture 1024/512/256, URP nhẹ (bóng 1 cascade, AO bake, không SSAO, tilt-shift giả rẻ) và cách đo trên máy thật.
## Engine Compatibility
| Field | Value |
|-------|-------|
| **Engine** | Unity 6000.3.29f1, URP 17.3 |
| **Domain / Layer** | Rendering / Foundation |
| **Knowledge Risk** | HIGH (VERSION.md) |
| **References Consulted** | `VERSION.md`, `deprecated-apis.md`, `breaking-changes.md`, `current-best-practices.md`; art bible §2, §6, §8; GDD #2, #3; roadmap |
| **Post-Cutoff APIs Used** | Không có code. Mọi tên cài đặt URP 17 và API dưới đây: **unverified — check https://docs.unity.com/en-us/engine/6000.3/** |
| **Verification Required** | (1) Forward hay Forward+ rẻ hơn; giới hạn đèn phụ mỗi vật. (2) Renderer Feature theo Render Graph (docs nội bộ lệch: Compatibility Mode "bị gỡ ở 6.3" và "ngừng chạy ở 6.4"). (3) `renderScale` có đổi UI overlay không. (4) `targetFrameRate` + vSync trên Android/iOS. (5) WebGL: bộ nhớ, nén. |

> **Cần chủ dự án xác nhận:** CLAUDE.md và VERSION.md ghi URP 17.3, `technical-preferences.md` còn ghi Built-in. ADR **giả định URP** (đổi pipeline là việc toàn dự án, CLAUDE.md luật 4). Repo chưa có `Packages/manifest.json` để kiểm.
## ADR Dependencies
| Field | Value |
|-------|-------|
| **Depends On** | Không (số người ở xóm chờ ADR-0001; giả định N=8) |
| **Enables** | `/asset-spec`, M1a |
| **Blocks** | M1a vào (cần ≥ Proposed); M1b thoát và M2 (cần Accepted + số đã đo) |
| **Ordering Note** | Chạy "spike ngân sách" trước khi sản xuất hàng loạt |
## Context
### Problem Statement
Xóm realtime có nhiều lô × 12 ô × nhiều người; mỗi ô đổi độc lập nên không gộp mesh cả lô (art bible §8). Texture riêng, bóng realtime, tilt-shift, đèn dầu đều tốn trên mobile. Chưa có số nào để `/asset-spec` ghi.
### Constraints
- Mobile ngang trước; WebGL và Steam sau. Stylized, albedo vẽ tay, AO bake, vertex colour (art bible §6).
- `owner` đã chọn texture riêng 1024/512/256; LOD nhà 3, công trình và nhân vật 2, đồ nhỏ 1 (art bible §8).
- Không thêm package nếu chưa hỏi. *(G)* = guessed, chờ đo; *(T)* = tính từ công thức.
- Yêu cầu: GDD #2: 12 ô + 15 điểm đặt không đổi. GDD #3: 8 công trình × 3 cấp = 24 mô hình; 4 NPC ở M1 (12 ở M4). Ánh sáng chung cả xóm (art bible §2).
## Decision
### Máy tham chiếu *(G, chủ dự án xác nhận)*
Android tầm trung ~2021: Snapdragon 6xx/7xx hoặc Helio G, 4 GB RAM, Adreno 6xx/Mali-G5x, 1080p, ASTC. iOS: iPhone 11/12 (A13/A14), 4 GB. Máy thấp hơn rơi vào hạng Low, không cam kết số.
### Khung hình và độ phân giải
- **60 fps** khi chơi (`owner` D-012). p95 frame ≤ 16,7 ms; CPU main thread TB ≤ 10 ms, GPU ≤ 12 ms để chừa chỗ cho nhiệt *(G)*.
- Tiết kiệm pin: không chạm 30 s (chỉ xem vườn chạy) thì hạ 30 fps, chạm lại lên 60; màn thẻ, menu, vắng mặt 30 fps. Tuỳ chọn "Tiết kiệm pin" khoá 30 fps *(G)*.
- Cạnh ngắn tối đa 1080 px; `renderScale` 1,0 ở lô, 0,85 ở xóm, bộ theo dõi frame time tự hạ về 0,7 *(G)*. UI vẽ độ phân giải gốc.
- Ba hạng tự chọn theo RAM/GPU: **Low** (bóng blob, không tilt-shift, scale 0,7), **Medium = máy tham chiếu**, **High** (bóng 2 cascade, scale 1,0).
### Ngân sách cảnh *(G)*
| | M1 một lô | M2 xóm (≤ 8 người, 4 lô đủ chi tiết) |
|---|---|---|
| SetPass | ≤ 40 | ≤ 80 |
| Draw call (gồm bóng) | ≤ 150 | ≤ 250 |
| Tam giác trên màn | ≤ 1,0 triệu (D-019) | ≤ 1,5 triệu (D-019; lô khác LOD1/proxy) |
| Texture trong bộ nhớ | ≤ 48 MB | ≤ 128 MB |
| RAM tổng (đỉnh) | ≤ 600 MB | ≤ 850 MB |
| Tải lần đầu (mobile) | ≤ 120 MB | ≤ 180 MB |

Tải lần đầu chủ yếu là engine, âm thanh, font; mesh và texture chỉ vài MB. WebGL (sau): ≤ 40 MB nén lần đầu, **unverified**.
### Ngân sách tài sản *(G)* (tam giác LOD0)
| Tài sản | Tam giác | Texture | Vật liệu | Xương | LOD |
|---|---|---|---|---|---|
| Nhà chính lv1/lv2/lv3 | 40k/50k/60k (D-019) | 1024 | ≤ 2 | | 3 (100/40/12%) |
| Lô cố định (sân, lũy tre) | sân 30k, tre 15k/đoạn (D-019) | 1024 | ≤ 2 | | 2 |
| Công trình lv1/lv2/lv3 | 30k/40k/50k (D-019) | 512 | 1 | | 2 (LOD1 ~35%) |
| Nhân vật chibi chung | ≤ 15k (D-019) | 512 | 1 | ≤ 60 | 2 (LOD1 ~1,5k) |
| NPC con giáp | ≤ 15k (D-019) | 512 | 1 | ≤ 60 | 2 |
| Vật nuôi (gà, cá) | gà 5k, cá 3k (D-019) | 256 | 1 | ≤ 25 | 1 |
| Đồ nhỏ, trang trí | 150–600 | 256 | 1 | | 1 |

Quy tắc: albedo + AO bake chung một texture, không normal/metallic; skin ≤ 2 xương/đỉnh; tre và lá dùng alpha-clip, **cấm** alpha-blend cho cây cỏ (overdraw); mô hình công trình nằm trong chân ô.

**1024/512/256 vừa.** ASTC 6x6 ≈ 3,56 bit/px, có mip: 1024 ≈ 0,62 MB, 512 ≈ 0,16 MB, 256 ≈ 0,04 MB *(T)*. Lô đủ 12 ô lv3 + nhà + 5 nhân vật ≈ 10 MB; xóm 8 lô ≈ 60 MB, dưới trần. Nút thắt là **số vật liệu, SetPass, draw call**, không phải RAM. Giữ texture riêng; phương án atlas 256 của art bible §8 chỉ dùng nếu spike thất bại. Cần: một shader chung, một vật liệu mỗi mô hình (chỉ khác texture), SRP Batcher, GPU instancing cho đồ nhỏ và cây cỏ.
### LOD xóm
- Lô của mình và lô sát camera: LOD0. Lô khác: LOD1 > 25 m; LOD2 hoặc **proxy một mesh mỗi lô** > 50 m, dựng lại bất đồng bộ khi lô đổi, không mỗi khung *(G, spike kiểm)*.
- Nhân vật: ≤ 8 LOD0 trong 30 m; xa hơn LOD1, animation cập nhật thưa; > 60 m ẩn. Dùng `LODGroup`, tắt cross-fade; đồ nhỏ cull > 15 m.
### URP *(unverified, check https://docs.unity.com/en-us/engine/6000.3/)*
| Mục | Quyết định (Medium) |
|---|---|
| Đường render | Forward; thử Forward+ ở spike |
| Bóng | Chỉ đèn mặt trời; **1 cascade**, distance 25 m (lô) / 40 m (xóm); map 1024; soft shadow thấp. High: 2 cascade, 2048 |
| AO | **Không SSAO**; AO bake vào albedo và vertex colour (art bible §6) |
| HDR, depth/opaque texture | Tắt, trừ khi một pass cần |
| Hậu kỳ | Tonemap nhẹ + LUT nhỏ + vignette. **Bloom tắt** (ánh ấm đèn dùng quad additive) |
| MSAA | 2x ở Medium/High, tắt ở Low *(G)* |
| Đèn phụ đêm (art bible §2 f) | Tối đa **3 đèn thật** trong khung nhìn (4 ở xóm), không bóng, ≤ 2 đèn mỗi vật; đèn dầu/đèn bão còn lại là quad glow additive giả |

**Tilt-shift.** Gaussian DoF của volume tốn nhiều pass toàn màn, **không dùng**. A (mặc định Medium/High): một Renderer Feature blur 1/4 độ phân giải, trộn theo dải y của màn (mạnh hơn ở xóm, art bible §2 b), ≤ 1,0 ms GPU. B (Low, hoặc A vượt ngân sách): không blur, chỉ dải sương/haze và vignette. Viết theo Render Graph.
### Cách đo
- **Unity Profiler** trên development build chạy máy thật (CPU, Rendering, Memory). **Frame Debugger** qua player kết nối để đếm SetPass/draw call. GPU: Xcode GPU Capture/Metal HUD (iOS), Android GPU Inspector hoặc Arm Streamline/Snapdragon Profiler (công cụ ngoài, không thêm package). **Memory Profiler** là package chưa có: hỏi chủ dự án.
- Kịch bản: camera mặc định và thu phóng hết cỡ, 12 ô lv3; ngày, đêm 3 đèn, mưa; soak 20 phút. Mục tiêu: TB ≥ 55 fps ở phút 15–20; pin ≤ 20% / 30 phút ở độ sáng mặc định *(G)*. Sửa số trong ADR phải kèm số đo.
### Kiểm theo milestone
| Mốc | Kiểm |
|---|---|
| M1a giữa (**spike**) | Nhà lv3 + 12 công trình lv3 + chibi + 4 NPC trên 1 Android + 1 iOS, đạt cột M1 |
| M1a thoát | Mỗi tài sản đạt bảng tài sản (script kiểm import) |
| M1b thoát | Build thật 1 Android + 1 iOS tầm trung đạt cột M1 + soak 20 phút (roadmap) |
| M2 vào / thoát | Vào: spike xóm 6 lô + 8 nhân vật bot (chưa cần netcode) đạt cột M2. Thoát: đo lại với người chơi thật |
### Hệ quả cho `/asset-spec`
Mỗi spec ghi tam giác, texture, vật liệu, xương, LOD theo bảng; chung shader; Tripo phải giảm lưới trước khi nhập; không normal map. Spec vượt ngân sách bị trả lại.
## Alternatives Considered
- **30 fps** (đề xuất ban đầu của agent): mát máy, đỡ pin. Chủ dự án chọn 60 fps (D-012); giữ 30 fps cho lúc không chạm và tuỳ chọn tiết kiệm pin.
- **SSAO + DoF volume chuẩn:** đẹp hơn nhưng nhiều pass toàn màn; AO đã bake. Loại ở Medium, có thể bật ở High nếu đo cho phép.
- **Atlas 256 + vertex colour toàn bộ:** ít vật liệu nhất, nhưng `owner` đã chọn texture riêng và RAM đủ. Giữ làm dự phòng.

## Consequences
- **Positive:** số đo được, có cổng mỗi milestone; giữ texture `owner` chọn; vẫn có bóng và đèn dầu.
- **Negative:** không SSAO, bloom, DoF thật nên mất độ sâu; bóng 1 cascade có thể lộ khi zoom xa; proxy lô tốn công; mô hình phải theo ngân sách chặt.
## Risks
- Số *(G)* sai nhiều: spike giữa M1a, sửa ADR (đổi chuẩn texture là mục `owner` của art bible §8, cần D-xxx).
- Vật liệu/SetPass ở xóm vượt: proxy lô, instancing, giảm số người LOD0.
- Nóng máy: soak 20 phút, tự hạ `renderScale`. API URP 17/Render Graph chưa kiểm: đọc docs trước khi viết Renderer Feature.
## GDD Requirements Addressed
| GDD | Requirement | Cách giải |
|---|---|---|
| `lo-nha-va-o-dat.md` | 12 ô + 15 điểm đặt cố định, mỗi ô đổi độc lập | Ngân sách tính theo 12 ô lv3; LOD và proxy theo lô |
| `danh-muc-cong-trinh.md` | 8 công trình × 3 cấp | Tam giác theo cấp; 24 mô hình, vài MB texture |
| Art bible §2, §8 | Nắng realtime, đèn dầu, tilt-shift; texture 1024/512/256 | Mục URP; phép tính texture |
## Performance Implications
- **CPU**: ≤ 10 ms/khung ở 60 fps. **Memory**: ≤ 600 MB (M1), ≤ 850 MB (M2). **Load Time**: đo ở M1b. **Network**: ADR-0001.
## Migration Plan and Validation Criteria
Chưa có code render. Lập URP Asset ba hạng, một shader chung, scene spike. **Rollback plan:** nới số bằng ADR bổ sung hoặc Superseded; atlas 256 nếu vật liệu vượt. **Đúng khi:** đạt cột M1 trên máy tham chiếu ở M1b, cột M2 ở M2; soak không dưới 55 fps; không tài sản nào bị trả lại vì vượt ngân sách sau M1a.
## Related
- `design/art/art-bible.md` §2, §6, §8 (cập nhật khi ADR Accepted); `production/roadmap.md`
- GDD `lo-nha-va-o-dat.md`, `danh-muc-cong-trinh.md`; ADR-0001 (số người ở xóm), ADR-0004, ADR-0006 (GLB)
