# ADR-0003: Ngân sách hiệu năng mobile và cài đặt URP

## Status
Proposed (chủ dự án phải duyệt; chỉ chủ dự án hoặc technical-director theo xác nhận của chủ dự án được chuyển sang Accepted)
## Date
2026-12-05
## Last Verified
2026-12-05
## Decision Makers
technical-director (đề xuất); chủ dự án (quyết)

## Summary
Art bible §8 NOT ASSESSED vì chưa có ngân sách. ADR đặt 30 fps, ngân sách cảnh và tài sản cho M1 (một lô) và M2 (xóm), texture 1024/512/256 giữ nguyên, URP nhẹ (bóng 1 cascade, AO bake, không SSAO, tilt-shift giả rẻ) và cách đo trên máy thật.

## Engine Compatibility
| Field | Value |
|-------|-------|
| **Engine** | Unity 6000.3.29f1, URP 17.3 |
| **Domain** | Rendering |
| **Layer** | Foundation |
| **Knowledge Risk** | HIGH (VERSION.md) |
| **References Consulted** | `VERSION.md`, `deprecated-apis.md`, `breaking-changes.md`, `current-best-practices.md`; art bible §2, §6, §8; GDD #2, #3; roadmap |
| **Post-Cutoff APIs Used** | Không code mới. Mọi tên cài đặt URP 17 và API dưới đây là **unverified — check https://docs.unity.com/en-us/engine/6000.3/** |
| **Verification Required** | (1) URP 17.3: Forward hay Forward+ rẻ hơn trên máy tham chiếu; giới hạn đèn phụ mỗi vật. (2) Custom Renderer Feature phải viết theo Render Graph (docs ghi Compatibility Mode bị gỡ ở 6.3 và "ngừng chạy ở 6.4": hai nguồn nội bộ lệch nhau). (3) `renderScale` có ảnh hưởng UI overlay không. (4) `Application.targetFrameRate` + vSync trên Android và iOS. (5) WebGL: bộ nhớ, nén, URP. |

> **Lệch cần chủ dự án xác nhận:** CLAUDE.md và VERSION.md ghi URP 17.3, nhưng `technical-preferences.md` còn ghi Built-in. ADR này **giả định URP**. Đổi pipeline là thay đổi toàn dự án (CLAUDE.md luật 4). Chưa có `Packages/manifest.json` trong repo để kiểm.

## ADR Dependencies
| Field | Value |
|-------|-------|
| **Depends On** | Không (số người thấy nhau ở M2 chờ ADR-0001, đang giả định N=8) |
| **Enables** | `/asset-spec`, M1a, ADR render/shader sau này |
| **Blocks** | M1a (vào: ít nhất Proposed); M1b thoát và M2 (cần Accepted + số đã đo) |
| **Ordering Note** | Phải chạy "spike ngân sách" (xem Migration Plan) trước khi sản xuất hàng loạt |

## Context
### Problem Statement
Xóm realtime có nhiều lô × 12 ô × nhiều người, mỗi ô đổi độc lập nên không gộp mesh cả lô (art bible §8). Texture riêng, bóng realtime, tilt-shift, đèn dầu đều tốn trên mobile. Chưa có con số nào để `/asset-spec` ghi.

### Constraints
- Mobile ngang trước; WebGL và Steam sau. Phong cách stylized, albedo vẽ tay, AO bake, vertex colour (art bible §6).
- Chủ dự án đã chọn texture riêng 1024/512/256 và LOD nhà 3, công trình và nhân vật 2, đồ nhỏ 1 (art bible §8).
- Không thêm package nếu chưa hỏi chủ dự án. Mọi số: *(guessed)* cho tới khi đo; số "tính" là suy ra bằng công thức.

### Requirements
- GDD #2: 12 ô + 15 điểm đặt không đổi. GDD #3: 8 công trình × 3 cấp = 24 mô hình, 4 con giáp NPC ở M1 (12 ở M4), vật nuôi.
- Ánh sáng chung cả xóm (art bible §2): nắng, chiều tà, đêm đèn dầu, mưa.

## Decision
**Quy ước:** *(G)* = guessed, chờ đo. *(T)* = tính.

