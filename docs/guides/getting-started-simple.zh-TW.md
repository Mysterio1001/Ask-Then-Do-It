# Ask Then Do It 初學者流程

Ask Then Do It 提供 `Full` 與 `Lite` 兩種流程。Full 適合需要完整決策紀錄與高驗證信心的工作；Lite 適合範圍清楚、風險較低，而且希望減少流程文字的工作。

兩種模式都必須先釐清範圍、取得使用者授權、保留現有變更，並誠實回報驗證結果。Lite 比 Full 精簡，但不是跳過風險或驗證。

## 模式優先順序
先選擇使用方式。需要完整流程用 Full；範圍明確的改動可用 Lite。 [Codex](codex.zh-TW.md) · [Claude Code](claude-code.zh-TW.md) · [Generic](generic.zh-TW.md)。

Codex 每次開始操作時，依下列順序判定模式：

1. 目前操作的明確指示，例如「這次用 Full」或「這次用 Lite」。
2. 專案 Config。
3. 使用者 Config。
4. 沒有有效設定時，以 Full 作為 fallback。

目前操作的明確指示只影響這一次，不會寫回 Config。專案 Config 只影響該專案；其他工作階段仍以 Config 為準。Config 的路徑、格式與錯誤處理請見 [Codex Plugin 使用說明](codex.zh-TW.md)。

Generic workflow 沒有讀取 Codex Config 的能力，會改用貼入工作流開頭的預設模式宣告；目前操作的明確指示仍優先，宣告遺失或無效時使用 Full。詳情請見 [Generic 使用說明](generic.zh-TW.md)。

## Full 與 Lite 比較

| 比較項目 | Full | Lite |
| --- | --- | --- |
| 適合情境 | 高風險、跨模組、需求仍需深入確認，或需要完整稽核軌跡 | 範圍清楚、風險較低的小型變更 |
| 問題 | 一次只問一題，直到需求共識 | 每輪最多三個阻塞問題，整批約 500 tokens |
| 流程文件 | 保存需求、專案知識、規格、Ticket 計畫與實作證據 | Change Brief 只顯示在對話中，不建立流程文件 |
| 實作前核准 | 需求、規格、Ticket 計畫共三個核准點 | 一般變更核准一次，指定文字或格式的小改可直接處理 |
| 測試 | 每張 Ticket 可選新增測試、只跑既有測試或略過行為測試 | 不新增或修改測試，也不執行 TDD |
| 驗證 | 依 Ticket 模式與風險執行完整、可追溯的驗證 | 靜態檢查，加上一個成功與一個失敗或邊界路徑 |
| Review | 依十二項視角審查並留下證據，環境支援時由獨立審查者負責 | 同一個 AI 做精簡 Review；修正 findings 前仍需使用者核准 |
| 可追溯性 | 高，可跨工作階段接續 | 較低，新的工作階段不會延續未保存的流程狀態 |

## Full 模式

Full 每次一次只問一個需求問題，也就是「一次問一題」，並保留可以跨工作階段閱讀的文件。Full 有三個正式核准點：需求共識、規格與 Ticket 計畫。

**v1.6.0 如何自動分派 Ticket**

- 你核准計畫後，主代理會先驗證並整合前置工作，再安排依賴這些工作的 Ticket。若你已核准某組 Ticket 平行執行，且其中至少兩張可獨立開工、至少有兩個可用的子代理，主代理就會自動分派。每個子代理負責一張，同時最多三個。
- 每收到一份結果，主代理就會核對，並把下一張可安全開工的 Ticket 分派給新的子代理，不必等整組做完。若一開始只有一張可開工、無法安全平行執行或環境不支援，主代理會逐張實作。若環境只支援對話，主代理會說明如何交接，然後停止。

