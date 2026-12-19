# Rule 1 - 提交標題須具備正確結構

- Level: `MUST`
- 每筆訊息以描述變更類型的名詞作為 `type`，後面可接括號包住的 `scope`，可再接 `!`，最後接冒號、空格與簡短的變更描述：`<type>[optional scope][!]: <description>`。
- 若使用 `scope`，它須是描述程式碼某個區域的名詞；`scope` 本身並非必要。
- 描述須緊接冒號與空格，概括實際程式碼變更。此規範未要求固定字數上限或特定語言。

## Good Example

- 有類型、可選的範圍，以及緊接冒號與空格的簡短描述。

```text
feat(parser): 支援陣列解析
```

## Bad Example

- 缺少必要的冒號後空格。

```text
feat(parser):支援陣列解析
```

# Rule 2 - 類型須反映變更目的

- Level: `MUST`
- 新增應用程式或函式庫功能時使用 `feat`；修正錯誤時使用 `fix`。
- 其他類型可以使用，例如 `docs`、`test`、`refactor`、`chore`、`build`、`ci`、`style`、`perf`；這些只是可用例子，不構成封閉清單或官方強制類型。
- `fix`、`feat`、重大變更分別對應語意化版本的 PATCH、MINOR、MAJOR 意圖；其他類型本身沒有隱含的版本升級效果，除非帶有重大變更標記。這是訊息語義，不代表執行本 skill 會自動發布版本。

## Good Example

- 文件變更可用額外類型，不必硬寫成新功能。

```text
docs: 更新安裝說明
```

## Bad Example

- 把確定的新功能錯誤分類為修 bug。

```text
fix: 新增匯出報表功能
```

# Rule 3 - 正文與頁腳遵守可選結構

- Level: `MUST`
- 正文可省略；需要補充脈絡時，須在標題後留一個空行再開始正文。正文格式自由，可有多個段落。
- 頁腳可有一個或多個；正文存在時，頁腳須在正文後留一個空行。若沒有正文，頁腳直接置於標題後的空行之後。
- 每個頁腳由符記、分隔符與值組成；分隔符可為 `: ` 或 ` #`。一般符記以 `-` 取代其中的空白，例如 `Reviewed-by`；`BREAKING CHANGE` 是容許空白的例外。
- 頁腳值可跨行並包含空白；解析到下一組有效的符記與分隔符時，前一個值才結束。

## Good Example

- 正文與頁腳各以空行分隔，頁腳使用有效符記與分隔符。

```text
fix(api): 避免重複處理請求

只接受最新請求的回應。

Refs #123
Reviewed-by: Mei
```

## Bad Example

- 正文沒有與標題隔開，且頁腳符記含未轉換的空白。

```text
fix(api): 避免重複處理請求
只接受最新請求的回應。

Reviewed by: Mei
```

# Rule 4 - 重大變更須明確標記並描述

- Level: `MUST`
- 破壞相容性的變更可發生在任何 `type`；須於類型／範圍前綴加 `!`，或在頁腳加入重大變更項目。
- 前綴的 `!` 緊貼冒號之前；使用 `!` 時可省略重大變更頁腳，但標題描述須說明重大變更。
- 使用頁腳時，以大寫 `BREAKING CHANGE: ` 接描述；作為頁腳符記時，大寫的 `BREAKING-CHANGE` 與 `BREAKING CHANGE` 同義。重大變更不得只靠一般正文暗示。
- 判斷是否屬於重大變更須根據實際相容性影響；一般變更不應被誤標。

## Good Example

- `!` 與描述足以指出 API 相容性改變。

```text
feat(api)!: 新增新版查詢介面並移除舊版端點
```

## Bad Example

- 已移除公開端點，卻沒有在前綴或頁腳標示重大變更。

```text
feat(api): 移除舊版查詢端點
```

# Rule 5 - 新擬定的 type 使用小寫，既有訊息依官方格式判讀

- Level: `MUST`
- 本 skill 新擬定的 commit message，其 `type` 一律使用小寫；即使 repository 既有的相同類型使用大寫，新提案仍須寫成小寫。`scope` 可保留專有名詞原有的大小寫。
- 小寫 `type` 是本 skill 的撰寫規範，不是 Conventional Commits 的官方有效性限制。判讀既有訊息時，不得僅因 `type` 或 `scope` 的字母大小寫不同就視為無效；重大變更頁腳的 `BREAKING CHANGE` 仍須依 Rule 4 使用大寫。

## Good Example

- 參考既有的 `Feat(api)` 訊息擬定新提案時，將 `type` 寫成小寫；重大變更頁腳符記維持大寫。

```text
feat(api): 新增批次查詢

BREAKING CHANGE: 舊查詢格式不再支援
```

## Bad Example

- 新提案沿用既有訊息的大寫 `type`，不符合本 skill 的撰寫規範。

```text
Feat(api): 新增批次查詢
```

# Rule 6 - 區分官方建議與本 skill 的操作慣例

- Level: `SHOULD`
- 官方 FAQ 建議：一項變更若符合多種類型，盡可能拆成多筆提交；這項建議不可表述為官方必須遵守的條文。
- 本 skill 的操作慣例：若不同目的的修改無法安全拆分，在確認表格中指出原因並請使用者決定；額外類型命名可參考 repository 既有慣例，但新提案的 `type` 大小寫仍依 Rule 5。
- 未指定提交語言時，標題描述、正文及頁腳中的自然語言說明優先使用繁體中文；`type`、`scope`、`BREAKING CHANGE` 等格式識別字，以及專有名詞、功能名稱與程式識別字可保留原文。使用者若指定語言，依其指定；不得把本 skill 的語言偏好說成 Conventional Commits 的強制規則。

## Good Example

- 對能分開的功能與文件修改各提一筆；描述使用繁體中文，功能名稱保留原文。

```text
1. feat(OAuth): 支援 OAuth 登入
2. docs: 補充報表使用說明
```

## Bad Example

- 把個人偏好冒充官方規範。

```text
Conventional Commits 規定所有訊息都必須使用英文，且只能使用 feat 或 fix。
```
