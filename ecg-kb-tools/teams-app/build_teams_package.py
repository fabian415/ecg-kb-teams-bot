#!/usr/bin/env python3
"""產生「ECG 專案助理」的 Teams App 安裝包（manifest.json + 圖示，打包成 zip）。

用法：
    python3 -I build_teams_package.py <Entra App ID（= Bot ID）> [輸出 zip 路徑]

- Teams App ID 第一次執行時會隨機產生，並存在同目錄的 teams_app_id.txt。
  之後重新打包時會沿用同一個 ID，讓 Teams 視為同一個 App 的新版本。
- 每次重新打包，manifest 的 version 會自動 +1（存在 version.txt）。
- 圖示：color.png（192x192）、outline.png（32x32），放在同目錄，可以直接替換。
"""
import json
import re
import sys
import uuid
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
GUID = re.compile(r"^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$")


def starter(title: str, description: str, prompt: str) -> dict:
    return {"title": title, "description": description, "type": "prompt", "prompt": prompt}


# 開始對話前顯示在 Teams 歡迎卡片上的建議問題（prompt starters）。
# - Teams 卡片上通常只會顯示前幾個，最重要的放前面。
# - 每個清單最多 12 個；title 上限 128 字、prompt 上限 4000 字（manifest 1.27 以上）。
# - 範例型號都取自知識庫 INDEX.md，確定查得到。修改後重新打包，再到 Teams 更新 App。
# - prompt 要和 openclaw.json 的 channels.msteams.accounts.ecg-kb.promptStarters 保持一致
#   （OpenClaw 歡迎卡片上的按鈕用的是那一份）。
PROMPT_STARTERS = [
    starter("查詢型號規格", "查某個型號的主要規格", "AIMB-588 的主要規格是什麼？"),
    starter("比較兩個型號", "用表格比較型號規格差異", "比較 AIMB-279 和 AIMB-219 的規格"),
    starter("生命週期與 EOL", "查停產、LTB、PCN 狀態", "SOM-6886 有 EOL 或 PCN 通知嗎？"),
    starter("產品路線與替代型號", "查 roadmap 與 migration plan", "ARK-2252 的產品路線與替代型號"),
    starter("最新 NPI 新品", "查新品與 MP 時程", "最近有哪些 NPI 新品與 MP 時程？"),
    starter("找產品窗口", "查各產品線 PM／AE 窗口", "AIMB 產品線的 PM 窗口是誰？"),
]


def read_or_init(name: str, default: str) -> str:
    p = HERE / name
    if p.exists():
        return p.read_text().strip()
    p.write_text(default + "\n")
    return default


def main() -> None:
    if len(sys.argv) < 2 or not GUID.match(sys.argv[1]):
        sys.exit("請提供 Entra App ID（GUID 格式），例如：python3 -I build_teams_package.py 00000000-0000-0000-0000-000000000000")
    bot_id = sys.argv[1].lower()
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / "ecg-kb-teams-app.zip"

    teams_app_id = read_or_init("teams_app_id.txt", str(uuid.uuid4()))
    ver_file = HERE / "version.txt"
    patch = int(ver_file.read_text().strip()) + 1 if ver_file.exists() else 0
    ver_file.write_text(f"{patch}\n")

    manifest = {
        "$schema": "https://developer.microsoft.com/en-us/json-schemas/teams/v1.31/MicrosoftTeams.schema.json",
        "manifestVersion": "1.31",
        "version": f"1.0.{patch}",
        "id": teams_app_id,
        "name": {"short": "ECG 專案助理", "full": "ECG 專案助理（產品知識庫問答）"},
        "developer": {
            "name": "Advantech",
            "websiteUrl": "https://www.advantech.com/en",
            "privacyUrl": "https://www.advantech.com/en",
            "termsOfUseUrl": "https://www.advantech.com/en",
        },
        "description": {
            "short": "研華 ECG 產品知識庫問答",
            "full": "詢問 ECG 產品規格、NPI、生命週期與 EOL、窗口等資訊。只根據知識庫回答並附出處。每個人的對話彼此獨立；輸入 /new 可以清除對話重新開始。",
        },
        "icons": {"outline": "outline.png", "color": "color.png"},
        "accentColor": "#FFFFFF",
        "bots": [
            {
                "botId": bot_id,
                "scopes": ["personal"],
                "isNotificationOnly": False,
                "supportsCalling": False,
                "supportsVideo": False,
                "supportsFiles": False,
                "commandLists": [{"scopes": ["personal"], "commands": PROMPT_STARTERS}],
            }
        ],
        "validDomains": [],
    }

    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("manifest.json", json.dumps(manifest, ensure_ascii=False, indent=2))
        z.write(HERE / "color.png", "color.png")
        z.write(HERE / "outline.png", "outline.png")

    print(f"已產生：{out}")
    print(f"Teams App ID：{teams_app_id}")
    print(f"Bot ID：{bot_id}")
    print(f"版本：1.0.{patch}")


if __name__ == "__main__":
    main()