```mermaid
flowchart TD
    F_STATE["1. 理解現況"]
    F_REQUIREMENTS["2. 取得需求共識<br/>一次問一題"]
    F_REQUIREMENTS_GATE{"核准點 1：核准需求共識？"}
    F_KNOWLEDGE["更新專案知識庫"]
    F_SPECIFICATION["3. 寫規格<br/>行為、失敗方式、範圍"]
    F_SPECIFICATION_GATE{"核准點 2：核准完整規格？"}
    F_TICKETS["4. 規劃垂直 Tickets<br/>決定每張 Ticket 的測試方式"]
    F_TICKET_PLAN_GATE{"核准點 3：核准完整 Ticket 計畫？"}
    F_TEST_CHOICE{"5. 安排可開工的 Ticket<br/>依已核准的測試選擇分流"}
    F_TDD["加上測試<br/>TDD：Red、Green、Refactor"]
    F_DIRECT["略過行為測試<br/>Direct：tests: skipped-by-user"]
    F_EXISTING["只跑既有測試<br/>Direct：記錄實際結果"]
    F_EVIDENCE["6. 留下實作證據<br/>整合變更並驗證整體結果"]
    F_REVIEW["7. 十二項視角 Review"]
    F_COMPLETE["8. 回報完成<br/>證據缺口與殘餘風險"]
    F_ARCHITECTURE["架構改善分析"]

    F_STATE --> F_REQUIREMENTS
    F_REQUIREMENTS --> F_REQUIREMENTS_GATE
    F_REQUIREMENTS_GATE -->|修訂| F_REQUIREMENTS
    F_REQUIREMENTS_GATE -->|核准| F_KNOWLEDGE
    F_KNOWLEDGE --> F_SPECIFICATION
    F_SPECIFICATION --> F_SPECIFICATION_GATE
    F_SPECIFICATION_GATE -->|修訂| F_SPECIFICATION
    F_SPECIFICATION_GATE -->|核准| F_TICKETS
    F_TICKETS --> F_TICKET_PLAN_GATE
    F_TICKET_PLAN_GATE -->|修訂| F_TICKETS
    F_TICKET_PLAN_GATE -->|核准| F_TEST_CHOICE
    F_TEST_CHOICE -->|加上測試| F_TDD
    F_TEST_CHOICE -->|略過測試| F_DIRECT
    F_TEST_CHOICE -->|只跑既有測試| F_EXISTING
    F_EXISTING --> F_EVIDENCE
    F_TDD --> F_EVIDENCE
    F_DIRECT --> F_EVIDENCE
    F_EVIDENCE --> F_REVIEW
    F_REVIEW -->|無阻礙交付的問題| F_COMPLETE
    F_REVIEW -->|已核准局部修正| F_TEST_CHOICE
    F_REVIEW -->|系統性問題| F_ARCHITECTURE
    F_ARCHITECTURE --> F_SPECIFICATION
```

1. **理解現況。** AI 先讀取專案指示、相關程式、測試、設定與目前變更，不碰無關內容。
2. **取得需求共識。** AI 一次只問一個需求問題，附上建議與主要取捨；你核准後才更新專案知識庫，這是第一個核准點。
3. **寫規格。** 規格描述可觀察行為、失敗方式與範圍，不先塞入正式程式碼；完整內容經你核准，這是第二個核准點。
4. **拆成垂直 Tickets。** 每張 Ticket 交付一個可獨立驗證的結果。AI 逐張提供測試建議，提醒執行測試可能增加工時、不加測試會降低信心，再由你一次決定每張 Ticket 的測試方式；完整 Ticket 計畫經你核准，這是第三個核准點。
5. **依測試選擇實作。** 在 Full 內部，新增測試對應 `tdd`，只跑既有測試及略過行為測試都對應 `direct`；使用者不需要用這些內部名稱回答。
6. **留下實作證據。** `$implement-tdd` 依 `Red`、`Green`、`Refactor` 實作並記錄實際測試結果。`$implement-direct` 不修改測試檔。選「只跑既有測試」時記錄相關測試的實際結果；選「略過行為測試」時記錄 `tests: skipped-by-user`。舊版已核准的 direct 計畫維持略過測試。
7. **Review。** 主代理整合所有變更後，依每張 Ticket 核准的測試範圍驗證整體結果，再把核准內容、最終差異與原始驗證結果交給未參與實作的獨立審查者，在全新對話中依十二項視角進行唯讀審查。若無法安排獨立審查，主代理會說明原因，並註明由自己審查。系統性問題先做架構改善分析，再回到規格與 Ticket 計畫。
8. **完成。** 只要還有阻礙交付的問題，即使你拒絕修正，也不能交付。修正經核准並完成後，會重新驗證與審查。主代理會回報實際分工、改為逐張處理的原因、交付內容、驗證結果、證據缺口與殘餘風險。已保存的文件可供下一個工作階段接續。

