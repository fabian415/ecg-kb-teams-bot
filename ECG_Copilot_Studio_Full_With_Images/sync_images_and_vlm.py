#!/usr/bin/env python3
"""
ECG Knowledge Base Image URL & VLM Enrichment Script
功能：
1. 將所有 Markdown 中的 {{IMAGE_BASE_URL}} 替換為真實的 SharePoint / Azure Blob / 圖床網址。
2. (選用) 呼叫 Gemini、OpenAI 或本地 vLLM，對 107 張簡報/圖表截圖進行逐張精細 OCR 與表格解析，
   自動填入 08_Visual_Slides_and_Roadmaps.md 的 <!-- VLM_DETAIL:... --> 區塊（含斷點快取）。

使用範例：
  # 僅替換圖片網址（最快，直接可用）
  python sync_images_and_vlm.py --base-url "https://eiot.blob.core.windows.net/product/images"

  # 替換網址 + 用本地 vLLM 解析圖片（會自動偵測 vLLM 載入的模型）
  python sync_images_and_vlm.py --base-url "https://eiot.blob.core.windows.net/product/images" --run-vlm --provider vllm --vllm-url "http://localhost:8000/v1"

  # 指定本地 vLLM 模型名稱
  python sync_images_and_vlm.py --run-vlm --provider vllm --vllm-url "http://192.168.1.100:8000/v1" --vllm-model "Qwen/Qwen2.5-VL-72B-Instruct"

  # 替換網址 + 用 Gemini VLM 補齊所有 107 張圖的逐字細節
  set GEMINI_API_KEY=your-key
  python sync_images_and_vlm.py --base-url "https://..." --run-vlm --provider gemini
"""
import argparse
import base64
import json
import os
from pathlib import Path


def replace_base_url(md_dir: Path, base_url: str):
    clean_url = base_url.rstrip("/")
    for md_file in sorted(md_dir.glob("*.md")):
        text = md_file.read_text(encoding="utf-8")
        if "{{IMAGE_BASE_URL}}" in text:
            updated = text.replace("{{IMAGE_BASE_URL}}", clean_url)
            md_file.write_text(updated, encoding="utf-8")
            print(f"[URL Updated] {md_file.name}")


def get_image_mime(img_path: Path) -> str:
    suffix = img_path.suffix.lower()
    if suffix in (".jpg", ".jpeg"):
        return "image/jpeg"
    if suffix == ".webp":
        return "image/webp"
    return "image/png"


def call_vlm_gemini(img_path: Path, prompt: str) -> str:
    from google import genai
    from PIL import Image

    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
    img = Image.open(img_path)
    resp = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[prompt, img],
    )
    return resp.text.strip()


def call_vlm_openai(img_path: Path, prompt: str) -> str:
    from openai import OpenAI

    client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
    b64 = base64.b64encode(img_path.read_bytes()).decode("utf-8")
    mime = get_image_mime(img_path)
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                    {"type": "image_url", "image_url": {"url": f"data:{mime};base64,{b64}"}},
                ],
            }
        ],
        max_tokens=1200,
    )
    return resp.choices[0].message.content.strip()


def call_vlm_vllm(client, model_name: str, img_path: Path, prompt: str) -> str:
    b64 = base64.b64encode(img_path.read_bytes()).decode("utf-8")
    mime = get_image_mime(img_path)
    resp = client.chat.completions.create(
        model=model_name,
        messages=[
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                    {"type": "image_url", "image_url": {"url": f"data:{mime};base64,{b64}"}},
                ],
            }
        ],
        temperature=0.1,
        max_tokens=2048,
    )
    return resp.choices[0].message.content.strip()


