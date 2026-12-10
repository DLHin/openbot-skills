---
name: branch-and-worktree-cleanup
description: 清理 git 分支與 worktree：逐項核實是否已併入 main、有無未提交檔案或獨有提交，安全者直接刪除，只有含獨有內容時才回報使用者。適用於使用者要求清理舊分支、worktree 或同步本機 main 的任務。
---

## 目標
清理已完成的分支與 worktree，只保留 `main` 及使用者明確要求保留的項目。安全項目直接刪除，不逐項詢問。只有含獨有提交或重要未追蹤檔案時，才回報使用者決定。完成後只報告最終狀態。

## 步驟

1. **先取得最新狀態**
   - 執行 `git fetch origin --prune`，清除已不存在的遠端追蹤分支。
   - 執行 `git worktree list`、`git branch --list`、`git ls-remote --heads origin` 記錄現況。
   - 原因：後續判斷要以最新遠端為準，否則可能誤判分支已存在或已刪除。

2. **逐個分支判斷是否已併入 main**
   - 用 `git merge-base --is-ancestor <分支> origin/main` 判斷是否已併入。以 `origin/main` 為準，不用本機 `main`。
   - 原因：本機 `main` 常落後遠端，用它判斷會把已併入的分支誤判為未併入。

3. **檢查獨有提交**
   - 用 `git log --oneline origin/main..<分支>` 查看分支有冇 `origin/main` 未包含的提交。輸出為空即表示沒有獨有提交。
   - 若有獨有提交，先閱讀標題與內容，判斷是否已被 `main` 以其他形式取代，再決定。如果不能確定是否取代，就回報使用者，不要刪除。

4. **檢查每個 worktree 的未提交內容**
   - 進入 worktree 目錄執行 `git status --porcelain`，輸出為空即乾淨。
   - 有未追蹤檔案時，判斷其性質：
     - 快取、暫存（例如 CLI 快取、`.temp` 目錄）：可以隨 worktree 刪除。
     - 含密鑰或個人設定的檔案（例如 `.env.local`）：刪除前確認它不會被推上 GitHub，亦不要複製到共享位置。密鑰應以既有的密碼管理位置為準。
     - 含程式成果或文件、且沒有其他副本的檔案：回報使用者。
   - 原因：未追蹤檔案不會出現在 git log 中，最容易被遺漏。

5. **刪除安全項目**
   - 移除 worktree：`git worktree remove <路徑>`；若有可以安全丟棄的未追蹤檔案而 git 拒絕移除，確認後使用 `--force`。
   - 刪除遠端分支：`git push origin --delete <分支>`。
   - 刪除本機分支：先試 `git branch -d <分支>`。如果因本機 `main` 落後而被拒絕，而第 2、3 步已確認該分支已併入 `origin/main` 且無獨有提交，就改用 `git branch -D <分支>`。
   - 原因：`-d` 以本機 `HEAD` 判斷是否併入，本機 `main` 落後時會誤拒絕。

6. **處理 detached worktree**
   - detached HEAD 的 worktree 若其 commit 已是 `origin/main` 的祖先，且無未提交內容，可直接移除。

7. **同步本機 main（如需要）**
   - 確認工作區乾淨（`git status` 為空）且本機 `main` 是 `origin/main` 的祖先後，執行 `git merge --ff-only origin/main`。
   - 不使用 `reset --hard`、`push --force` 或任何會覆蓋內容的操作。若 fast-forward 失敗，停止並回報。
   - 原因：同步本機 `main` 不應冒險覆蓋任何本地改動。

8. **最終核實**
   - 再次執行 `git ls-remote --heads origin`、`git branch --list`、`git worktree list`，確認只剩預期保留的項目。
   - 確認 `main` 本機與遠端一致，正式部署或 `main` 未被改動。

## 決策規則
- 已併入 `origin/main`、無獨有提交、無重要未追蹤檔案：直接刪除，不問使用者。
- 有未併入的獨有提交，或有重要未追蹤檔案：不刪除，回報使用者決定。
- 使用者已明確表示「直接刪除」或「只在乎最終結果」時：對安全項目不再中途詢問，只在最後報告結果。
- 絕不刪除 `main`，除非使用者明確要求。

## 回報格式
只報告最終狀態，包括：
- 已刪除的遠端分支、本機分支、worktree。
- 保留的項目及保留原因（只限需要使用者決定的項目）。
- 本機 `main` 與遠端是否一致。
- 不要列出過程中的失敗嘗試，也不要重複已完成的中間狀態。

## 避免
- 不用本機 `main` 作為併入判斷的基準。
- 不只看分支名稱或遠端列表，要同時檢查 worktree 的未提交內容。
- 不把密鑰、個人設定或私人資料寫入共享文件或提交。
- 不為了清理而強制覆蓋、重置或推送本機或遠端內容。
