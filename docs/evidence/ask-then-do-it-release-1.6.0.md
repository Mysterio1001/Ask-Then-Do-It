# Ask Then Do It 1.6.0 發布紀錄

Status: Completed

Release version: `1.6.0`

GitHub 於台灣時間 2026-12-24 17:28 發布[穩定版 v1.6.0](https://github.com/Mysterio1001/Ask-Then-Do-It/releases/tag/v1.6.0)，Release ID 為 `495890127`。註解標籤 `v1.6.0` 指向發布提交 `fbb2c754f0ae1f894ee9ed45880621b7b38908ba`。

Full 模式由主代理分析相依關係、分派已核准的工作、整合與執行整體驗證。隔離環境最多可同時執行三個 Worker，完成整合後由全新的唯讀代理獨立審查。[派工實測與限制](full-ticket-dispatch.md)

16 項必要檢查均通過。完整測試共 527 項，525 項通過，2 項因 Windows 缺少建立符號連結的權限而跳過。一次建置因 Windows 拒絕目錄更名而復原，重試成功。同一提交的兩份乾淨建置產出 85 個逐檔一致的檔案。Claude 真實主機與模型驗證維持 `not run`。

已從公開網址重新下載 Codex、Generic、Claude Code 三個 ZIP 與 `checksums.sha256`，四個檔案的 SHA-256 均與建置結果一致。另已確認 GitHub 最新穩定版、標籤指向、兩份 Marketplace 設定檔、README 和 12 份指南。[校驗值及檢查結果](ask-then-do-it-release-1.6.0.json)
