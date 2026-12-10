---
name: skill-spector
description: 對安裝到專案的第三方 agent skill
  做本機靜態安全掃描（skills-inspector，--no-llm），判讀命中、檢查腳本的實際行為，並把保留或移除的決定交給用戶。安裝或引入外部
  skill 後使用。
---

## 適用
外部 skill 安裝到專案後，或用戶要求審查第三方 skill 時使用。全程不執行 skill 內的腳本。

## 事前準備
掃描器係 NVIDIA 開源嘅 SkillSpector（Apache 2.0）：`git clone https://github.com/nvidia/skillspector ~/Projects/skills-inspector`，再按佢 README 建立 `.venv` 同安裝。未裝就先停低問用戶。

## 流程
1. 安裝前記錄基線：`git status --porcelain > /tmp/before-skill.txt`。記下來源、授權、版本或 commit。暫存檔一律放 /tmp，不放進專案。
2. 安裝 skill，例如 `npx skills add <owner/repo>`。若 npx 版本不對，先確認 PATH 指向支援的 Node 版本，並用 timeout 限制執行時間。
3. 安裝後記錄 `git status --porcelain > /tmp/after-skill.txt`，比對新增項目。通常包括 skill 目錄、lock 檔及 `.claude/skills` 符號連結。不要 commit。
4. 用本機掃描器（如 ~/Projects/skills-inspector）的 venv 執行，並在該目錄內執行：`./.venv/bin/skillspector scan <skill目錄> --no-llm --format markdown --output /tmp/<名稱>-scan.md`。
   - 掃描可能較慢。用迴圈等待報告檔有內容，設上限約 2 分鐘，超時就報告未完成，不要無限等。
   - 必須使用 `--no-llm`。LLM 模式會把 skill 內容送到外部，需用戶明確批准才可開啟。
5. 讀報告總覽：`grep -nE '^#|Severity|CRITICAL|HIGH|Verdict|Recommendation'`。再按規則代碼統計命中數量。
6. 每類至少抽查幾項：用 `sed -n` 看報告指向的檔案行，並用 `cut -c1-240` 截斷過長行。判斷是否真實風險，記錄抽查結果。
7. 判讀常見類別：
   - 分析不完整（如 AE 類）：掃描器無法解析混淆或複雜寫法。這不等於惡意，但代表該部分未被完整檢驗，必須標示為未驗證。
   - 隱藏指令（如 P 類）：多數出現在 HTML 註解或 script 標籤內的文件範例，要確認是否真的對 agent 發出指令。
   - 不可見字元：用 perl 找零寬字元（U+200B 至 U+200D、U+2060、U+FEFF）。BOM 移除用的正規表達式屬正常寫法，不代表攻擊。
   - 文案中的「developer tools」或提示詞相關詞彙，通常是版面註解或文案規則。
8. 檢查 scripts/ 的實際行為。以固定字串搜尋線索（`grep -rInF -e 'curl ' -e 'wget ' -e 'eval(' -e 'child_process' -e 'exec(' -e 'base64' -e 'https://'`），再讀相關程式碼，確認是否：
   - 啟動瀏覽器或開本機伺服器；
   - 從外部下載資源（CDN、字型）；
   - 讀寫專案以外的路徑，或讀取憑證、環境變數。
   Why：skill 以 agent 權限運行，即使沒有惡意代碼，也屬於高權限工具。
9. 安裝或連結第三方 CLI 後，檢查副作用：`git diff .gitignore`、`.env*` 的變數名稱（只列名稱，不顯示值）、新增的設定資料夾。把被工具改寫的檔案還原，並告知用戶。Why：CLI 可能寫入 token 或修改忽略規則。
10. 收尾：刪除 /tmp 內的暫存檔以外的臨時資料，確保專案內沒有多餘檔案。

## 結論與決定
- 掃描器的 CRITICAL 或 DO NOT INSTALL 不是最終判定。以抽查及腳本行為為準。
- 只能說「未發現明確惡意證據」，不可說「安全」。未驗證的類別要寫明。
- 建議保留或移除，但決定權屬用戶。未經用戶確認，不刪除 skill 目錄、lock 檔或符號連結。

## 輸出格式（繁體中文）
1. 一句結論與建議。
2. 掃描範圍：工具、模式（--no-llm）、檔案數。
3. 命中分類表：類別、數量、抽查結果、判定（誤判／需驗證／需關注）。
4. 腳本實際行為清單。
5. 未驗證項目。
6. 請用戶選擇：保留或移除。

## 自我檢查
- 報告檔存在且非空。
- 每個命中類別都有至少一項抽查紀錄。
- scripts/ 的行為檢查已完成。
- 安裝前後的 git status 已比對，副作用已還原。
- 沒有執行 skill 腳本，沒有刪除或推送任何東西。
