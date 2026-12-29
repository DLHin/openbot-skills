---
name: branch-and-worktree-cleanup
description: 清理 git 分支與 worktree：PR 合併（包括併入 preview）後同日主動清理；已決定不做或 PR
  已關閉但未合併的自己分支，先存入 GitHub 標籤再刪除；逐項核實後安全者直接刪除並記入註冊表；同事的分支先問使用者。適用於 PR 合併後的例行清理、向
  Branch Manager 派清理工作，或使用者要求清理舊分支、worktree、同步本機 main 的任務。
---

## 目標
清理已完成或已決定不做的分支與 worktree，只保留 `main`、長期整合分支（例如 `preview`）、仍在使用的項目及使用者明確要求保留的項目。安全項目直接處理，不逐項詢問。只有含獨有提交或重要未追蹤檔案、屬於同事，或無法確定是否已決定不做時，才回報使用者決定。完成後只報告最終狀態。

## 何時清理
- PR 合併之後（包括併入 `preview`）同日清理，不等別人提出，也不再問使用者。保持 worktree 與分支乾淨是 Branch Manager 的職責。
- 只有使用者可以批准暫停清理。見到「不要刪分支或 worktree」之類的規則時，先查出處；如果不是使用者的指示，就不當作有效的暫停。
- 每個專案都要有人負責清理。沒有 Branch Manager 的專案，指派一個現有的 Branch Manager 一併處理；沒有定期檢查的專案，安排每日清理，否則沒有人提出就不會執行。
- 向其他 agent 轉達使用者指示時照原文，不自行加限制。原因：把「不刪資料」擴寫成「不刪資料或分支」，會令所有下游停止清理，積下大量 worktree。

## 步驟

1. **先取得最新狀態**
   - 執行 `git fetch origin --prune`，清除已不存在的遠端追蹤分支。
   - 執行 `git worktree list`、`git branch --list`、`git ls-remote --heads origin` 記錄現況。
   - 原因：後續判斷要以最新遠端為準，否則可能誤判分支已存在或已刪除。

2. **逐個分支判斷是否已合併或已決定不做**
   - 用 `gh pr list --head <分支> --state all --json number,state,baseRefName,headRefOid,author` 查 PR。`state` 為 `MERGED` 才算已合併，併入 `main` 或 `preview` 都算。
   - 核對本機最尾 commit（`git rev-parse <分支>`）和遠端最尾 commit（`git ls-remote --heads origin <分支>`）都等於 PR 的 `headRefOid`；只存在一邊的，核對存在的那邊。不一致即代表合併後仍有新提交，不要刪除。
   - 沒有 PR 的分支，用 `git merge-base --is-ancestor <分支> origin/main` 判斷是否已併入。以 `origin/main` 為準，不用本機 `main`。
   - 原因：本機 `main` 常落後遠端，用它判斷會把已併入的分支誤判為未併入。
   - 確認沒有仍然開啟的 PR 使用該分支，包括以它為 base 的疊加 PR（`gh pr list --base <分支> --state open`）。
   - PR 已關閉但未合併，或已決定不做的自己分支，不因「未合併」而長期保留，按第 5 步存入標籤後刪除。原因：放棄的工作留在本機會令 worktree 與 VS Code 專案資料夾混亂，標籤已能保存內容。
   - 同事開的分支，即使已合併或已關閉，也先問使用者。

3. **檢查獨有提交**
   - 用 `git log --oneline origin/main..<分支>` 查看分支有冇 `origin/main` 未包含的提交。輸出為空即表示沒有獨有提交。
   - 若 PR 已合併且最尾 commit 等於 PR head，仍列出的提交是 squash 合併或只併入 `preview` 所致，不當作獨有提交。
   - 其他情況若有獨有提交，先閱讀標題與內容，判斷是否已被 `main` 以其他形式取代，再決定。如果不能確定是否取代，就回報使用者，不要刪除。

4. **檢查每個 worktree 的未提交內容及使用情況**
   - 進入 worktree 目錄執行 `git status --porcelain`，輸出為空即乾淨。
   - 有已追蹤檔案的未提交改動時，不要刪除，回報使用者。
   - 有未追蹤檔案時，判斷其性質：
     - 快取、暫存（例如 CLI 快取、`.temp` 目錄）：可以隨 worktree 刪除。
     - 含密鑰或個人設定的檔案（例如 `.env.local`）：刪除前確認它不會被推上 GitHub，亦不要複製到共享位置。密鑰應以既有的密碼管理位置為準。
     - 含程式成果或文件、且沒有其他副本的檔案：回報使用者。
   - 原因：未追蹤檔案不會出現在 git log 中，最容易被遺漏。
   - 確認沒有程序正在使用該 worktree（例如用 `lsof +D <路徑>` 檢查），也沒有其他 agent 仍在該處工作。使用中的保留；確定是已完成工作遺留的 dev server，可先停止再清理。

