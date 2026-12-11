"""Download sharded model weights from GitHub Releases into the current repository folder."""

import os
import urllib.request

REPO = "mytho06102005-gif/Model-Qwen2.5-Coder-1.5B-QLoRA-SFT-"
TAG = "v1.0.0"
ASSETS = [
    "model.safetensors.index.json",
    "model-00001-of-00002.safetensors",
    "model-00002-of-00002.safetensors",
]


def download_asset(filename: str, dest_dir: str) -> None:
    url = f"https://github.com/{REPO}/releases/download/{TAG}/{filename}"
    dest = os.path.join(dest_dir, filename)
    print(f"Downloading {filename} from {url} ...")
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    downloaded = 0
    with urllib.request.urlopen(req, timeout=120) as resp, open(dest, "wb") as out:
        while True:
            chunk = resp.read(4 * 1024 * 1024)
            if not chunk:
                break
            out.write(chunk)
            downloaded += len(chunk)
    print(f"Saved {dest} ({downloaded / (1024 ** 2):.2f} MB)")


if __name__ == "__main__":
    target_dir = os.path.dirname(os.path.abspath(__file__))
    for asset in ASSETS:
        download_asset(asset, target_dir)
    print("All model weight shards downloaded. You can now load the model with transformers.")
