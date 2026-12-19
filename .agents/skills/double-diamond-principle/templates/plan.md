# {{PLAN_TOPIC}}

> 計畫狀態：{{PLAN_STATUS}}；資訊來源與證據限制：{{SOURCES_AND_EVIDENCE_LIMITS}}

<!-- 計畫狀態說明規格是否已釐清，不代表程式已完成。只記錄有來源的決策；核心問題、範圍或解法尚未定案時標為草稿並列出阻礙。 -->

## 變更內容

{{OVERALL_OUTCOME_SCOPE_AND_CONSTRAINTS}}

<!-- 以下整組三級項目依可觀察能力重複，直到涵蓋本次全部變更；保留穩定 C 編號與全文件唯一的 AC 編號。技術框架寫在整體限制或相關規格，不與功能重複列項。 -->
### {{CHANGE_ID}}：{{CHANGE_TITLE}}

- 對應問題／解法：{{RELATED_PROBLEMS_AND_SOLUTIONS}}
- 實作狀態：{{IMPLEMENTATION_STATUS}}
- 驗收狀態：{{ACCEPTANCE_STATUS}}
- 待完成：{{PENDING_WORK}}

<!-- 實作狀態填「尚未實作／實作中／已實作」；驗收狀態填「未驗證／驗證中／部分通過／未通過／已通過」。兩者分開判定，沒有實際證據不得填已實作或已通過。 -->

#### 行為與系統規格

{{BEHAVIOR_AND_SYSTEM_SPECIFICATION}}

#### 驗收條件

| 編號 | 情境與操作 | 可觀察結果／通過標準 |
| --- | --- | --- |
| {{ACCEPTANCE_ID}} | {{CONDITION_AND_ACTION}} | {{EXPECTED_OBSERVABLE_RESULT}} |

<!-- 跨項條件只定義一次，其他項目引用該 AC；情境需涵蓋關鍵分支與邊界。 -->

#### 實作步驟

1. {{ORDERED_IMPLEMENTATION_STEP_AND_CHECKPOINT}}

#### 實作與驗證結果

{{IMPLEMENTATION_AND_VALIDATION_EVIDENCE_OR_PENDING}}

<!-- 區分預定驗證與已有結果；未執行時填「尚未執行」。已有結果記錄可核對的證據、失敗項與剩餘工作。 -->

## 整體完成條件

- 整體狀態：{{OVERALL_COMPLETION_STATUS}}
- 完成條件：{{ALL_CHANGE_ITEMS_AND_END_TO_END_ACCEPTANCE_GATE}}
- 整體驗證結果：{{OVERALL_VALIDATION_EVIDENCE_OR_PENDING}}

<!-- 列出所有必要項目、端到端流程與必要回歸；只有逐項驗收及整體條件都有實際證據時才標示完成。 -->