沉默、無關回覆或 AI 自己更改狀態，都不能代替上述核准。

## Lite 模式

只要求審查時，AI 直接說明發現與依據。若你要求「把首頁按鈕的『送出』改成『確認送出』」，目標唯一、只改顯示、可還原且風險低，這句話就足以授權。AI 核對差異與結果後回報。如果有兩個可能的按鈕、牽涉付款行為，或你要求先看預覽，就先確認。以下是其他變更使用的標準流程。

Lite 用較少流程文字完成已界定的小型工作。它每輪最多三個阻塞問題，只問答案會阻止實作或大幅改變方向的事項。

```mermaid
flowchart TD
    L_STATE["1. 理解現況與風險"]
    L_BLOCKERS["2. 只問阻塞問題<br/>每輪最多三題"]
    L_CHANGE_BRIEF["3. 顯示只存在對話中的 Change Brief<br/>範圍、情境、風險、驗證"]
    L_CHANGE_BRIEF_GATE{"4. 核准完整 Change Brief？<br/>唯一的正式實作前核准點"}
    L_IMPLEMENT["5. 直接實作核准範圍<br/>不改測試、不做 TDD"]
    L_VALIDATE["6. 執行最低驗證<br/>差異、靜態、成功、失敗或邊界"]
    L_VALIDATION_STATUS{"驗證狀態？"}
    L_FIX_VALIDATION["修正適用檢查失敗"]
    L_REVIEW["7. 進行精簡 Review<br/>一次列出所有可處理 findings"]
    L_FINDINGS{"有可處理 findings？"}
    L_CORRECTION_GATE{"核准修正？"}
    L_UNRESOLVED["保留未核准的 findings"]
    L_FIX_REVIEW["修正已核准的 findings"]
    L_COMPLETE["8. 回報結果<br/>驗證缺口、未解決 findings、殘餘風險"]

    L_STATE --> L_BLOCKERS
    L_BLOCKERS --> L_CHANGE_BRIEF
    L_CHANGE_BRIEF --> L_CHANGE_BRIEF_GATE
    L_CHANGE_BRIEF_GATE -->|修訂| L_CHANGE_BRIEF
    L_CHANGE_BRIEF_GATE -->|核准| L_IMPLEMENT
    L_IMPLEMENT -->|出現新行為或擴大範圍| L_CHANGE_BRIEF
    L_IMPLEMENT -->|在核准範圍內| L_VALIDATE
    L_VALIDATE --> L_VALIDATION_STATUS
    L_VALIDATION_STATUS -->|通過或已揭露無法執行| L_REVIEW
    L_VALIDATION_STATUS -->|可修正的失敗| L_FIX_VALIDATION
    L_FIX_VALIDATION --> L_VALIDATE
    L_VALIDATION_STATUS -->|未解決失敗| L_COMPLETE
    L_REVIEW --> L_FINDINGS
    L_FINDINGS -->|否| L_COMPLETE
    L_FINDINGS -->|是| L_CORRECTION_GATE
    L_CORRECTION_GATE -->|不核准| L_UNRESOLVED
    L_UNRESOLVED --> L_COMPLETE
    L_CORRECTION_GATE -->|核准部分或全部| L_FIX_REVIEW
    L_FIX_REVIEW --> L_VALIDATE
```

