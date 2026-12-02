"""/app/purchaserecord 購買記錄。網站目前沒有 data-testid，先用文字定位。"""
from page_object.core_page.core_locator import CoreLocator


class PurchaseRecordLocator:
    # ⚠ 相對位置定位（「總筆數」下一個段落），結構一改就會壞
    TOTAL_COUNT = CoreLocator("購買記錄總筆數", '//main//p[normalize-space()="總筆數"]/following-sibling::p[1]')
    EMPTY_HEADING = CoreLocator("沒有購買記錄提示", '//main//h2[normalize-space()="目前沒有購買記錄"]')
    # 只是導到方案頁，不會購買
    GO_TO_PLAN_BUTTON = CoreLocator("「前往方案頁」按鈕", '//main//button[normalize-space()="前往方案頁"]')
