# Summary

本文介紹asc-cli與asc-skills工具，旨在解決App Store Connect介面分散、多語系上架繁瑣的問題。asc-cli將上架流程轉為指令列操作，asc-skills則提供模組化技能，讓AI代理能自動處理元數據同步、多語系翻譯、截圖處理、TestFlight分發、審核追蹤及定價同步等任務。開發者只需輸入自然語言指令，AI即可組合對應技能自動執行完整工作流，大幅減少手動操作與遺漏，


---

# @djdksnel
**Snslas** | Fri Apr 10 06:16:47 +0000 2026

如果在蘋果生態上架過 app 一定會用過 App Store Connect 並且所有人都會說有夠難用，頁面非常分散如果要填寫多語系更是痛苦。

TestFlight、metadata、screenshots、review information、pricing 全部都散落在不同頁面結構又相當多層很容易就有東西漏掉修改，如果你有 5 語系就要重複 5 次一樣的動作

asc-cli 就是把這些流程改成可以用指令完成，讓你可以在 cli 裡處理 app、build、TestFlight、metadata、screenshots、pricing、送審和 review 狀態。

雖然 asc-cli 指令相當多但不需要你自己使用，有提供 asc-skills 直接讓 agents 處理就好

總共有以下幾種分組直接把所有 App Store Connect 的功能都取代，唯一需要人類處理的就是按下 提交審查

 

## asc-skills 可以分成這幾組

基礎操作

- asc-cli-usage：列出 asc 指令

- asc-id-resolver：把 app 名稱、版本名稱、群組名稱轉成實際要用的 ID

- asc-workflow：把多步驟工作整理成可重複執行的 workflow

- asc-app-create-ui：如果還沒在 App Store Connect 創建過就用瀏覽器流程建立新 app

商店頁文案與多語系

- asc-metadata-sync：同步 metadata

- asc-localize-metadata：把 metadata 翻譯成多語系後更新到 App Store Connect

- asc-aso-audit：檢查文案與關鍵字是否適當

- asc-whats-new-writer：整理新版本更新文案

- asc-subscription-localization：補齊 subscription 與 IAP 的多語系資料

截圖與素材

- asc-shots-pipeline：從截圖、加外框到上傳的完整段流程

- asc-screenshot-resize：把截圖調整成 App Store Connect 可接受尺寸，並檢查透明背景與色彩設定

Build、TestFlight 與除錯

- asc-xcode-build：處理發布版本相關的 xcode 操作

- asc-build-lifecycle：追蹤 build processing 與清除舊 build

- asc-testflight-orchestration：管理群組、testers、分發與 What to Test

- asc-crash-triage：整理 App Store Connect 上回報的 crash、beta feedback 與效能問題

發布與審核

- asc-release-flow：判斷現在能不能送審以及完整發布流程

- asc-submission-health：送審前檢查、提交、追蹤 review 狀態

訂閱、價格與營收

- asc-ppp-pricing：做不同市場的在地化定價

- asc-revenuecat-catalog-sync：把 App Store Connect 和 RevenueCat 同步

簽章與 macOS

- asc-signing-setup：處理 bundle ID、capabilities、certificates、profiles 各種憑證設置

- asc-notarization：處理 macOS notarization 環境

 

## 實際搭配方式

asc-skills 提供了相當多個 skills 可以使用，但我們不用全部都記得用途只要交給 agents 就能夠處理好了，例如直接說

> 確認目前最新版號並且在本地編輯後直接發佈新版本 TestFlight 與正式版都需要，也同時更新各語系的 what's new 欄位

原本手動步驟流程：build app -> 上傳 build -> 分發到 TestFlight 群組 -> 補 What’s New -> 準備正式版 metadata -> 做送審檢查 -> 提交正式版

使用 asc skills 的搭配：asc-xcode-build + asc-testflight-orchestration + asc-whats-new-writer + asc-release-flow + asc-submission-health

 

> 幫我在 app 新增 en、zh-Hant、ja、zh-Hans、es、de、fr、ko、pt-BR 各種語系的 i18n 並且自己截圖檢查，接著在 App Store Connect 上自己新增 metadata, subscriptions, app info 的多語系版本，並且要自己截圖產生各語系的宣傳文案

原本手動步驟流程：在 App Store Connect 確認各種 metadata 文案 -> 逐個翻 description / keywords / What’s New -> 補 subscription 與 IAP 名稱 -> 準備各語系及尺寸截圖 -> 檢查關鍵字與版面 -> 填寫到 App Store Connect -> 上傳文案截圖

使用 asc skills 的搭配：asc-metadata-sync + asc-localize-metadata + asc-subscription-localization + asc-shots-pipeline + asc-screenshot-resize + asc-aso-audit

 

> 幫我檢查是否有 crash 報告，如果有的話就整理並且找出問題後直接修正，當你自己測試都沒問題時直接發佈 testflight 讓我驗證

原本手動步驟流程：找出對應 build -> 看 crash 與 tester feedback -> 判斷影響範圍 -> 調整 beta 分發或準備新 build

使用 asc skills 的搭配：asc-build-lifecycle + asc-crash-triage + asc-testflight-orchestration

 

這套工具真正解決的問題是將它原本零散、手動、又很容易漏掉的流程，整理成可以重複執行、也可以交給 AI 協助的工作方式。

對常做上架的人來說省下來的不只是時間，更是少掉很多反覆補資料的消耗。

## Link

https://github.com/rudrankriyam/App-Store-Connect-CLI

https://github.com/rudrankriyam/app-store-connect-cli-skills

 
