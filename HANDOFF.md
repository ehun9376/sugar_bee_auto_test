# Sugarbee 自動化測試：交接清單

更新：2026-12-02（第一組、第二組都已完成，只剩語音「確認送審」等使用者決定）

## 1. 現況

- 測試對象是**正式站**（https://sugarbee.vip），沒有測試環境。
- 最近一次完整執行：258 passed、3 skipped、3 xfailed，約 12 分鐘。
  - 那次還有 1 個 error：許願瓶的 `region` 欄位今天出現 null，已改成可以是 null，單獨重跑已通過。
  - 3 個 skipped 是每天只能做一次的測試，屬於正常現象。
- 專案不是 git repo，所有變更都沒有 commit。
- 規範寫在 `CLAUDE.md`，請先讀。

## 2. 執行方式

```bash
cd ~/sugar_bee_auto_test
source .venv/bin/activate
pytest                                  # 全部
pytest testcase/ui/member/test_match.py # 單檔
pytest testcase/api                     # 只跑 API 測試
```

- 要不要開瀏覽器視窗：改 `config/config.ini` 的 `[run] headed = true/false`（目前是 `false`）。
- 測試帳號放在 `config/token.json`（已加進 gitignore，不可 commit）。登入狀態會自動寫到 `.auth/member.json`。
- 報告會分版本保存，每次執行 `pytest` 都產生一個新版本：
  - 原始結果存在 `allure-results/<開始時間>[_label]/`；有安裝 allure CLI 的話，報告會產生在 `allure-report/<同名>/`。
  - `allure-report/latest` 永遠指向最新的版本。
  - 想加上版本號，用 `pytest --run-label v1.2`，資料夾名稱會變成 `20261202-150030_v1.2` 這種格式。
  - `allure-report/index.html` 是版本清單頁，每次跑完會自動更新。最新的版本在最上面，每一列有通過、失敗、略過數和 git commit，點進去就是該版的報告。
  - 開啟方式建議用 `allure open allure-report`。直接打開 index.html 的話，部分瀏覽器會一直停在 Loading。
  - 改成分版本之前的舊累積報告，搬到了 `allure-report/legacy/`，在版本清單裡顯示為「改成分版本前」。
  - 每一版的報告首頁會顯示 Environment：run_id、base_url、git commit、worker 數。
  - 產生新報告前，會沿用上一版的 history，所以趨勢圖可以比較各版本的結果。
  - `allure-results/` 根目錄下約有 5 萬個檔案，是改成分版本之前累積的舊結果，沒有刪除。新版本只讀自己的資料夾，不受影響。

## 3. 結構

| 目錄 | 內容 |
|---|---|
| `core/`、`common/`、`page_object/core_page/`、`page_object/playwright_driver/` | 底層框架（改動前要先問使用者） |
| `page_object/locator/`、`page_object/operator/` | UI 的 Locator / Operator |
| `api/path/`、`api/model/`、`api/operation/` | API 的 Path / Model / Operation |
| `service/ui/`、`service/api/` | Service（業務流程與 assert） |
| `testcase/ui/` | 公開頁 UI 測試（不需登入） |
| `testcase/ui/member/` | 會員區 UI 測試（conftest 會先用 API 登入，再寫入 storage_state） |
| `testcase/api/` | API 測試（robots、sitemap、manifest、斷連結） |
| `data/ui_test_case.yaml`、`data/api_test_case.yaml` | 測試資料，由各資料夾 conftest 的 `PARAMS` 帶入 |

使用者後來同意擴充 driver，目前新增了這些方法：

| 用途 | 方法 |
|---|---|
| 元素狀態與屬性 | `is_hidden`、`get_attribute`、`count` |
| 頁面資訊 | `get_title`；`goto` 改成回傳狀態碼 |
| 視窗與注入腳本 | `set_viewport`、`add_init_script`、`set_local_storage_before_load` |
| 網路攔截與錯誤收集 | `mock_response`、`abort_request`、`start_error_capture`、`wait_for_idle` |

另外 `wait_for_url` 改成輪詢，原因是原本的寫法遇到頁面載入後才導頁時會誤判。

## 4. 使用者的指示

**可以做：**
- 會改動自己帳號的操作，但測完一定要還原：
  - 個人資料、自我介紹、身高：用 API 整包還原
  - 密碼：真的改，測完用 API 改回
  - 電子郵件通知：用 API 設回開啟
