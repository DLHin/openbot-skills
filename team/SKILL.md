---
name: 一鍵開專案 team
description: 為一個新專案（repo）一次過開好標準 OpenBot 開發團隊：CTO、Frontend Dev、Backend Dev、Branch Manager、Code Review（可選 QA、Prod Tester），並寫好共用的 branch／worktree 流程文件同註冊表、裝好 skill。用戶話「開 team」「幫 XXX 開一隊 bot」「新專案要一隊人」時使用。
example-prompt: 幫 ~/Projects/sales-dashboard 開一隊 team，GitHub 係 your-org/sales-dashboard，Next.js + Vercel。
---

# 一鍵開專案 team

結果：用戶之後只需同新 CTO 對話，CTO 可以分派 issue 俾 Dev，Dev 經 Branch Manager 攞 worktree、開 PR，Code Review 審完先由用戶 merge。

## 團隊架構（預設）

```
用戶 ──只同── CTO
              ├── Frontend Dev ─┐
              ├── Backend Dev  ─┼─ 先問 Branch Manager 攞 worktree，開 PR
              ├── Branch Manager（worktree／branch 登記、衝突、清理）
              ├── Code Review（每個 PR merge 前必審）
              └── （可選）QA、Prod Tester
```

角色 description 範本：`references/role-templates.md`。流程文件範本：`references/branch-protocol-template.md`。開始前兩份都要讀。

## 步驟

1. **收集資料**。從用戶訊息、repo 本身（`README`、`package.json`、`CLAUDE.md`／`AGENTS.md`、`git remote -v`）自己搵，唔好問得到嘅嘢：
   - 專案名（用嚟做 agent 名前綴，例如 `Sales Dashboard`）同 slug（例如 `sales-dashboard`）
   - repo 本機路徑、GitHub repo、技術棧、測試／檢查指令（`npm test`、typecheck、build、lint、e2e）
   - 前端負責嘅資料夾、後端負責嘅資料夾、外部服務（Vercel、Google、monday.com、Supabase…）
   - 要唔要 QA／Prod Tester（預設唔開；repo 有 e2e 或 production 測試帳號先建議）
   - 用 `openbot.list_agents` 查有冇同名 agent，有就停低問用戶係咪重用。
   只有真係搵唔到、又會改變結果嘅先用 AskUserQuestion 問（最多 3 條）。
2. **確認名單**。用 `openbot.ask_ui` confirm card 列出將會開嘅 agent 名、title、負責範圍、共用檔案路徑，等用戶批准先開。
3. **寫共用文件**（喺 `<SHARED>/`，即本機 OpenBot 共用資料夾，例如 `~/OpenBot/Shared`）：
   - `<slug>-branch-protocol.md`：按範本填好專案資料同檢查指令。
   - `<slug>-worktrees.md`：空註冊表（標題 + 欄位：worktree、branch、issue、負責 bot、狀態、預計改動檔案）。
   已存在就讀一次，唔好覆寫，問用戶。
4. **開 agent**，用 `openbot.create_agent`，順序：CTO → Branch Manager → Backend Dev → Frontend Dev → Code Review → 可選角色。
   - `name`：`<專案名> <角色>`；`title`、`description` 用範本填好（每個 ≤2000 字）。
   - `folders`：repo 路徑、`~/Projects/<slug>-worktrees`、`<SHARED>`。
   - `initialMessage`：一句自我介紹任務：讀 protocol 文件同 repo，回報準備好，**唔好開始寫 code**。
   - Model：開完用 `openbot.update_agents` 設定，Branch Manager、QA、Prod Tester 用 Sonnet；其他角色最高 Opus；CTO 最高 Fable。用戶另有指示就跟用戶。
   - 記低每個 agent ID。
5. **裝 skill**（`openbot.install_local_skill`）：
   - 全部：`first-principles`
   - CTO：`acceptance-test-round`、`issue-backlog-sweep`（如有）
   - Code Review：`code-review`
   - Dev：`tdd`、`diagnosing-bugs`（可選）
   每個 agent 上限 32 個 skill。
6. **建立 worktree 資料夾**：`mkdir -p ~/Projects/<slug>-worktrees`。
   **側邊欄分組**：`openbot.list_sections`，冇同名就 `openbot.create_section`（名 = `<專案名>`），再逐個 `openbot.assign_agent_section` 放入。
   **CTO 新 chat 規則**：喺 CTO workspace 嘅 `AGENTS.md` 加「## 新請求開新 chat」：收到同目前工作無關嘅新請求，先將進度同新請求寫入 `PROGRESS.md`，處理／派工後喺同一個 turn 結尾呼叫 `openbot.start_new_chat`；新 chat 先讀 `PROGRESS.md`；同一請求嘅跟進、隊友回覆、routine 唔開新 chat。
7. **檢查**：`openbot.read_agent` 逐個睇 profile、folders、skills 啱唔啱；`ls` 確認兩份共用文件存在。
8. **報告**：一個表列出 agent 名、角色、ID 前 8 位；共用文件路徑；跟住一句「之後直接搵 <專案名> CTO 就得」。CTO 嘅 routine（例如每小時自動處理 issue）唔會自動開，問用戶要唔要，要先用 `openbot.create_routine` 幫 CTO 開。提醒用戶：新 agent 預設冇開「Agent starts new chats」，要喺每個 agent 側邊設定 > Advanced 自己剔（agent 改唔到）。

## 規矩

- 開 agent 前必須經 confirm card 批准；一次批准只涵蓋嗰張名單。
- 唔建立 GitHub repo、唔 push、唔開 Vercel project、唔碰密鑰；呢啲交俾新 CTO 之後同用戶確認再做。
- 所有 agent description 都要寫明「一律使用繁體中文回覆」同禁止事項（見範本）。
- 公司規則：只用公司 IT 批准嘅連接器同公司帳號登入。
- 開失敗：唔好重複開同名 agent，先 `list_agents` 睇有冇開咗一半，補返未開嘅。