def run_vlm_enrichment(
    pkg_dir: Path,
    provider: str,
    vllm_url: str = "http://localhost:8000/v1",
    vllm_model: str = "",
    vllm_api_key: str = "EMPTY",
):
    manifest_path = pkg_dir / "image_manifest.json"
    cache_path = pkg_dir / "vlm_cache.json"
    md_path = pkg_dir / "md_knowledge" / "08_Visual_Slides_and_Roadmaps.md"

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    cache = json.loads(cache_path.read_text(encoding="utf-8")) if cache_path.exists() else {}

    vllm_client = None
    if provider == "vllm":
        from openai import OpenAI

        vllm_client = OpenAI(base_url=vllm_url.rstrip("/"), api_key=vllm_api_key)
        if not vllm_model:
            models = vllm_client.models.list()
            if not models.data:
                raise RuntimeError(f"無法從 {vllm_url} 取得模型列表，請手動指定 --vllm-model")
            vllm_model = models.data[0].id
        print(f"[vLLM] Endpoint: {vllm_url} | Model: {vllm_model}")

    prompt = (
        "請用繁體中文精準擷取這張簡報/圖表中的所有關鍵資訊，供 PM 與 Sales 查詢。"
        "請保留所有產品型號、規格數字、日期(MP/EOL/Phase-in)、價格/百分比趨勢、替代型號與組織人名，"
        "用精簡的 Markdown 條列或表格呈現，不要加入客套話。"
    )

    slides = [m for m in manifest if m["category"] == "slide_or_chart"]
    print(f"Found {len(slides)} slides/charts to process with {provider}...")

    for idx, item in enumerate(slides, 1):
        img_id = item["id"]
        if img_id in cache:
            continue
        img_path = pkg_dir / "images" / item["relative_path"]
        print(f"[{idx}/{len(slides)}] Analyzing {item['relative_path']} ...")
        try:
            if provider == "gemini":
                summary = call_vlm_gemini(img_path, prompt)
            elif provider == "openai":
                summary = call_vlm_openai(img_path, prompt)
            else:
                summary = call_vlm_vllm(vllm_client, vllm_model, img_path, prompt)
            cache[img_id] = summary
            cache_path.write_text(json.dumps(cache, ensure_ascii=False, indent=2), encoding="utf-8")
        except Exception as e:
            print(f"  [Error] {img_id}: {e}")

    # Inject cached summaries into 08_Visual_Slides_and_Roadmaps.md
    md_text = md_path.read_text(encoding="utf-8")
    for img_id, summary in cache.items():
        marker = f"<!-- VLM_DETAIL:{img_id} -->"
        if marker in md_text:
            indented = "\n".join("  " + line for line in summary.splitlines())
            md_text = md_text.replace(marker, f"{indented}\n  {marker}")
    md_path.write_text(md_text, encoding="utf-8")
    print(f"[Done] Updated {md_path.name} with {len(cache)} VLM summaries.")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--pkg-dir", default=".", help="解壓後的資料夾路徑")
    parser.add_argument("--base-url", default="", help="SharePoint / 圖床的 images 資料夾公開或內部 URL")
    parser.add_argument("--run-vlm", action="store_true", help="是否呼叫 VLM 解析全部 107 張圖表")
    parser.add_argument("--provider", choices=["gemini", "openai", "vllm"], default="gemini")
    parser.add_argument(
        "--vllm-url",
        default=os.environ.get("VLLM_BASE_URL", "http://localhost:8000/v1"),
        help="本地 vLLM OpenAI-compatible API 位址（預設 http://localhost:8000/v1）",
    )
    parser.add_argument(
        "--vllm-model",
        default=os.environ.get("VLLM_MODEL", ""),
        help="vLLM 模型名稱（留空則自動從 /v1/models 偵測）",
    )
    parser.add_argument(
        "--vllm-api-key",
        default=os.environ.get("VLLM_API_KEY", "EMPTY"),
        help="vLLM API Key（若有設定 --api-key 才需要填）",
    )
    args = parser.parse_args()

    pkg_dir = Path(args.pkg_dir)
    if args.run_vlm:
        run_vlm_enrichment(
            pkg_dir,
            args.provider,
            vllm_url=args.vllm_url,
            vllm_model=args.vllm_model,
            vllm_api_key=args.vllm_api_key,
        )
    if args.base_url:
        replace_base_url(pkg_dir / "md_knowledge", args.base_url)


if __name__ == "__main__":
    main()