# ADR-0006: Nhập model GLB vào Unity bằng glTFast

## Status
Accepted (chủ dự án uỷ quyền cho orchestrator quyết, 2026-12-05: "Em quyết what best luôn nhé"; `production/decisions.md` D-029)
## Date
2026-12-05
## Last Verified
2026-12-05
## Decision Makers
Orchestrator, được chủ dự án uỷ quyền. Khi cài gói (bước import thử M1a), phải ghi phiên bản thật vào `docs/engine-reference/unity/VERSION.md`.

## Summary
- Mọi model của dự án đều ra GLB: Forma xuất GLB, Tripo trả GLB (D-021, D-023). Vì vậy Unity nhập thẳng GLB bằng gói glTFast chính thức của Unity, `com.unity.cloud.gltfast`, nhập lúc ở editor (import thành asset).
- Không chuyển sang FBX bằng Blender: thêm một bước, dễ lệch vật liệu, và mỗi lần sửa model lại phải chuyển lại.
- Chưa thêm `com.unity.meshopt.decompress`. Pipeline đã gỡ nén meshopt của Tripo trước khi ghép (`tripo_unmeshopt.mjs`), nên GLB của dự án không dùng `EXT_meshopt_compression`. Gói này còn ở bản preview (0.x).

## Engine Compatibility
| Field | Value |
|-------|-------|
| **Engine** | Unity 6000.3.29f1, URP 17.3 |
| **Domain** | Asset pipeline |
| **Layer** | Foundation |
| **Knowledge Risk** | HIGH (VERSION.md) |
| **References Consulted** | glTFast docs: [installation 6.9](https://docs.unity3d.com/Packages/com.unity.cloud.gltfast@6.9/manual/installation.html), [changelog 6.15](https://docs.unity3d.com/Packages/com.unity.cloud.gltfast@6.15/changelog/CHANGELOG.html); [meshopt decompress 0.2](https://docs.unity3d.com/Packages/com.unity.meshopt.decompress@0.2/manual/index.html) |
| **Post-Cutoff APIs Used** | Chỉ dùng importer của gói, không gọi API. |
| **Verification Required** | (1) Bản glTFast mới nhất chạy được trên 6000.3.29f1: chọn bản ở Package Manager lúc cài, **chưa kiểm**. (2) Vật liệu glTF PBR ra shader URP đúng màu so với viewer chuẩn (`render_asset.py`): so 3 model đã duyệt (lúa lv1 v7, lúa lv2 r7, giàn mướp r10). (3) Instance của Forma (EXT_mesh_gpu_instancing, nếu Forma xuất) giữ được hay bị bung thành mesh riêng. (4) Thời gian import một model 3M tam giác. |

## ADR Dependencies
| Field | Value |
|-------|-------|
| **Depends On** | ADR-0003 (ngân sách hiệu năng: số tam giác lúc chạy quyết sau scene spike) |
| **Enables** | Roadmap M1a "Import thử vào Unity"; M1b lô dựng sẵn |

## Decision
1. Thêm `com.unity.cloud.gltfast` vào `Packages/manifest.json`. Làm ở bước import thử M1a, không làm trước.
2. GLB của dự án không được dùng nén meshopt. Nếu sau này cần (để giảm dung lượng tải xóm bạn bè ở M2), viết một ADR riêng rồi thêm `com.unity.meshopt.decompress`. Lý do: một người dùng đã gặp lỗi tải âm thầm khi file đòi extension này mà gói chưa được cài ([thảo luận Unity](https://discussions.unity.com/t/how-to-load-draco-compressed-gltfs-in-gltfast/1552913)).
3. Bản nguồn 500k tam giác trở lên (D-025) không đưa thẳng vào build. Bản chạy (LOD) quyết sau scene spike (ADR-0003, baseline-3d §4 bước 7).

## Alternatives
- **Blender CLI chuyển sang FBX** (skill `blender-cli`): thêm một bước và cần máy có Blender. Bị loại.
- **Tự viết importer:** tốn công, không có lợi gì thêm. Bị loại.

## Consequences
- Một gói mới; theo CLAUDE.md, việc thêm gói đã được chủ dự án uỷ quyền tại D-029.
- Nếu bước kiểm (2) lệch màu, sửa trong shader hoặc ánh sáng URP, không sửa màu model, vì model đã đúng với viewer chuẩn.