### Máy tham chiếu *(G, chủ dự án xác nhận)*
Android tầm trung ~2021: SoC Snapdragon 6xx/7xx hoặc Helio G, 4 GB RAM, GPU Adreno 6xx/Mali-G5x, ASTC, 1080p. iOS: iPhone 11/12 (A13/A14), 4 GB. Máy thấp hơn: hạng Low (bên dưới), không cam kết số.

### Khung hình và độ phân giải
- **30 fps** khi chơi (idle game, nhiệt và pin hơn mượt). Frame p95 ≤ 33,3 ms; CPU main thread trung bình ≤ 14 ms, GPU ≤ 18 ms (chừa ~45% để máy không nóng) *(G)*.
- Tuỳ chọn "Mượt" 60 fps cho máy mạnh, không nằm trong cổng ngân sách. Màn thẻ, menu, vắng mặt: hạ 20 fps *(G)*.
- Cạnh ngắn render tối đa 1080 px; `renderScale` 1,0 ở lô, 0,85 ở xóm; bộ theo dõi frame time tự hạ về 0,7 *(G)*. UI vẽ ở độ phân giải gốc.
- Ba hạng tự chọn theo RAM/GPU: **Low** (không bóng realtime, bóng blob; không tilt-shift; scale 0,7), **Medium = máy tham chiếu**, **High** (bóng 2 cascade, scale 1,0).

### Ngân sách cảnh *(G)*
| | M1 một lô | M2 xóm (≤ 8 người thấy nhau, 4 lô đủ chi tiết) |
|---|---|---|
| SetPass | ≤ 60 | ≤ 120 |
| Draw call tổng (gồm bóng) | ≤ 200 | ≤ 400 |
| Tam giác trên màn | ≤ 150k | ≤ 400k |
| Texture trong bộ nhớ | ≤ 48 MB | ≤ 128 MB |
| RAM tổng (tại đỉnh, 4 GB máy) | ≤ 600 MB | ≤ 850 MB |
| Tải lần đầu (mobile) | ≤ 120 MB | ≤ 180 MB |

Tải lần đầu phần lớn là engine, âm thanh, font; mesh và texture chỉ vài MB (xem bên dưới). WebGL (sau): ≤ 40 MB nén cho lần tải đầu; chưa kiểm, **unverified**.

### Ngân sách tài sản *(G)* (tam giác LOD0)
| Tài sản | Tam giác | Texture | Vật liệu | Xương | LOD |
|---|---|---|---|---|---|
| Nhà chính lv1 / lv2 / lv3 | 6k / 8k / 10k | 1024 | ≤ 2 | | 3 (100% / 40% / 12%) |
| Lô cố định (sân, lũy tre, nền) | ≤ 8k | 1024 | ≤ 2 | | 2 |
| Công trình lv1 / lv2 / lv3 | 2,5k / 3,5k / 5k | 512 | 1 | | 2 (LOD1 ~35%) |
| Nhân vật chibi chung | ≤ 4k | 512 | 1 | ≤ 40 | 2 (LOD1 ~1,5k) |
| NPC con giáp | ≤ 3,5k | 512 | 1 | ≤ 35 | 2 |
| Vật nuôi (gà, cá) | ≤ 1,2k | 256 | 1 | ≤ 20 | 1 |
| Đồ nhỏ, trang trí (`prop`, `deco`) | 150–600 | 256 | 1 | | 1 |

Quy tắc: albedo + AO bake trong một texture, không normal/metallic map; skin weights ≤ 2 xương/đỉnh; cây tre, lá dùng alpha-clip, **cấm** alpha-blend cho cây cỏ (overdraw); mỗi mô hình công trình nằm trong chân ô.

