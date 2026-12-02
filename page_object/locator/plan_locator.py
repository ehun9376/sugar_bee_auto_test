"""/app/plan 會員方案頁與 /app/plan/blackcard 黑卡介紹頁。網站目前沒有 data-testid，先用屬性 / 文字定位。
注意：只做瀏覽。「立即用新人價體驗」「立刻訂閱…」「買來送人」「買給自己 開通我的黑卡」都會進入付款，
刻意不定義可點擊的 Locator；subscribe_button_for 只用來確認按鈕文字，Operator 不提供點擊。
"""
from page_object.core_page.core_locator import CoreLocator


class PlanLocator:
    VIP_BENEFITS_HEADING = CoreLocator("「訂閱 VIP 解鎖」權益區", '//main//h3[normalize-space()="訂閱 VIP 解鎖"]')
    BLACK_CARD_DETAIL_BUTTON = CoreLocator("黑卡「了解詳情」按鈕", '//main//button[normalize-space()="了解詳情"]')
    BLACK_CARD_HEADING = CoreLocator("黑卡頁標題", '//main//h1[normalize-space()="黑卡"]')
    ANGEL_CARD_HEADING = CoreLocator("天使卡頁標題", '//main//h1[normalize-space()="天使卡"]')

    @staticmethod
    def plan_option(duration: str) -> CoreLocator:
        """方案卡片上的期間文字，例如「VIP · 3 個月」；點它會選取該方案（只在畫面上切換，不會付款）"""
        return CoreLocator(f"方案「{duration}」", f'//main//p[normalize-space()="{duration}"]')

    @staticmethod
    def plan_price(duration: str) -> CoreLocator:
        # ⚠ 相對位置定位（期間文字前一個區塊裡的價格），卡片結構一改就會壞
        return CoreLocator(f"方案「{duration}」價格",
                           f'//main//p[normalize-space()="{duration}"]/preceding-sibling::div[1]/p')

    @staticmethod
    def subscribe_button_for(price: str, period: str) -> CoreLocator:
        """只用來確認底部訂閱按鈕文字，不可點擊"""
        return CoreLocator(f"訂閱按鈕顯示「{price} / {period}」",
                           f'//main//button[normalize-space()="立刻訂閱，{price} / {period}"]')

    @staticmethod
    def card_price(price_text: str) -> CoreLocator:
        """黑卡 / 天使卡介紹頁的價格段落（文字由多個 span 組成，比對整段文字）"""
        return CoreLocator(f"價格「{price_text}」", f'//main//p[normalize-space()="{price_text}"]')

    @staticmethod
    def black_card_price(price_text: str) -> CoreLocator:
        return CoreLocator(f"黑卡價格「{price_text}」", f'//main//p[normalize-space()="{price_text}"]')
