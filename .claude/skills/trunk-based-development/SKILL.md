---
name: trunk-based-development
description: 接收完整需求後判斷是否拆成小需求，從 main 建立一個任務分支，逐項以 TDD 開發、驗收並透過 git-conventional-commit 提交；全部完成且合併前測試通過後，整合回本機 main 並保留任務分支。適用於要求依主幹式開發完成開發任務；單純詢問概念時不操作 Git。
---

# SOP

## Phase 1 -- 收斂並切分完整需求

1. READ 讀取需求說明或需求檔案、專案指示、現有程式與測試，確認完整行為、範圍及整體完成條件。如果需求是從 plan.md 來的，先確認整份計畫有哪些工作、每項目前做到哪裡，再開始開發。
2. DELEGATE 若需求、方案或驗收條件存在阻塞缺口，呼叫 `/double-diamond-principle` 釐清並取得可執行計畫；必要決策完成後續行。
3. THINK 依可觀察行為是否能獨立驗收及其相依關係，判斷完整需求是否需要拆分；需要時依相依順序列出小需求及各自驗收條件，不需要時將完整需求視為單一小需求。保留所有原始要求及整體完成條件，記錄每項狀態與任務邊界。

## Phase 2 -- 切換到主幹

1. READ 執行 `git branch --show-current`，確認目前分支；無法判定時停止並回報。
2. WRITE 若目前不在 `main`，執行 `git switch main`；若 Git 拒絕切換，保留現況並回報錯誤。
3. READ 確認目前位於 `main`，並記錄 `main` 的提交。

## Phase 3 -- 為完整需求建立任務分支

1. THINK 依完整需求產生一個 `<類型>/<簡短英文描述>-<YYYYMMDD>` 分支名稱，以 `git check-ref-format --branch <name>` 驗證並確認名稱未使用。
2. WRITE 確認仍位於 `main` 且 `HEAD` 與前一階段記錄的提交相同後，執行 `git switch -c <name>`；切換失敗時保留現況並回報。

## Phase 4 -- 以 TDD 完成目前的小需求

1. THINK 依既定順序選取第一個尚未完成的小需求，確認其範圍、驗收條件及與其他小需求的邊界。
2. READ 讀取 `rules/TDD與驗收判準.md`，確認目前小需求的測試與驗收方式。
3. WRITE 先為目前小需求的下一個可觀察行為新增或調整測試。
4. READ 執行該測試，確認失敗指向尚未實作的行為；若是測試環境或測試本身錯誤，先修復，不視為有效的失敗測試。
5. WRITE 實作使測試通過的最小變更，視需要重構並重跑相關測試；逐個行為重複 Step 3 至 Step 5，直到目前小需求的行為完成。
6. READ 執行目前小需求的相關測試、受影響的回歸測試及專案建置，對照驗收條件並記錄結果；失敗時修正並重驗，未通過時不進入提交。
7. WRITE 若以 `plan.md` 為需求來源，依實際證據更新目前小需求的實作、驗收與驗證狀態，保留其餘未完成項目及整體完成條件。

## Phase 5 -- 提交目前小需求並前往下一項

1. DELEGATE 呼叫 `/git-conventional-commit` 盤點並提出提交方案，指出只屬於目前小需求且涵蓋全部相關修改的一列與 commit message，請使用者依該 skill 確認該列；若該小需求被拆成多列，先調整小需求邊界或提交提案。即使表格還有其他候選列，也只提交目前小需求的該列；只有獲核准且成功提交一筆 commit 後續行。
2. READ 依 `/git-conventional-commit` 的回報核對該筆 commit 的 SHA、內容與分支，確認目前小需求的修改已完整提交；若有相關遺漏，先在本階段處理。記錄小需求與 commit 的對應，尚有未完成小需求時回到 Phase 4。

## Phase 6 -- 完成整體合併前驗證

1. READ 讀取 `rules/整合回主幹判準.md`，確認每個小需求都已驗收並提交，且任務分支只含本次需求的改動；有缺漏或其他任務的改動時，先處理再重新檢查。
2. READ 在任務分支的最新提交上執行完整需求相關測試、受影響的回歸測試、建置與必要的畫面驗收；全部通過後，記下該提交的完整 SHA，進入 Phase 7。
3. WRITE 驗證失敗時，修復問題；沒有修改檔案就回 Step 2 重驗，有修改則進 Step 4。
4. DELEGATE 為修復產生的修改呼叫 `/git-conventional-commit` 提出提交方案，獲使用者核准並成功提交後，回 Step 1 重新檢查與驗證。

## Phase 7 -- 整合本機主幹並回報結果

1. DELEGATE 執行 `uv run .agents/skills/trunk-based-development/scripts/merge_local_main.py --branch <task-branch> --expected-head <validated-full-sha>`，將任務分支合併到本機 `main`；失敗時停止並回報腳本輸出的錯誤與目前分支。
2. WRITE 合併成功後，讀取 `templates/integration-result.md` 與 `templates/integration-result.example.md`，依骨架和範例填入 Phase 6 紀錄及腳本結果，回報各小需求的提交、驗證結果、本機 `main` 的提交與保留的任務分支。