- 配對（按喜歡）。
- 每日一問的回答，可見範圍限「配對限定」，內容要用正常的句子。
- 給定位權限。

**不可以做：**
- 傳訊息給別人。
- 訂閱、付款。

**第二類（使用者已同意，但還沒開始做）：**
- 轉盤（每次 50 蜂蜜）
- 照片上傳 / 刪除
- 語音自介

## 5. 待辦

1. **語音自介「確認送審」：等使用者決定。**
   - 假麥克風錄到的是嗶聲，送出後會進人工審核；通過的話別人聽得到，而且 +150 蜂蜜。
   - 送出後刪除語音的方式還沒找到。
   - 目前的測試只做到送出前，「確認送審」的 Locator 沒有定義。
2. **首頁篩選：無法從 UI 測。** 免費會員的首頁沒有篩選介面，暫時跳過。
3. **建議項目（還沒做）：** 跨瀏覽器（Firefox、WebKit）、CI（GitHub Actions）、無障礙檢查（axe）。
4. **需要第二個測試帳號才能測：** 聊天、雙方配對、封鎖、檢舉、送禮物、看別人的個人頁。

## 5-1. 這一輪新增的測試

**第一組**
- 會員區英文版：9 頁的翻譯檢查，已知未翻譯的列在 yaml 的 `known_untranslated`。
- 手機版底部導覽：`#mobile-tabbar`。
- 每日免費轉盤：一天只能跑一次。
- 照片上傳 / 刪除：`test_my_photo_full_crud_flow`。
- 語音自介錄音和試聽：不送審。

**第二組**
- API 未授權存取（20 支 API）。
- 蜂蜜帳目一致、每日額度一致。
- 每日登入獎勵不重複發放。
- 已登入時開訪客頁會導到首頁。
- 登入後回到原頁（xfail）。
- 登出後按上一頁。
- 字級、語言、深色模式在重新整理後保留。
- 載入時間門檻。

**其他調整**
- 每天第一次進會員區時跳出的「每日幸運轉盤」視窗：登入狀態會預先寫入 `dailyWheelDismissedDate`（今天，台灣時間），避免擋住其他測試。
- 啟動瀏覽器時加了假麥克風 / 相機的參數（`testcase/conftest.py`）。
- 各個 Path 的認證 header 統一改用 `api/path/auth_header.py` 的 `with_auth`；token 傳 None 時不帶 Authorization。
- driver 再新增了這些方法：`get_all_texts`、`get_all_attributes`、`upload_via_file_chooser`、`go_back`、`reload`、`get_navigation_timing`。

## 6. 注意事項

- **改密碼測試**（`test_change_password_full_flow`）：
  - 臨時密碼是「原密碼 + `Tmp9`」，teardown 會改回原密碼。
  - 萬一沒改回，用這個規則登入後手動改回。
- **平行執行**：`pytest.ini` 設定 `-n 4`，4 個 worker 同時跑，完整測試約 4 分 45 秒。要改回單一程序，執行 `pytest -n 0`。
  - **帳號鎖** `.auth/account.lock`：改密碼的測試全程持有；所有登入動作也要先拿到這把鎖才能登入。
  - **群組鎖** `.auth/group_*.lock`：同一群組的測試共用一把鎖，不論分到哪個 worker 都會依序執行。群組對照表是 `testcase/conftest.py` 的 `SERIAL_GROUPS`（個人資料、蜂蜜餘額、滑卡）。新增會改帳號資料的測試時，記得加進對照表。
  - **為什麼不用 xdist 的 `--dist loadgroup`**：在 pytest 9.2 + xdist 3.8 下它沒有作用，曾因此讓兩個個人資料測試同時執行，把自我介紹寫壞（已用 API 改回「我超帥」）。
  - **登入狀態檔**：每個 worker 各寫一份 `.auth/member_gw*.json`。
- **每天只能做一次的測試**：每日一問的送出 / 修改、按喜歡（每天 3 次）。條件不符時會自動略過，所以每次跑都會有 2 到 3 個 skipped，這是正常的。
- **電子郵件通知的還原**：後端沒有讀取這個設定的 API，只能還原成「開啟」。
- **不定義危險按鈕**：購買、付款、使用道具、搭話、去聊天、公開回答、刪除帳號這些按鈕，Locator 一律不定義，避免誤點。之後新增 Locator 時請維持這個原則。
- **網站偶爾很慢**：正式站偶爾回應較慢，個別測試可能逾時（等待上限是 20 秒）。如果常常發生，可以考慮拉長到 30 秒。

