---
name: unity-cli
description: Install, license-check, create, compile, script and build Unity projects headlessly on gumpbox-dev (Unity Hub CLI + Unity -batchmode). Use for any Unity editor install, batchmode compile check, -executeMethod scene build, or WebGL build without the GUI.
---

# Unity from the command line (gumpbox-dev, macOS arm64)

Verified 2026-11-30 with Unity Hub 3.22.3 and editor 6000.3.29f1. Re-verify versions before relying on them.

## Paths

- Hub: `/Applications/Unity Hub.app/Contents/MacOS/Unity Hub` (Homebrew cask `unity-hub`, signed by Unity Technologies SF, team 9QW8UQUTAA)
- Editors: `/Applications/Unity/Hub/Editor/<version>/Unity.app/Contents/MacOS/Unity`
- License: `~/Library/Unity/licenses/UnityEntitlementLicense.xml`. The owner signs in to Hub and activates Personal; **never** type Unity credentials.

## Find the current LTS (no auth)

```bash
curl -s "https://services.api.unity.com/unity/editor/release/v1/releases?limit=5&order=RELEASE_DATE_DESC&stream=LTS&platform=MAC_OS&architecture=ARM64" \
 | python3 -c 'import json,sys;[print(r["version"],r["shortRevision"],r["releaseDate"]) for r in json.load(sys.stdin)["results"]]'
```

## Install an editor + module (run in background, ~5–15 min)

```bash
"/Applications/Unity Hub.app/Contents/MacOS/Unity Hub" -- --headless install \
  --version <ver> --changeset <shortRevision> --module webgl --architecture arm64
```
After the install, **quit the Hub GUI it leaves running**: `osascript -e 'quit app "Unity Hub"'` (owner asked for it to be closed on 2026-11-30).
Add modules later: `... -- --headless install-modules --version <ver> --module <id>`.

## Batchmode rules

- **Always `run_in_background: true`; never `sleep`-poll.** You get notified on exit.
- Exit code ≠ 0 → read the `-logFile`. Grep: `error CS`, `Compilation failed`, `Exception`, `Licens`.
- Only ONE Unity process per project. A second one fails with "another Unity instance is running".
- The log line `[Licensing::Module] Error: Access token is unavailable` appears even when the Personal entitlement works; batchmode still exits 0. Treat it as harmless unless the run aborts.

```bash
U=/Applications/Unity/Hub/Editor/6000.3.29f1/Unity.app/Contents/MacOS/Unity
# create
$U -batchmode -nographics -quit -createProject <abs>/MyProj -logFile <abs>/create.log
# compile check (opening the project compiles scripts)
$U -batchmode -nographics -quit -projectPath <abs>/MyProj -logFile <abs>/compile.log
# run editor code (static method; call EditorApplication.Exit(code) yourself for builds)
$U -batchmode -nographics -quit -projectPath <abs>/MyProj -executeMethod Ns.Class.Method -logFile <abs>/run.log
```

## Traps (seen on this VM)

- **Case-insensitive APFS**: a repo-root `assets/` folder *is* Unity's `Assets/`. Either keep the Unity project in a subfolder and anchor `.gitignore` rules to it, or (Eastern Adventure) keep Unity at the repo root and never create a root `assets/` folder: asset records live in `asset-pipeline/`.
- A dot-folder like `.tmp/` inside the project triggers ".tmp is not a valid directory name". Put scratch outside the Unity project folder.
- Tripo GLBs use `EXT_meshopt_compression`: add `com.unity.cloud.gltfast` + `com.unity.meshopt.decompress` (both official; check versions at `https://packages.unity.com/<name>`).
- "Made with Unity" splash: set `PlayerSettings.SplashScreen.show = false` and `showUnityLogo = false` in the build script (owner requirement, ADR-0006).
- For a plain static server, set WebGL `compressionFormat = Disabled`.
- **Never put `Hidden/Internal-Colored` (or any shader from `Library/unity default resources`) in GraphicsSettings → Always Included Shaders.** The player build fails with `Assertion failed on expression: 'm_LockCount == 0'` → `Failed to write file: …/unity_builtin_extra`. The real cause is further down the log: "An asset is marked with HideFlags.DontSave but is included in the build". Grep for `DontSave` first.
- **`[RequireComponent(typeof(X))]` + an explicit `AddComponent<X>()` = two X components.** Editor builders must get-or-add (`if (go.GetComponent<X>() == null) go.AddComponent<X>()`) and log component counts. Symptom seen in an earlier prototype: the player moved at 2× speed and every sound/effect it fired played twice. Check with `grep -c "guid: <script guid>"` on the saved .unity scene.
- Build the scene (`-executeMethod …BuildScene`) and the player in separate editor processes when the scene builder rewrites many assets.

## WebGL local test

Serve `Builds/WebGL` with any static server in the background (e.g. `python3 -m http.server 8765 --directory <build>`), then use the built-in browser tools. Stop the server afterwards and verify the port is closed (`curl` must fail).

Related memory: `unity-install-gumpbox.md`.
