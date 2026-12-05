# Unity — Version Reference

Last verified: 2026-11-30

| Field | Value |
|-------|-------|
| **Engine Version** | Unity 6000.3.29f1 (Unity 6.3 LTS), changeset 96d2fe17529c |
| **Release date** | 2026-11-19 (per Unity's release API, checked by the project owner) |
| **Project Pinned** | 2026-11-30 |
| **Installed at pin time** | 6000.3.29f1 — editor directory `/Applications/Unity/Hub/Editor/6000.3.29f1/` and `Unity.app/Contents/MacOS/Unity` exist, and `ProjectSettings/ProjectVersion.txt` reads `6000.3.29f1 (96d2fe17529c)`. The editor's `-version` flag was NOT run (not permitted in this session). |
| **LLM Knowledge Cutoff** | Skill baseline: May 2025; Unity training data likely covers up to ~2022 LTS (2022.3) |
| **Risk Level** | HIGH — version is beyond LLM training data |
| **Render pipeline** | URP 17.3.0 (from the Multiplayer Third Person template) |
| **Platforms** | WebGL first; later Steam (macOS/Windows), Google Play, App Store |

## Post-cutoff timeline

| Version | Status | Source |
|---------|--------|--------|
| 2022.3 LTS | Within assumed training data | skill baseline |
| 6000.0 (Unity 6) | Beyond training data; details NOT SOURCED this run | — |
| 6000.1, 6000.2 | Beyond training data; details NOT SOURCED this run | — |
| 6000.3 (6.3 LTS) | Pinned. Upgrade-guide changes from 6.2 recorded in `breaking-changes.md` | https://docs.unity.com/en-us/engine/6000.3/manual/upgrade-guides/upgrade-guide-unity63.md |

## Packages in use

com.unity.netcode.gameobjects 2.14.0, com.unity.inputsystem 1.20.1, com.unity.cinemachine 3.1.7, com.unity.render-pipelines.universal 17.3.0, com.unity.services.multiplayer 2.4.1, com.unity.transport 2.7.4, com.unity.ugui 2.0.0. Not added yet: glTFast and meshopt.decompress (needed for the reused GLBs)
(from `Packages/manifest.json`; package APIs are NOT covered by this reference).

## Built-in Render Pipeline status

Unity's render-pipeline strategy page says Built-in is marked deprecated in Unity 6.5, still available in 6.7 LTS, supported at least until end of 2028 (2029 with Enterprise/Industry), and no removal date is set. It is therefore fine for 6.3 LTS. Source: https://unity.com/topics/render-pipelines-strategy-for-2026

## How agents must use this

Do not trust memory for any Unity 6 API. Read `deprecated-apis.md` and `breaking-changes.md` first; anything not listed there is unverified and must be checked against https://docs.unity.com/en-us/engine/6000.3/ before use.
