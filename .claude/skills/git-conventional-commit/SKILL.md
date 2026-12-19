---
name: git-conventional-commit
description: 先確認 Git repository 與修改項目，將已暫存項目全部 unstage 並盤點修改，再以表格提出依目的分組的 Conventional Commits 提案；只提交使用者明確核准的具體修改。當使用者要求規劃或建立 Git commit 時使用。
---

# SOP

## Phase 1 -- 清空暫存區並完成修改盤點

1. DELEGATE 在 repository 根目錄執行 `poetry -C .agents/skills/git-conventional-commit run python scripts/collect_changes.py --repo .`，取得修改盤點結果供下一階段分析；若指令或腳本失敗，向使用者回報錯誤原因與可確認的暫存區現況，並停止後續流程。

## Phase 2 -- 分析並分類修改

1. THINK 依 Phase 1 的盤點結果逐項檢視工作樹與未追蹤內容，判斷每項修改的實際目的並分組；若摘要不足以確認內容，先讀取原檔。需要判斷不同目的能否分組或同檔案的修改能否安全拆分時，先讀取 `rules/修改分組與可拆分判準.md`，再檢查修改區塊並擬定候選 commit。
2. READ `rules/Conventional-Commits-1.0.0-訊息判準.md`。
3. THINK 依已載入判準為每組擬定完整 commit message；無法從 diff 判斷意圖或相容性影響時，在提案中標明待確認事項，不猜測。

## Phase 3 -- 提交表格供使用者確認

1. WRITE 要依盤點結果輸出候選 commit 的 Markdown 確認表格時，先讀取 `rules/修改列表標記與範圍判準.md`、`templates/commit-proposal.md` 與 `templates/commit-proposal.example.md`；依已載入判準與樣板整理每筆候選 commit 的修改範圍並填入表格。
2. WRITE 在表格後請使用者以自然語言確認是否提交當前表格的全部或指定列，確認須涵蓋各列的修改範圍與 commit message；可指定提交順序，未指定時依表格順序。若表格仍有待確認事項，先請使用者釐清；未收到可明確判定提交意圖與核准範圍的回覆前，不暫存或提交。

## Phase 4 -- 依確認順序逐筆暫存並提交

1. READ 收到使用者對當前表格的回覆後，依語意確認提交意圖與核准列（例如「好」核准全部、「第 2 列好」只核准該列，並不限於這些字詞），將其對應到表格中的修改範圍和 commit message，依明示順序或表格順序建立待提交序列。若回覆僅是評價或提問、要求修改表格內容、無法唯一確定核准範圍或訊息，或表格仍有待確認事項，先釐清或重新提案，不開始暫存。
2. READ 對當前一列重新檢查工作樹與 index；若修改內容、範圍或訊息已與確認表格不同，停止並重新提案，不沿用舊授權。
3. WRITE 只暫存當前列核准的修改；遇到局部修改、混合區塊或 index 已有內容時，先讀取 `rules/核准範圍安全暫存判準.md` 並依判準選擇暫存方式。
4. READ 執行 `git diff --cached`，確認 index 恰好包含當前列核准的修改，並另行核對待用的 commit message；無法確認就停止，不以 `git add .` 補齊暫存區。
5. WRITE 以核准訊息執行不帶 `-a` 與路徑參數的 `git commit`；成功取得當筆 SHA 後才回到 Step 2 處理下一列。若 hooks、簽章或其他 Git 步驟失敗，停止後續提交並回報現況，不用跳過檢查的參數重試。
6. READ 回報每筆實際 commit SHA、message、包含的修改與剩餘工作樹／暫存區狀態；若沒有成功提交，明確說明原因。
