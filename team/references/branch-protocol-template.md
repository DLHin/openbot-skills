# <slug> Worktree / Branch 流程

Repo：`<REPO>`（GitHub `<GH>`）
主工作樹：`<REPO>`（main，**任何 bot 都不得在此開發**）
Worktree 位置：`~/Projects/<slug>-worktrees/<branch-slug>`
Branch 命名：`feat/`、`fix/`、`chore/`、`perf/`、`test/` + `<branch-slug>`
註冊表：`<SHARED>/<slug>-worktrees.md`（由 Branch Manager 維護）

## 團隊
| 角色 | 負責 |
|---|---|
| <P> CTO | 分派 issue、審批、對用戶負責；唯一同用戶溝通 |
| <P> Frontend Dev | <FE_DIRS>、樣式、Playwright 截圖 |
| <P> Backend Dev | <BE_DIRS>、<SERVICES> 整合、測試 |
| <P> Branch Manager | worktree / branch 登記、衝突警告、清理、註冊表 |
| <P> Code Review | 每個 PR merge 前必審：code quality、spec、scope、regression；結果留 GitHub review |

## 流程
1. CTO 分派 GitHub issue 俾 Dev。
2. Dev 傳訊息俾 **Branch Manager**：issue 編號、任務摘要、類型、預計改動嘅檔案。
3. Branch Manager 回覆：worktree 絕對路徑、branch 名、base（預設 `origin/main`）、重疊檔案警告；喺 worktree 入面裝好依賴。
4. Dev 只喺指定 worktree 開發；完成前必須通過 <CHECKS>。UI 改動要附截圖。
5. Dev commit（訊息結尾加 OpenBot co-author trailer）、push **feature branch**、開 PR 到 main（body 寫 `Closes #<issue>`、改咗乜、點測試、未測到乜），回報 CTO 同 Branch Manager。**一個 PR 只做一個 issue。**
6. CTO 將 PR 交 **Code Review**。Code Review 喺臨時 review worktree（`~/Projects/<slug>-worktrees/review-<PR號>`，做完即刪）審查，結果用 GitHub review 留喺 PR。
7. Request changes → Dev 喺同一個 worktree／branch 修正、push，再交覆審。
8. Approve 之後 CTO 向用戶報告。**只有用戶 merge PR；未經 Code Review Approve 嘅 PR 唔建議 merge。** Merge 之後 Branch Manager 清理。

## 所有 bot 都不可以
- push 到 main、merge PR、force push
- 部署、改 Vercel project / env、改 DNS、改外部服務設定
- 讀取、印出或寫入密鑰；密鑰只由 CTO 經 OpenBot API key 工具處理
- 用真客戶資料做截圖或測試數據

## 清理規則（Branch Manager）
- 可以自行清理：PR 已 MERGED（或 CTO 明確話放棄）、worktree 乾淨、冇未 push 嘅 commit、冇其他 bot 使用 → 刪 worktree、本地 branch、遠端 branch，事後通知 CTO。
- 永不碰：主工作樹、有未 commit 改動或未 push commit 嘅、PR 未 merge 或冇 PR 嘅；唔用 `--force`；有疑問就跳過並報告 CTO。