## 7. 已知問題（測試中標成 xfail 或列在 known 清單）

| 問題 | 測試裡的處理 |
|---|---|
| 電子郵件通知開關重新整理後一律顯示「開啟」 | xfail |
| 首頁有 React hydration 錯誤 #418 | xfail，原因寫在 yaml 的 `known_issue` |
| 首頁連到 7 篇不存在的文章；6 篇文章連到 `dating-profile-examples.`（網址結尾多一個句點） | 列在 `data/api_test_case.yaml` 的 `known_broken` |

xfail 和 `known_broken` 的規則：問題修好後，測試會失敗，提醒把標記或清單項目拿掉。

## 8. 發現的網站問題（建議回報）

**安全**
- 登出、改密碼之後，舊的 token 都還能用（後端沒有撤銷 token）。
- 網路一直斷線時，前端會把使用者登出並清掉 storage。
- 「403 但不是停權」也會被登出。
- 免費會員可以打開 `/app/plan/welcome`（顯示「黑卡已開通」）和 `/app/plan/blackcard/apply`，沒有權限檢查。

**資料**
- `/app/settingintro` 儲存時沒有送出 `income`，後端又整包覆蓋，所以收入資料會被清掉。測試帳號的 income 已經因此遺失。
- `/user/referral/me` 回傳的推薦碼是 null，但 `/user/me` 有推薦碼。
- 導覽列「聊天」的數字顯示 3，首頁也寫「3 位女性會員在等你回覆」，但聊天列表是 0 則對話。

**SEO**
- 404 頁面的內容和 title 跟首頁一模一樣，還有兩個重複的 meta description。
- 頁尾連結是 `<div href="/policy">`，不是真正的連結。
- 首頁 JSON-LD 宣告了站內搜尋 `?q=`，但網站上沒有搜尋功能。
- 7 個部落格分類 / 城市頁沒有文章，卻設成 index。
- 87 個 `/blog/tag/*` 標籤頁只出現在 sitemap，網站上沒有任何連結指向它們。

**安全性與 API 合約（`testcase/api/test_security.py`）**
- 網站缺少 CSP、Referrer-Policy、Permissions-Policy，回應還帶 `X-Powered-By: Next.js`。
- API 完全沒有安全標頭，而且帶 `X-Powered-By: Express`。
- JWT 有效期 30 天，payload 直接包含 email；加上登出、改密碼都不會撤銷 token，外洩後 30 天內都能用。
- CORS 正常：只允許 `https://sugarbee.vip`。
- API 合約：13 支 API 的回應欄位和型別都定義在 `api/model/contract_model.py`，目前全部符合。

**手機排版、SEO、英文版、無限捲動**
- **手機排版：** 16 頁在 390px 寬度下檢查橫向捲軸；只有首頁溢出 4px，已標成 xfail。
- **部落格文章 SEO：** sitemap 裡 9 篇文章全部正確，包括 title、h1、canonical、og 標籤、og:image 能打開、JSON-LD。
- **公開頁英文版：** 語言同時看 cookie 和 localStorage 的 `sugarbee-lang`。
  - 登入頁、註冊頁：只剩「切換深色模式」（aria-label）沒翻譯。
  - 紳士專區、女性專區、關於我們：大部分的標題和按鈕都沒翻譯。
  - 首頁、部落格：只檢查到文章標題這類中文內容，沒有列入測試。
- **首頁無限捲動：** 捲到底會依序載入第 2、3、4 頁，候選人不重複。

**失敗重跑、轉址、快取、破圖、無障礙**
- **失敗自動重跑：** `pytest.ini` 加了 `--reruns 1 --only-rerun …`，只有網路類錯誤（`net::ERR_`、`ConnectionError`、`ReadTimeout`）才會重跑一次。功能性的失敗不會重跑，避免按讚、送出這類會改到帳號的動作被做兩次。
- **轉址（API）：**
  - http → https、www → 不帶 www 都是 301 永久轉址，路徑和查詢參數都會保留。
  - `http://www.…` 要轉兩次才到正確網址，可以考慮合併成一次。
