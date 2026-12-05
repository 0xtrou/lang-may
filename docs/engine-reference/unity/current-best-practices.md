# Unity 6.3 — Current Best Practices (project-relevant)

Last verified: 2026-11-30

Only items traced to a fetched source are stated as fact; everything else is labeled.

## Sourced
- Built-in Render Pipeline remains supported through the 6.3 LTS lifecycle; Unity does not recommend it for new titles and says existing projects should start planning a move to a Scriptable Render Pipeline. Decide on URP migration before Unity 6.5+. (https://unity.com/topics/render-pipelines-strategy-for-2026)
- Use `[field: SerializeField]` for serialized auto-properties; `[SerializeField]` on non-fields is a compile error in 6.3. (6.3 upgrade guide)
- For the later Android release: set App Category to Game, use adaptive icons, expect Gradle 9.1.0 / AGP 9.0.0. (6.3 upgrade guide)

## NOT SOURCEABLE this run
- WebGL ("Web platform") build settings, compression (Brotli/Gzip/Decompression Fallback), memory limits, threading, and mobile-browser support in 6.3: not fetched. Consult https://docs.unity.com/en-us/engine/6000.3/manual/platform-specific/webgl.md before the first WebGL build.
- glTFast + meshopt on WebGL (package docs): not fetched.
- Headless build/test CLI flags for 6.3: only the skill's own notes (verified there on 6000.3.23f1) apply: `-buildTarget` alone builds nothing; Edit Mode tests via `-runTests -testPlatform EditMode`. For WebGL a custom `-executeMethod` build script is needed (none exists yet).
