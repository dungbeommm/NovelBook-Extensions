#!/usr/bin/env python3
"""Mirror HF bucket uri410/NovelBook_Extend_MaHoa into this repo.
Tree files (extensions + catalogs) are written into the repo working tree.
TTS model files go to the mahoa-models-v1 release as assets (flattened names).
Run by .github/workflows/sync-mahoa.yml; file list in mahoa-files.json.
"""
import hashlib, json, os, subprocess, sys, urllib.parse, urllib.request

BUCKET = "https://huggingface.co/buckets/uri410/NovelBook_Extend_MaHoa/resolve/"
MODEL_PREFIXES = tuple(
    f"Extensions/engineTTS/{d}/" for d in
    ("korva", "piper", "supertonic", "vieneu-nano", "vieneu-turbo", "vifast"))
RELEASE_TAG = "mahoa-models-v1"

def download(path, dest):
    url = BUCKET + urllib.parse.quote(path)
    req = urllib.request.Request(url, headers={"User-Agent": "NovelBook-Extensions-sync"})
    h = hashlib.sha256(); size = 0
    with urllib.request.urlopen(req, timeout=300) as r, open(dest, "wb") as f:
        while True:
            chunk = r.read(1024 * 1024)
            if not chunk: break
            f.write(chunk); h.update(chunk); size += len(chunk)
    return size, h.hexdigest()

def main():
    files = json.load(open("mahoa-files.json"))
    models = [f for f in files if f["path"].startswith(MODEL_PREFIXES)]
    tree = [f for f in files if f not in models]
    print(f"tree={len(tree)} models={len(models)}", flush=True)
    for i, f in enumerate(tree, 1):
        dest = f["path"]
        os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
        size, _ = download(f["path"], dest)
        assert size == f["size"], f"size mismatch {f['path']}: {size} != {f['size']}"
        if i % 50 == 0: print(f"tree {i}/{len(tree)}", flush=True)
    index = []
    os.makedirs("/tmp/models", exist_ok=True)
    for i, f in enumerate(models, 1):
        asset = f["path"].replace("/", "__")
        dest = f"/tmp/models/{asset}"
        size, sha = download(f["path"], dest)
        assert size == f["size"], f"size mismatch {f['path']}: {size} != {f['size']}"
        subprocess.run(["gh", "release", "upload", RELEASE_TAG, dest, "--clobber"],
                       check=True)
        os.remove(dest)
        index.append({"path": f["path"], "asset": asset, "size": size, "sha256": sha,
                      "url": f"https://github.com/dungbeommm/NovelBook-Extensions/releases/download/{RELEASE_TAG}/{asset}"})
        print(f"model {i}/{len(models)} {asset} {size}", flush=True)
    with open("release-assets.json", "w") as fh:
        json.dump({"release": RELEASE_TAG, "count": len(index), "assets": index},
                  fh, ensure_ascii=False, indent=1)
    print("done", flush=True)

if __name__ == "__main__":
    main()
