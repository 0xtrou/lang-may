# Vendored skill

- Source: https://github.com/viettranx/3dviz-pro-max (`skills/3dviz-pro-max/`)
- Commit: d077e0e68915c25be8e71d74684d3144fd1c2aca (2026-09-11), MIT (see `LICENSE`)
- Vendored: 2026-11-30, unmodified. Reviewed before vendoring: no plugin hooks or MCP; scripts are local Python (catalog search, host probes, Blender locate). `capture.py` needs Playwright, which is **not installed**; don't install it without the owner's approval (dependency safety).
- Update: re-download a newer pinned commit, review `scripts/` again, and replace this folder.
- Used as a general 3D composition reference for Làng Mây scenes.
