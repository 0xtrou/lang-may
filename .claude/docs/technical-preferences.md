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

- **Target Framerate**: [TO BE CONFIGURED — set once WebGL baseline is measured]
- **Frame Budget**: [TO BE CONFIGURED]
- **Draw Calls**: [TO BE CONFIGURED]
- **Memory Ceiling**: [TO BE CONFIGURED]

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