5. **存檔並刪除**
   - 每個項目刪除之前重新核對第 2 至 4 步的條件，因為狀態可能在盤點後改變。
   - 先把分支名稱、PR 編號和最尾 commit 記入該專案的 worktree 註冊表，沒有就新開一份，以便日後還原。
   - 已決定不做或 PR 已關閉但未合併的自己分支，先存入 GitHub 標籤：`git tag archive/<分支名> <最尾 commit>`，再 `git push origin archive/<分支名>`。用 `git ls-remote --tags origin archive/<分支名>` 核對標籤指向的 commit 與分支最尾一致；不一致或標籤已存在而指向不同 commit 時立即停止，不用 `--force` 覆蓋。原因：標籤保存的內容可日後救回，本機與遠端分支則不必保留。
   - 已合併的分支不需要標籤。
   - 移除 worktree：`git worktree remove <路徑>`；若有可以安全丟棄的未追蹤檔案而 git 拒絕移除，確認後使用 `--force`。
   - 刪除遠端分支：`git push origin --delete <分支>`。
   - 刪除本機分支：先試 `git branch -d <分支>`。如果被拒絕，而第 2、3 步已確認該分支已合併、已決定不做且已存入標籤，就改用 `git branch -D <分支>`。
   - 原因：`-d` 不以 PR 狀態判斷是否併入，本機 `main` 落後或 squash 合併時會誤拒絕。

6. **處理 detached worktree**
   - detached HEAD 的 worktree 若其 commit 已是 `origin/main` 的祖先，且無未提交內容、無人使用，可直接移除。位於其他 agent 工作區的，先問該 agent。

7. **同步本機 main（如需要）**
   - 確認工作區乾淨（`git status` 為空）且本機 `main` 是 `origin/main` 的祖先後，執行 `git merge --ff-only origin/main`。
   - 不使用 `reset --hard`、`push --force` 或任何會覆蓋內容的操作。若 fast-forward 失敗，停止並回報。
   - 原因：同步本機 `main` 不應冒險覆蓋任何本地改動。

8. **最終核實**
   - 再次執行 `git ls-remote --heads origin`、`git ls-remote --tags origin archive/*`、`git branch --list`、`git worktree list`，確認只剩預期保留的項目，且每個已存檔的分支都有對應標籤。
   - 確認 `main` 本機與遠端一致，正式部署或 `main` 未被改動。
   - 確認每個已刪分支的 commit 都已在註冊表。
   - 清理由其他 agent 執行時，自己再執行一次以上查詢，核實後才向使用者報數字。

## 決策規則
- PR 已合併（或已併入 `origin/main`）、本機與遠端最尾 commit 等於 PR head、無獨有提交、無未提交改動或重要未追蹤檔案、無程序使用：直接刪除，不問使用者。
- 自己的分支屬 PR 已關閉但未合併，或已決定不做：存入標籤並核對後直接刪除，不必問使用者。無法確定是否已決定不做時，回報使用者。
- 有獨有提交、未提交改動或重要未追蹤檔案，且不屬已決定不做：不刪除，回報使用者決定。
- 同事的分支：先問使用者，附上內容簡述和建議；獲批准後先存入標籤、記錄 commit 再刪除。
- 使用者已明確表示「直接刪除」或「只在乎最終結果」時：對安全項目不再中途詢問，只在最後報告結果。
- 絕不刪除 `main` 或長期整合分支（例如 `preview`），除非使用者明確要求。

## 回報格式
只報告最終狀態，包括：
- 已刪除的遠端分支、本機分支、worktree，及已存入標籤的分支名稱；涉及多個專案時，用表格按專案列出數目。
- 保留的項目及保留原因（只限需要使用者決定的項目）。
- 本機 `main` 與遠端是否一致。
- 不要列出過程中的失敗嘗試，也不要重複已完成的中間狀態。

## 避免
- 不用本機 `main` 作為併入判斷的基準。
- 不只看分支名稱或遠端列表，要同時檢查 worktree 的未提交內容。
- 不把密鑰、個人設定或私人資料寫入共享文件、標籤或提交。
- 不為了清理而強制覆蓋、重置或推送本機或遠端內容，包括覆蓋已存在的標籤。
