# Unity 6.3 — Deprecated APIs

Last verified: 2026-11-30

## Sourced (Unity 6.3 upgrade guide)

Source: https://docs.unity.com/en-us/engine/6000.3/manual/upgrade-guides/upgrade-guide-unity63.md

| Don't use | Use instead |
|-----------|-------------|
| `AccessibilityNode.selected` | `AccessibilityNode.invoked` |
| `PlayerSettings.Android.androidIsGame` (obsolete) | Player setting "App Category" = Game |
| `UPM_NPM_CACHE_PATH` env var | `UPM_CACHE_ROOT` |
| URP Compatibility Mode / `URP_COMPATIBILITY_MODE` define (stops working in 6.4) | URP Render Graph (not applicable: project is Built-in) |
| Experimental `CustomBake` lightmapping API (obsolete) | `LightTransport.IProbeIntegrator` |
| Built-in Render Pipeline | Still supported in 6.3; Unity marks it deprecated starting 6.5 (https://unity.com/topics/render-pipelines-strategy-for-2026) |

## UNVERIFIED — recalled from training, not checked this run

Do not rely on these without confirming at https://docs.unity.com/en-us/engine/6000.3/script-reference/ . They are listed because the codebase may hit them; each is a hypothesis.

| Hypothesis | Why it matters here |
|------------|---------------------|
| `Object.FindObjectsOfType` / `FindObjectOfType` deprecated in favor of `FindObjectsByType` / `FindFirstObjectByType` (Unity 2023+/6) | scripts that look up objects |
| `Rigidbody.velocity` / `angularVelocity` renamed `linearVelocity` / `angularVelocity` in Unity 6 (`velocity` obsolete) | physics-driven objects |
| `Rigidbody.drag` -> `linearDamping`, `angularDrag` -> `angularDamping` in Unity 6 | same |
| Object instance IDs moving to `EntityId` (6.2/6.3; `GetInstanceID()` int still convertible) | only if code stores IDs |
| The legacy Input Manager (`UnityEngine.Input`) still works only while Active Input Handling is "Input Manager (Old)" or "Both"; the Input System package is the default for new Unity 6 projects | this project relies on legacy input — confirm Player setting |
| WebGL: legacy `Text` (uGUI) needs the font to contain Vietnamese glyphs; dynamic fonts work but are not verified for WebGL size | Be Vietnam Pro font |