**Texture 1024/512/256 vừa:** ASTC 6x6 ≈ 3,56 bit/px, có mip: 1024 ≈ 0,62 MB, 512 ≈ 0,16 MB, 256 ≈ 0,04 MB *(T)*. Một lô đủ 12 ô lv3 + nhà + 5 nhân vật ≈ 10 MB, xóm 8 lô ≈ 60 MB, còn dưới trần. Nút thắt thật là **số vật liệu, SetPass và draw call**, không phải bộ nhớ. Vì vậy giữ texture riêng; **chưa cần** phương án dự phòng atlas 256 của art bible §8, trừ khi spike thất bại. Cái cần: một shader chung, một vật liệu cho mỗi mô hình (khác nhau chỉ ở texture), SRP Batcher, GPU instancing cho đồ nhỏ và cây cỏ dùng chung vật liệu.

### LOD xóm
- Lô của mình và lô sát camera: LOD0. Lô còn lại ở xóm: LOD1 > 25 m, LOD2 hoặc **proxy một mesh mỗi lô** > 50 m. Proxy dựng lại một lần khi lô đổi (hiếm, bất đồng bộ), không dựng mỗi khung *(G, spike kiểm)*.
- Nhân vật: ≤ 8 LOD0 trong 30 m; xa hơn LOD1 và animation cập nhật thưa; > 60 m ẩn, giữ bóng người trên bản đồ.
- Dùng `LODGroup`, tắt cross-fade. Culling theo khoảng cách cho đồ nhỏ (< 15 m).

### URP *(unverified, check https://docs.unity.com/en-us/engine/6000.3/)*
| Mục | Quyết định (Medium) |
|---|---|
| Đường render | Forward; thử Forward+ ở spike |
| Bóng | Chỉ đèn mặt trời; **1 cascade**, distance 30 m (lô) / 45 m (xóm); map 1024; soft shadow thấp; High: 2 cascade, 2048 |
| AO | **Không SSAO.** AO bake vào albedo và vertex colour (art bible §6); bóng blob cho nhân vật ở Low |
| HDR, depth/opaque texture | Tắt, trừ khi một pass cần (tilt-shift giả dùng bản copy màu) |
| Hậu kỳ | Chỉ tonemap nhẹ + LUT nhỏ + vignette. **Bloom tắt** (ánh ấm của đèn dùng quad additive) |
| MSAA | 2x ở Medium và High, tắt ở Low *(G)* |
| Đèn phụ đêm (art bible §2 f) | Tối đa **4 đèn thật** trong khung nhìn (6 ở xóm), không bóng, mỗi vật ≤ 2 đèn. Đèn dầu, đèn bão còn lại là quad glow additive giả |

**Tilt-shift:** Gaussian DoF của volume tốn nhiều pass toàn màn trên mobile, **không dùng**. Phương án A (mặc định Medium/High): một Renderer Feature, blur 1/4 độ phân giải, trộn theo dải y của màn hình (mạnh hơn ở xóm, art bible §2 b), ngân sách ≤ 1,5 ms GPU. Phương án B (Low, hoặc A vượt ngân sách): không blur, chỉ dải sương/haze và vignette; FOV thấp và saturation giữ chất sa bàn. Renderer Feature phải theo Render Graph (kiểm bằng docs).

### Cách đo
- **Unity Profiler** trên development build chạy trên máy thật (CPU, Rendering, Memory module có sẵn). **Frame Debugger** qua player kết nối để đếm SetPass/draw call. **Xcode GPU Frame Capture/Metal HUD** (iOS); **Android GPU Inspector hoặc Arm Streamline/Snapdragon Profiler** (Android): GPU time, băng thông *(công cụ ngoài, không thêm package)*. **Memory Profiler** là package, chưa có: hỏi chủ dự án trước.
- Kịch bản chuẩn: camera mặc định + thu phóng hết cỡ, 12 ô lv3, ban ngày, đêm 4 đèn, mưa; soak 20 phút để đo nhiệt và pin. Mục tiêu: không rơi dưới 28 fps trung bình trong phút 15–20; pin ≤ 15% / 30 phút ở độ sáng mặc định *(G)*.
- Mỗi lần sửa số trong ADR này phải kèm ảnh chụp số đo.

