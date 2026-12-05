# Unity 6.3 — Breaking Changes

Last verified: 2026-11-30
Source (all entries): https://docs.unity.com/en-us/engine/6000.3/manual/upgrade-guides/upgrade-guide-unity63.md (6.2 -> 6.3 only)

NOT SOURCEABLE this run: the 2022.3 -> 6000.0, 6000.0 -> 6000.1 and 6000.1 -> 6000.2 upgrade guides were not fetched. Treat any Unity 6.0-6.2 behavior as unverified.

## 6.2 -> 6.3 (items relevant to a Built-in / uGUI / WebGL project in bold)

| Area | Change |
|------|--------|
| Programming | **`[SerializeField]` now compile-errors on anything but fields.** For an auto-property backing field use `[field: SerializeField]`. |
| Web | Facebook Instant Games platform deprecated (not relevant; use the Web platform). |
| Entities / Scene | `Scene.handle` is now type `SceneHandle` (implicit int conversion); GI structs' `instanceID` fields are `EntityId`. Only precompiled DLLs need recompiling. |
| Graphics | URP Compatibility Mode removed (project uses Built-in, so not affected). Legacy ETC compressor removed (auto-updated). Experimental `AdditionalBakedProbes` removed, `CustomBake` obsolete. |
| Accessibility | `AccessibilityRole` is now a non-flags enum; role/state underlying type `int` -> `byte`. |
| UI Toolkit | USS parser stricter (invalid USS blocks import). Not relevant: this project uses uGUI. |
| Package Manager | `UPM_NPM_CACHE_PATH` env var unsupported; use `UPM_CACHE_ROOT`. |
| Android (later store release) | Gradle 8.13 -> 9.1.0, AGP 8.10.0 -> 9.0.0; new Player setting "App Category" (set to Game) replaces `PlayerSettings.Android.androidIsGame`; round/legacy icons deprecated (use adaptive). |
| Multiplayer, Ads, XR, Adaptive Performance, Search Index Manager | Changes exist but do not affect this project (see source). |
