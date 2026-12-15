#!/usr/bin/env python3
"""
把建置產生的圖片上傳到 Azure Blob，只傳新的或內容有變的。

授權用容器的 SAS 網址（需要 write/create 權限），從環境變數 ECG_KB_BLOB_SAS_URL 讀取，例如：
  https://eiot.blob.core.windows.net/product?sv=...&sig=...
圖片會放在 <容器>/images/<relative_path>，對應 --base-url https://eiot.blob.core.windows.net/product/images

已上傳過的檔案記在 state 檔（路徑 → md5），內容沒變就跳過。

用法：
  python3 -I upload_images.py <out-dir> --state ~/ecg-kb-pipeline/state/uploaded.json [--prefix images] [--dry-run]

  # 第一次使用：Blob 上已經有的圖（舊版套件的 images/），內容相同的直接標記為已上傳
  python3 -I upload_images.py <out-dir> --state ... --seed-from ../ECG_Copilot_Studio_Full_With_Images/images
"""
import argparse
import hashlib
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

MIME = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp"}


def blob_url(sas_url: str, name: str) -> str:
    u = urllib.parse.urlsplit(sas_url)
    path = u.path.rstrip("/") + "/" + urllib.parse.quote(name)
    return urllib.parse.urlunsplit((u.scheme, u.netloc, path, u.query, ""))


def put_blob(sas_url, name, data, content_type):
    req = urllib.request.Request(blob_url(sas_url, name), data=data, method="PUT", headers={
        "x-ms-blob-type": "BlockBlob",
        "x-ms-blob-content-type": content_type,
        "x-ms-version": "2021-08-06",
        "Content-Length": str(len(data)),
    })
    with urllib.request.urlopen(req, timeout=120) as r:
        if r.status not in (200, 201):
            raise RuntimeError(f"HTTP {r.status}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out_dir")
    ap.add_argument("--state", required=True)
    ap.add_argument("--prefix", default="images")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--seed-from", default="", help="已在 Blob 上的圖片資料夾；內容相同者標記為已上傳後結束")
    a = ap.parse_args()

    out = Path(a.out_dir)
    manifest = json.loads((out / "image_manifest.json").read_text(encoding="utf-8"))
    state_path = Path(a.state)
    state = json.loads(state_path.read_text(encoding="utf-8")) if state_path.exists() else {}
    if a.seed_from:
        seeded = 0
        for m in manifest:
            f = Path(a.seed_from) / m["relative_path"]
            if f.is_file() and hashlib.md5(f.read_bytes()).hexdigest() == m["md5"]:
                state[m["relative_path"]] = m["md5"]
                seeded += 1
        state_path.parent.mkdir(parents=True, exist_ok=True)
        state_path.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"[Seed] 標記 {seeded}/{len(manifest)} 張為已上傳")
        return
    todo = [m for m in manifest if state.get(m["relative_path"]) != m["md5"]]
    print(f"[Upload] 圖片 {len(manifest)} 張，需要上傳 {len(todo)} 張")
    if not todo or a.dry_run:
        for m in todo:
            print(f"  (dry-run) {m['relative_path']}")
        return

    sas = os.environ.get("ECG_KB_BLOB_SAS_URL", "")
    if not sas:
        sys.exit("❌ 沒有設定 ECG_KB_BLOB_SAS_URL，無法上傳。新圖片的連結會打不開。")
    failed = 0
    for m in todo:
        p = out / "images" / m["relative_path"]
        name = f"{a.prefix.strip('/')}/{m['relative_path']}" if a.prefix else m["relative_path"]
        try:
            put_blob(sas, name, p.read_bytes(), MIME.get(p.suffix.lower(), "application/octet-stream"))
            state[m["relative_path"]] = m["md5"]
            print(f"  ↑ {name}")
        except (urllib.error.URLError, RuntimeError, OSError) as e:
            failed += 1
            print(f"  ❌ {name}: {e}")
    state_path.parent.mkdir(parents=True, exist_ok=True)
    state_path.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
    if failed:
        sys.exit(f"❌ {failed} 張上傳失敗")
    print("[Upload] 完成")


if __name__ == "__main__":
    main()
