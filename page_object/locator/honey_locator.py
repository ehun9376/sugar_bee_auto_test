"""/app/honey 蜂蜜頁與子頁（明細、排行榜）。網站目前沒有 data-testid，先用屬性 / 文字定位。
注意：「購買蜂蜜」「蜂蜜商店」及轉盤的「旋轉轉盤」「體驗抽11次」會花錢或花蜂蜜，刻意不定義，避免測試誤點。
蜂蜜商店的蜂蜜包按了就進入購買，store_pack_text 只用來確認顯示，Operator 不提供點擊。
道具頁的道具按了會先跳出說明（不會扣蜂蜜），可以點；說明裡的「使用」按鈕才會兌換，刻意不定義。
"""
from page_object.core_page.core_locator import CoreLocator


class HoneyLocator:
    # ---- /app/honey ----
    # ⚠ 相對位置定位（「蜂蜜餘額」標題所在區塊的下一個區塊裡的數字），結構一改就會壞
    HUB_BALANCE = CoreLocator("蜂蜜頁餘額", '//main//p[normalize-space()="蜂蜜餘額"]/../following-sibling::div[1]//span')
    HUB_LEVEL = CoreLocator("蜂蜜頁等級", '//main//p/span[starts-with(normalize-space(),"Lv.")]')

    @staticmethod
    def hub_balance_is(text: str) -> CoreLocator:
        """餘額載入前會先顯示 0，用「等於預期值」來等畫面更新"""
        return CoreLocator(f"蜂蜜頁餘額為 {text}",
                           f'//main//p[normalize-space()="蜂蜜餘額"]/../following-sibling::div[1]//span[normalize-space()="{text}"]')

    @staticmethod
    def task_button(label: str) -> CoreLocator:
        """今日任務 / 一次性任務的前往按鈕，例如「去錄製」（只導頁，不會完成任務）"""
        return CoreLocator(f"任務「{label}」按鈕", f'//main//button[normalize-space()="{label}"]')

    @staticmethod
    def section_button(label: str) -> CoreLocator:
        return CoreLocator(f"蜂蜜頁「{label}」按鈕", f'//main//button[.//span[normalize-space()="{label}"]]')

    # ---- /app/honey/transactions ----
    # ⚠ 相對位置定位（「目前餘額」下一個區塊裡的數字），結構一改就會壞
    TX_BALANCE = CoreLocator("明細頁目前餘額", '//main//p[normalize-space()="目前餘額"]/following-sibling::div[1]//span')
    TX_MONTH_EARNED = CoreLocator("明細頁本月賺", '//main//span[starts-with(normalize-space(),"本月賺")]')
    TX_MONTH_SPENT = CoreLocator("明細頁本月花", '//main//span[starts-with(normalize-space(),"本月花")]')
    TX_EMPTY_MESSAGE = CoreLocator("明細頁無紀錄提示", '//main//*[normalize-space()="這個分類目前沒有紀錄"]')

    @staticmethod
    def tx_balance_is(text: str) -> CoreLocator:
        """餘額載入前會先顯示 0，用「等於預期值」來等畫面更新"""
        return CoreLocator(f"明細頁目前餘額為 {text}",
                           f'//main//p[normalize-space()="目前餘額"]/following-sibling::div[1]//span[normalize-space()="{text}"]')

    @staticmethod
    def tx_filter_button(label: str) -> CoreLocator:
        return CoreLocator(f"明細篩選「{label}」", f'//main//button[normalize-space()="{label}" and @aria-pressed]')

    @staticmethod
    def tx_filter_selected(label: str) -> CoreLocator:
        return CoreLocator(f"明細篩選「{label}」已選取",
                           f'//main//button[normalize-space()="{label}" and @aria-pressed="true"]')

    # ---- /app/honey/leaderboard ----
    # ⚠ 相對位置定位（「我的排名」區塊下的名次與蜂蜜數），結構一改就會壞
    _MY_ROW = '//main//div[normalize-space()="我的排名"]/following-sibling::div[1]'
    LB_MY_RANK = CoreLocator("排行榜我的名次", f'{_MY_ROW}/div[1]/span')
    LB_MY_HONEY = CoreLocator("排行榜我的蜂蜜數", f'{_MY_ROW}//span[following-sibling::span[normalize-space()="蜂蜜"]]')

    # ---- /app/honey/store 蜂蜜商店（花台幣買蜂蜜） ----
    # ⚠ 相對位置定位（標題旁的餘額數字），結構一改就會壞
    STORE_BALANCE = CoreLocator("蜂蜜商店餘額", '//main//h1[normalize-space()="蜂蜜商店"]/following-sibling::span//span')

    @staticmethod
    def store_balance_is(text: str) -> CoreLocator:
        """餘額載入前會先顯示 0，用「等於預期值」來等畫面更新"""
        return CoreLocator(f"蜂蜜商店餘額為 {text}",
                           f'//main//h1[normalize-space()="蜂蜜商店"]/following-sibling::span//span[normalize-space()="{text}"]')

    @staticmethod
    def store_pack_text(name: str, text: str) -> CoreLocator:
        """蜂蜜包按鈕（aria-label 為包名）裡的文字，例如價格「NT$1,200」或總蜂蜜「3,100」"""
        return CoreLocator(f"蜂蜜包「{name}」的「{text}」",
                           f'//main//button[@aria-label="{name}"]//span[normalize-space()="{text}"]')

    # ---- /app/honey/shop 蜂蜜道具（花蜂蜜兌換） ----
    @staticmethod
    def shop_item(name: str, cost: str) -> CoreLocator:
        return CoreLocator(f"道具「{name}」{cost} 蜂蜜",
                           f'//main//button[.//p[normalize-space()="{name}"] and .//span[normalize-space()="{cost}"]]')

    # ---- 道具說明（點道具後跳出；「使用」按鈕會兌換，刻意不定義） ----
    _SHEET = '//div[contains(@class,"overlay-scrim")]'
    SHOP_SHEET_CLOSE_BUTTON = CoreLocator("道具說明「關閉」", f'{_SHEET}//button[@aria-label="關閉"]', visible_only=True)

    @staticmethod
    def shop_sheet_title(name: str) -> CoreLocator:
        return CoreLocator(f"道具說明「{name}」", f'//div[contains(@class,"overlay-scrim")]//h3[normalize-space()="{name}"]',
                           visible_only=True)

    @staticmethod
    def shop_sheet_balance_is(amount: int) -> CoreLocator:
        # ⚠ 相對位置定位（「目前餘額」旁的數字），結構一改就會壞
        return CoreLocator(f"道具說明目前餘額 {amount}",
                           f'//div[contains(@class,"overlay-scrim")]//span[normalize-space()="目前餘額"]'
                           f'/following-sibling::span[1][normalize-space()="{amount}"]', visible_only=True)

    @staticmethod
    def shop_sheet_shortfall_is(amount: int) -> CoreLocator:
        return CoreLocator(f"道具說明還差 {amount}",
                           f'//div[contains(@class,"overlay-scrim")]//p[normalize-space()="還差 {amount}"]', visible_only=True)

    # ---- /app/honey/wheel 每日轉盤 ----
    # 只認文字為「每日首抽1次」的按鈕：免費次數用完後按鈕會變成「1抽 50」（付費），不會被點到
    WHEEL_FREE_SPIN_BUTTON = CoreLocator(
        "轉盤頁「每日首抽1次」", '//main//button[@aria-label="旋轉轉盤" and normalize-space()="每日首抽1次"]', visible_only=True)
    # 每天第一次進會員區跳出的轉盤視窗（測試的登入狀態已預設跳過，萬一出現就點視窗裡的）
    WHEEL_MODAL_FREE_SPIN_BUTTON = CoreLocator(
        "轉盤視窗「每日首抽1次」",
        '//div[contains(@class,"overlay-scrim")]//button[@aria-label="旋轉轉盤" and normalize-space()="每日首抽1次"]',
        visible_only=True)
    WHEEL_RESULT_TITLE = CoreLocator("轉盤「恭喜抽中」", '//*[not(*) and normalize-space()="恭喜抽中"]', visible_only=True)
    WHEEL_HONEY_RESULT = CoreLocator("轉盤「已獲得 N 蜂蜜」",
                                     '//*[starts-with(normalize-space(),"已獲得") and contains(normalize-space(),"蜂蜜")]',
                                     visible_only=True)