- **快取（API）：**
  - HTML 是 `max-age=0`，只在 CDN 快取 60 到 300 秒，瀏覽器每次都會確認有沒有新版。
  - `/_next/static` 的檔案設定 `immutable` 並快取一年，設定正確。
- **破圖（UI，只檢查公開頁）：** 6 頁都沒有破圖。會員首頁偶爾會出現其他會員的照片在 CDN 上載不到（例如 user 21516 的照片），但會員照片是隨機出現的，所以沒有寫成測試，只回報。
- **圖示按鈕名稱（UI）：**
  - 公開頁每頁都有 1 個沒有名稱的按鈕，是手機版側邊選單的關閉按鈕。
  - 會員頁的 5 頁都是 0 個。
  - 右上角的通知鈴鐺是一個可點擊的 `div`，不是 `button`，所以這項檢查抓不到它。螢幕閱讀器也無法把它當成按鈕，已列為要回報的問題。

**Core Web Vitals、鍵盤、輸入上限、多分頁登出**
- **Core Web Vitals：**
  - 公開頁的版面跳動（CLS）都接近 0，最大內容出現時間（LCP）都在 0.8 秒以內，屬於「良好」。
  - **會員首頁很差：** 候選人區塊在 API 回來後整塊跳動，桌機 CLS 約 0.17~0.6、手機約 0.7~0.9（「差」的門檻是 0.25），LCP 約 3.9 秒，已標成 xfail。
  - 其他會員頁都正常。
- **鍵盤操作：**
  - Tab 鍵的順序正確：信箱 → 密碼 → 忘記密碼 → 登入。
  - **在密碼欄按 Enter 不會送出登入**，只能用滑鼠點按鈕，已標成 xfail。
- **每日一問的字數上限：**
  - 一個字一個字打，會停在 100 字。
  - 但一次貼上超過 100 字時，整段會被丟掉，而不是截成 100 字（只回報，沒有寫成測試）。
- **自我介紹、暱稱、理想對象：** 前端都沒有 `maxlength` 限制，後端有沒有上限還沒測，因為要實際送出才知道。
- **多分頁登出：**
  - 分頁 A 登出後，分頁 B 的下一個動作會被導回登入頁，這部分正確。
  - 但分頁 B 不會即時同步登出，閒置時畫面上還留著會員的內容；網站可以監聽 storage 事件來即時同步（只回報）。

**個人資料欄位長度（後端）**
- **暱稱：** 後端限制 50 字，超過會回 400。但前端沒有 `maxlength`，使用者在 UI 輸入超過 50 字時，錯誤提示會直接顯示後端的英文訊息 `"name" length must be less than or equal to 50 characters long`，已標成 xfail。
- **自我介紹、理想對象：** 後端**完全沒有長度上限**，100,000 字照單全收，已標成 xfail。這可能被拿來灌資料庫、拖慢個人頁，建議訂一個上限，例如 1,000～2,000 字。
- **測試方式：** 前後都用 API 備份並整包還原，並加進 `my_profile` 群組，跟其他改個人資料的測試錯開執行。

**這一輪新發現**
- 不帶 token 呼叫會員 API 時回 400，依 HTTP 規範應為 401（帶假 token 時正確回 401）。
- 登入後一律導到 `/app/home`，原本要去的頁面沒有保留（已寫成 xfail）。
- 會員區英文版還沒翻譯的地方：
  - 配對頁的「喜歡」「略過」「關閉提示」（都是 aria-label）
  - 方案頁的「了解詳情」

**UX 與文案**
- 會員區導覽列在載入後約 0.5 秒會往上位移一格，太早點會點到下一個項目。
- 信箱格式錯誤的提示有三種寫法：
  - 註冊頁：「請輸入有效電子郵件」
  - 信箱驗證頁：「請輸入有效的電子信箱」
  - 忘記密碼頁：「請輸入正確的電子信箱」
- 轉盤的「抽獎機率說明與規範」點了沒有反應。
- 道具在蜂蜜不足時，「使用」按鈕仍然可以點。
- 語言選單只有中文和英文；打包檔裡有韓文翻譯，但選單上沒有。
- `/app/double11` 活動已結束，頁面還在。
- 個別按鈕沒有 `aria-label`，例如通知鈴鐺。
