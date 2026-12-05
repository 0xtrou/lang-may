#!/usr/bin/env python3
"""Image generation / editing through the Solo Engineer OpenAI-compatible endpoint.

Usage:
  gen.py gen   --prompt-file p.txt --out base.png [--size 1536x1024]
  gen.py edit  --image base.png [--image ref_sheet.jpg ...] --prompt-file p.txt --out variant.png [--size 1536x1024]
      Several --image are sent as image[] (image 1 = scene to keep, later ones = references). Verified working.
  gen.py video --prompt-file p.txt --out clip.json [--model veo-free/veo]   (often returns 502; fall back to the animatic)

Reads SOLO_ENGINEER_API_URL and SOLO_ENGINEER_API_KEY from the environment. Never prints the key.
A STYLE file (style.txt next to the prompt, or --style) is prepended to every prompt when given.
"""
import argparse, base64, json, os, subprocess, sys, tempfile

MODEL_IMG = "codex/gpt-image-2.6-sunburst"


def env():
    url, key = os.environ.get("SOLO_ENGINEER_API_URL"), os.environ.get("SOLO_ENGINEER_API_KEY")
    if not url or not key:
        sys.exit("SOLO_ENGINEER_API_URL / SOLO_ENGINEER_API_KEY not set")
    return url.rstrip("/"), key


def read_prompt(a):
    p = open(a.prompt_file, encoding="utf-8").read().strip()
    if a.style:
        p = open(a.style, encoding="utf-8").read().strip() + "\n\n" + p
    return p


def save_b64(resp_path, out):
    try:
        d = json.load(open(resp_path))
        open(out, "wb").write(base64.b64decode(d["data"][0]["b64_json"]))
        print("saved", out)
    except Exception:
        print("FAILED:", open(resp_path, errors="replace").read()[:400])
        sys.exit(1)


def curl(args, resp):
    url, key = env()
    cmd = ["curl", "-s", "-m", "900", "-H", f"Authorization: Bearer {key}", "-o", resp, "-w", "%{http_code} %{time_total}s\n"] + args
    r = subprocess.run(cmd, capture_output=True, text=True)
    print("http", r.stdout.strip())
    return url


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["gen", "edit", "video"])
    ap.add_argument("--prompt-file", required=True)
    ap.add_argument("--style")
    ap.add_argument("--image", action="append")
    ap.add_argument("--out", required=True)
    ap.add_argument("--size", default="1536x1024")
    ap.add_argument("--model")
    a = ap.parse_args()
    prompt = read_prompt(a)
    url, _ = env()
    resp = tempfile.mktemp(suffix=".json")
    if a.mode == "gen":
        body = tempfile.mktemp(suffix=".json")
        json.dump({"model": a.model or MODEL_IMG, "prompt": prompt, "size": a.size, "n": 1}, open(body, "w"))
        curl(["-X", "POST", "-H", "Content-Type: application/json", f"{url}/images/generations", "-d", f"@{body}"], resp)
        save_b64(resp, a.out)
    elif a.mode == "edit":
        if not a.image:
            sys.exit("--image required for edit")
        curl(["-X", "POST", f"{url}/images/edits", "-F", f"model={a.model or MODEL_IMG}", *(sum((["-F", f"image[]=@{i}"] for i in a.image), []) if len(a.image) > 1 else ["-F", f"image=@{a.image[0]}"]),
              "--form-string", f"prompt={prompt}", "-F", f"size={a.size}", "-F", "n=1"], resp)
        save_b64(resp, a.out)
    else:
        body = tempfile.mktemp(suffix=".json")
        json.dump({"model": a.model or "veo-free/veo", "prompt": prompt}, open(body, "w"))
        curl(["-X", "POST", "-H", "Content-Type: application/json", f"{url}/videos/generations", "-d", f"@{body}"], resp)
        os.replace(resp, a.out)
        print(open(a.out, errors="replace").read()[:300])


if __name__ == "__main__":
    main()
