---
name: zcode-cli
description: Drive the ZCode agent (GLM models) headlessly from Claude Code on gumpbox-dev via its bundled CLI, including model selection (GLM-5.4/GLM-5.3-Flash, max reasoning) and known blockers. Use when delegating a self-contained coding chunk to ZCode instead of computer use.
---

# ZCode CLI (headless helper agent)

Status 2026-11-30: **not working yet**. Inspection is verified; the login blocker below is unresolved. Update this skill once a prompt succeeds.

## What exists

- App: `/Applications/ZCode.app` v4.0.0. Its bundled CLI is `zcode 0.18.0` at
  `/Applications/ZCode.app/Contents/Resources/glm/zcode.cjs`. Run it with system `node` (v24 works). There is no `zcode` on PATH.
- Help: `node <zcode.cjs> --help`. Headless prompt: `-p "<task>" --mode <plan|edit|build|yolo|guarded> --cwd <dir>`. Default mode for `-p` is **yolo**, so always pass `--mode`.
- User data: `~/.zcode/v2/` (desktop) and `~/.zcode/cli/` (CLI logs and db). Never read or print `~/.zcode/v2/credentials.json`.

## Required env (or the CLI fails "无法定位 CLI ZCode Built-in Provider Config")

```bash
V=$HOME/.zcode/v2
export ZCODE_BUILTIN_PROVIDER_CONFIG_FILE=$(ls $V/runtime/provider/darwin-aarch64/*/endpoint-*/zcode-builtin.json | tail -1)
export ZCODE_PERSONAL_PROVIDER_CONFIG_FILE=$V/provider_config.json
node /Applications/ZCode.app/Contents/Resources/glm/zcode.cjs -p "..." --mode plan --cwd <dir> --no-color < /dev/null
```
Run it with `run_in_background: true`, never with `sleep`.

## Model selection (owner's choice)

- Main work: **GLM-5.4, reasoning `max`**. Quick tasks: **GLM-5.3-Flash, reasoning `max`**.
- Selector string format: `account:zai-individual-coding-plan/GLM-5.4$max` (`$` separates the reasoning level; levels for glm: low/high/max).
- Default model lives in `provider_config.json` → `config.defaultModelSelection = {providerId, modelId, options:{reasoningLevel}}`. Set 2026-11-30 (backup: `provider_config.json.bak-2026-11-30`).

## Blocker (unresolved; owner said "stop it" on 2026-11-30, so the work is parked)

`-p` returns "Select a model before sending a message" even with defaultModelSelection set, because the CLI can't load credentials. `zc login zai` fails with "System credential storage is unavailable". What was learned:
- The error is thrown from `decrypt` in `loadOAuthSessionSnapshot`: the desktop app's credentials are keychain-encrypted, and the CLI can't reach the keychain.
- The CLI does `import("@napi-rs/keyring")`, and that package exists only inside `Resources/app.asar/node_modules/@napi-rs/{keyring,keyring-darwin-arm64}` (native `.node` in `app.asar.unpacked`). ESM resolution from `Resources/glm/zcode.cjs` can't find it, under plain node or under `ELECTRON_RUN_AS_NODE=1 ZCode`.
- `ZCODE_CREDENTIAL_SECRET_FILE` is no fix: existing keychain-encrypted entries then fail to decrypt.
- Untested next idea: copy `zcode.cjs` into a folder whose `node_modules/@napi-rs` symlinks to the asar path, and run it with `ELECTRON_RUN_AS_NODE=1 /Applications/ZCode.app/Contents/MacOS/ZCode`.
Wrapper with the env setup: `~/.zcode/cli/zc` (Electron runtime + provider config env). Computer use (desktop ZCode GUI) was also unavailable in that session.

## Delegation rules

Give ZCode a precise, self-contained brief with an explicit cwd inside your own worktree and `--mode edit` (never yolo). Review its diff before keeping it. It never enters passwords, keys or codes.

Related memories: `use-zcode-agent-via-computer-use.md`, `claude-model-routing.md`, `no-sleep-use-background-jobs.md`.