### Kiểm theo milestone
| Mốc | Kiểm |
|---|---|
| M1a vào | ADR Proposed |
| M1a giữa (**spike**) | Nhà lv3 + 12 công trình lv3 + chibi + 4 NPC trên 1 Android + 1 iOS: đạt cột M1 |
| M1a thoát | Mỗi tài sản đạt bảng tài sản (kiểm bằng script import) |
| M1b thoát | Build thật trên 1 Android + 1 iOS tầm trung, đạt cột M1 và soak 20 phút (roadmap) |
| M2 vào | Spike xóm: 6 lô + 8 nhân vật di chuyển (bot giả, chưa cần netcode), đạt cột M2 |
| M2 thoát | Đo lại với người chơi thật |

### Hệ quả cho `/asset-spec`
Mỗi spec phải ghi: tam giác, texture, số vật liệu, xương, LOD theo bảng trên; vật liệu dùng chung shader; Tripo phải giảm lưới trước khi nhập; không có normal map. Spec vượt ngân sách bị trả lại.

## Alternatives Considered
### Alternative 1: 60 fps
Mượt hơn khi đi bộ và xoay camera, nhưng gấp đôi tải GPU/CPU, nóng và hao pin hơn nhiều cho game idle. Loại; giữ làm tuỳ chọn.
### Alternative 2: SSAO + DoF volume chuẩn
Đẹp hơn, nhưng tốn băng thông và nhiều pass toàn màn; AO đã bake. Loại ở Medium; có thể bật ở hạng High khi đo cho phép.
### Alternative 3: Atlas 256 + vertex colour cho tất cả
Ít vật liệu nhất, nhưng chủ dự án đã chọn texture riêng và phép tính cho thấy bộ nhớ vẫn đủ. Giữ làm dự phòng.

## Consequences
### Positive
Số đo được, có cổng ở mỗi milestone; giữ chất lượng texture chủ dự án chọn; bóng và đèn dầu vẫn có.
### Negative
Không SSAO, bloom, DoF thật: mất một phần độ sâu; bóng 1 cascade có thể lộ ở zoom xa; proxy lô tốn công dựng; mọi mô hình phải theo ngân sách chặt.
### Neutral
Ba hạng chất lượng thêm công kiểm thử.

## Risks
- Số *(G)* sai nhiều: spike giữa M1a, được phép sửa ADR (ghi D-xxx nếu đổi chuẩn texture, vì art bible §8 là `owner`).
- Số vật liệu và SetPass ở xóm vượt: proxy lô, instancing, giảm số người LOD0.
- Nóng máy: soak 20 phút, tự hạ `renderScale`.
- API URP 17 và Render Graph chưa kiểm: đọc docs trước khi viết Renderer Feature.

## GDD Requirements Addressed
| GDD | Requirement | Cách giải |
|---|---|---|
| `lo-nha-va-o-dat.md` | 12 ô + 15 điểm đặt cố định, mỗi ô đổi độc lập | Ngân sách tính theo 12 ô lv3; LOD và proxy theo lô |
| `danh-muc-cong-trinh.md` | 8 công trình × 3 cấp | Tam giác theo cấp; 24 mô hình, vài MB texture |
| Art bible §2, §8 | Nắng realtime, đèn dầu, tilt-shift; texture 1024/512/256 | Mục URP; phép tính bộ nhớ texture |

## Performance Implications
- **CPU**: ≤ 14 ms/khung ở 30 fps. **Memory**: ≤ 600 MB (M1), ≤ 850 MB (M2). **Load Time**: chưa đặt (đo ở M1b). **Network**: ADR-0001.

## Migration Plan
Chưa có code render. Lập URP Asset ba hạng, một shader chung, scene spike. **Rollback plan:** nới số bằng ADR bổ sung hoặc Superseded; phương án atlas 256 (art bible §8) nếu vật liệu vượt.

## Validation Criteria
Đạt cột M1 trên máy tham chiếu ở M1b và cột M2 ở M2; soak không tụt dưới 28 fps; không tài sản nào bị trả lại vì vượt ngân sách sau M1a.

## Related
- `design/art/art-bible.md` §2, §6, §8 (cần cập nhật khi ADR Accepted)
- `design/gdd/lo-nha-va-o-dat.md`, `design/gdd/danh-muc-cong-trinh.md`, `production/roadmap.md`
- ADR-0001 (số người trong xóm), ADR-0006 (GLB, glTFast), ADR-0004
