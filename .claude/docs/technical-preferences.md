# Technical Preferences

<!-- project.yaml at the repo root is the machine-readable source of truth for
     engine, specialists, naming, performance, platform, and testing.framework.
     This file is the human-readable LEGACY FALLBACK: agents and skills resolve
     each key from project.yaml first and fall back here only when the
     project.yaml key is absent. /setup-engine dual-writes both.
     Forbidden patterns and allowed libraries are NOT migrated — they live only
     in this file. Populated by /setup-engine; updated as decisions are made. -->

## Engine & Language

- **Engine**: Unity 6000.3.29f1 (6.3 LTS)
- **Language**: C#
- **Rendering**: URP 17.3 (`owner` 2026-12-05, D-012; ADR-0003)
- **Physics**: PhysX (3D)

## Input & Platform

<!-- Written by /setup-engine. Read by /ux-design, /ux-review, /test-setup, /team-ui, and /dev-story -->
<!-- to scope interaction specs, test helpers, and implementation to the correct input methods. -->

- **Target Platforms**: Web (WebGL, first), later PC (Steam macOS/Windows), Mobile (Google Play, App Store)
- **Input Methods**: Touch first (Input System 1.20.1, per VERSION.md); keyboard/mouse later for Steam
- **Primary Input**: Virtual joystick to walk, tap to harvest/select; landscape (`owner`, game brief Controls)
- **Gamepad Support**: None for now (Partial once PC release is planned)
- **Touch Support**: None for now (Full required before the mobile releases)
- **Platform Notes**: WebGL first: no threads, no blocking I/O, mind build size and memory. Mobile first, landscape (`owner` 2026-12-05). Player-facing text is Vietnamese and English from M1 (international market; ADR-0005 pending). Font: Be Vietnam Pro Regular/Thin (art bible §7).

## Naming Conventions

- **Classes**: PascalCase (e.g., `PlayerController`)
- **Variables**: public PascalCase; private _camelCase (e.g., `_moveSpeed`)
- **Signals/Events**: PascalCase `On<Event>`
- **Files**: PascalCase matching class (e.g., `PlayerController.cs`)
- **Scenes/Prefabs**: PascalCase
- **Constants**: PascalCase or UPPER_SNAKE_CASE (unverified against engine reference)

## Performance Budgets

> Nguồn: `docs/architecture/adr-0003-ngan-sach-hieu-nang-mobile.md` (Accepted 2026-12-05, 60 fps, D-012). Nhãn *(G)* = guessed, chờ spike giữa M1a và đo trên máy thật. Sửa số ở đây phải sửa ADR trước. Máy tham chiếu: Android tầm trung ~2021 (Snapdragon 6xx/7xx hoặc Helio G, 4 GB RAM, ASTC), iPhone 11/12.

- **Target Framerate**: 60 fps khi chơi (`owner`, D-012); 30 fps khi không chạm 30 s, ở màn thẻ, menu, vắng mặt, và khi bật "Tiết kiệm pin". Mục tiêu đo: trung bình ≥ 55 fps ở phút 15–20 của soak 20 phút.
- **Frame Budget**: p95 frame ≤ 16,7 ms; CPU main thread trung bình ≤ 10 ms, GPU ≤ 12 ms *(G)*. Cạnh ngắn tối đa 1080 px; `renderScale` 1,0 ở lô, 0,85 ở xóm, tự hạ về 0,7 nếu frame time vượt.
- **Draw Calls**: M1 một lô: SetPass ≤ 40, draw call (gồm bóng) ≤ 150, tam giác trên màn ≤ 400k (D-017). M2 xóm (≤ 8 người, 4 lô đủ chi tiết): SetPass ≤ 80, draw call ≤ 250, tam giác ≤ 600k (D-017) *(G)*.
- **Memory Ceiling**: M1: texture trong bộ nhớ ≤ 48 MB, RAM đỉnh ≤ 600 MB, tải lần đầu ≤ 120 MB. M2: texture ≤ 128 MB, RAM đỉnh ≤ 850 MB, tải lần đầu ≤ 180 MB. WebGL (sau): ≤ 40 MB nén lần đầu, unverified *(G)*.
- **Asset Budgets** (tam giác LOD0 / texture / vật liệu / xương): nhà chính lv1–3 6k/8k/10k, 1024, ≤ 2, LOD 3 mức · lô cố định ≤ 8k, 1024, ≤ 2, LOD 2 · công trình lv1–3 15k/20k/25k (D-017), 512, 1, LOD 2 · nhân vật chibi ≤ 4k, 512, 1, ≤ 40 xương · NPC ≤ 3,5k, 512, 1, ≤ 35 xương · vật nuôi ≤ 1,2k, 256, 1, ≤ 20 xương · đồ nhỏ 150–600, 256, 1. Không normal/metallic; cây cỏ alpha-clip, cấm alpha-blend.
- **Render (URP, Medium)**: Forward; bóng chỉ đèn mặt trời, 1 cascade, bản đồ 1024; không SSAO (AO bake); bloom tắt; MSAA 2x; tối đa 3 đèn thật trong khung nhìn (4 ở xóm).

## Testing

- **Framework**: NUnit (Unity Test Framework) — suggested, not yet installed
- **Minimum Coverage**: [TO BE CONFIGURED]
- **Required Tests**: Balance formulas, gameplay systems, networking (if applicable)

## Forbidden Patterns

<!-- Add patterns that should never appear in this project's codebase -->
- [None configured yet — add as architectural decisions are made]

## Allowed Libraries / Addons

<!-- Add approved third-party dependencies here -->
- [None configured yet — add as dependencies are approved]

## Architecture Decisions Log

<!-- Quick reference linking to full ADRs in docs/architecture/ -->
- ADR-0003 Ngân sách hiệu năng mobile, 60 fps (Accepted)
- ADR-0004 Lưu cục bộ M1 (Accepted)
- ADR-0005 Bản địa hoá VI/EN (Accepted)
- Chưa viết: ADR-0001 backend realtime, ADR-0002 đăng nhập, ADR-0006 nhập GLB

## Engine Specialists

<!-- Written by /setup-engine when engine is configured. -->
<!-- Read by /code-review, /architecture-decision, /architecture-review, and team skills -->
<!-- to know which specialist to spawn for engine-specific validation. -->

- **Primary**: unity-specialist
- **Language/Code Specialist**: unity-specialist (C# review — primary covers it)
- **Shader Specialist**: unity-shader-specialist (HLSL/Shader Graph; URP)
- **UI Specialist**: unity-ui-specialist (uGUI Canvas, legacy Text; UI Toolkit not used)
- **Additional Specialists**: unity-dots-specialist (not expected to be needed), unity-addressables-specialist (not in use)
- **Routing Notes**: Invoke primary for architecture and general C# review. Shader specialist for rendering/VFX. UI specialist for all interface code.

### File Extension Routing

<!-- Skills use this table to select the right specialist per file type. -->
<!-- If a row says [TO BE CONFIGURED], fall back to Primary for that file type. -->

| File Extension / Type | Specialist to Spawn |
|-----------------------|---------------------|
| Game code (.cs files) | unity-specialist |
| Shader / material files (.shader, .shadergraph, .mat) | unity-shader-specialist |
| UI / screen files (Canvas prefabs) | unity-ui-specialist |
| Scene / prefab / level files (.unity, .prefab) | unity-specialist |
| Native extension / plugin files (.dll, native plugins) | unity-specialist |
| General architecture review | Primary |