1. **理解現況與風險。** AI 只檢查和本次工作直接相關的指示、變更、程式、測試、設定與文件，並先判斷是否存在高風險。
2. **只問阻塞問題。** 每輪最多三個阻塞問題，依影響與不確定性排序；每題最多三個短句、只包含一個決定，並提供建議與主要取捨。整批約 `500 tokens`，少於三題就不補問題；超過三題時先問最重要的三題，再依回答重新判斷。
3. **顯示 Change Brief。** Change Brief 約 `800 tokens`，包含目標、範圍、明確不做的事、三到五個可觀察驗收情境、重大風險與預計驗證。若無法在不省略重要資訊的情況下保持精簡，AI 會建議改用 Full。
4. **取得一次核准。** 一般 Lite 變更恰好一個正式核准點：你明確核准完整 Change Brief 後，AI 才能開始修改。Lite 不建立或更新流程文件；Change Brief、進度和 Review 只存在於這次對話。
5. **直接實作核准範圍。** Lite 不新增或修改測試，不使用 `Red`、`Green`、`Refactor`，也不宣稱具備 TDD 同等信心。若需要新的重要行為或擴大範圍，AI 必須停下來重新確認。
6. **執行最低驗證。** AI 檢查最終差異與檔案範圍，執行適用的語法、lint、type-check、build、設定或 schema 等靜態檢查；再用現有聚焦測試或手動 smoke check 驗證一個主要成功路徑，以及一個最重要的失敗或邊界路徑。適用檢查若失敗，修正後必須重跑；無法執行的檢查要說明，已知未解決失敗不能被描述為完成。
7. **進行精簡 Review。** 同一個 AI 檢查 Change Brief 覆蓋、差異範圍、失敗與安全路徑、驗證缺口和殘餘風險。所有可處理 findings 必須同一批列出，取得你的核准後才能修正，並在修正後重跑相關驗證；未核准的項目保持不變並列為未解決。沒有可處理的 findings 時，AI 必須明確回報為零，不得建立空的修正核准點。
8. **完成回報。** 正常完成回報通常約 `500 tokens`，說明交付行為、變更區域、實際驗證與結果、無法執行的檢查、未解決 findings 和殘餘風險。失敗、阻塞、安全問題、缺少或無法取得的證據，以及未解決 findings 都可以讓回報超過預算；不能為了簡短而隱藏任何一項。

## 高風險操作

認證與授權、付款、資料搬移、破壞性資料操作、公開契約、跨模組結構、並行或非同步處理，以及外部副作用，都可能需要 Full 的完整追蹤。

Lite 在動工前若找到這類證據，會說明風險並問你是否要只針對目前操作切換至 Full；你也可以明確接受風險並繼續 Lite。這個選擇不寫入 Config，其他工作階段仍以 Config 為準。

若風險是在實作途中才出現，AI 會停止後續修改並再次詢問。切換到 Full 時會保留目前可觀察的變更，回到最早尚未完成的 Full 核准階段後再繼續；未收到模式決定前不再動工。

## 在 Codex 開始

安裝 Plugin 後，在新的 Codex 任務輸入：

```text
$ask-then-do-it 我想做一個……
```

未特別指定模式時，AI 依 Config 判定 Full 或 Lite。已核准的 Full `direct` Ticket 會交由 `$implement-direct`；Lite 則依上方的單一 Change Brief 流程執行。

## 在 Claude Desktop 或其他 AI 開始

在 Claude Desktop 中，將 Generic ZIP 上傳為 Skill；入口 `SKILL.md` 位於 ZIP 內套件資料夾的根目錄。安全掃描完成後，啟用 Skill 並指定使用 Ask Then Do It。只有文字對話能力的服務，每個新對話可選 `SKILL.md` 使用完整流程，或選 `LITE.md` 使用精簡流程，在同一則訊息貼上全文和需求。Generic workflow 仍限於對話指引，不能宣稱已修改專案檔案或執行驗證。

## 換新工作階段時

新的工作階段會重新判定模式，不會把上次操作的臨時選擇當成預設。Full 可以依已保存的文件接續；Lite 的 Change Brief、核准、進度與 Review 沒有跨工作階段狀態，必要時必須根據目前專案重新整理。

## 最後檢查

- [ ] 模式依目前操作、專案 Config、使用者 Config、Full fallback 的順序決定。
- [ ] Full 的需求、規格與 Ticket 計畫都有核准，並在一次回覆中決定每張 Ticket 的測試方式。
- [ ] Lite 只有一份已核准的 Change Brief，沒有新增測試或流程文件。
- [ ] 實際驗證、無法執行的檢查、未解決 findings 與殘餘風險都有揭露。
- [ ] 高風險切換只影響目前操作，不改變其他工作階段的 Config 行為。


[回到 README](../../README.md)
