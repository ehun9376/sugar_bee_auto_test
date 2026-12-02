"""/app/home 會員首頁。網站目前沒有 data-testid，先用屬性 / 文字定位。
注意：候選人卡片的 like、「誰看過我」的解鎖（花蜂蜜）、「誰在附近」的「我已開啟，重新整理」都刻意不定義。
"""
from page_object.core_page.core_locator import CoreLocator


class MemberHomeLocator:
    RECOMMEND_TAB = CoreLocator("推薦分頁", '//main//button[normalize-space()="推薦"]', visible_only=True)
    VISITORS_TAB = CoreLocator("誰看過我分頁", '//main//button[normalize-space()="誰看過我"]', visible_only=True)
    NEARBY_TAB = CoreLocator("誰在附近分頁", '//main//button[normalize-space()="誰在附近"]', visible_only=True)
    # 卡片內的 <a href="/app/user?id=..."> 是 0x0 的空連結，判斷可見要用外層帶 data-video-id 的卡片
    CANDIDATE_CARD = CoreLocator("候選人卡片", '//main//div[starts-with(@data-video-id,"video-")]', visible_only=True)

    # 「誰看過我」分頁
    VISITOR_COUNT = CoreLocator("看過你的人數", '//main//span[starts-with(normalize-space(),"👀") and contains(normalize-space(),"位看過你")]')
    REPLY_COUNT = CoreLocator("回了你的人數", '//main//span[starts-with(normalize-space(),"💬") and contains(normalize-space(),"位回了你")]')
    VISITORS_EMPTY_MESSAGE = CoreLocator("還沒有人瀏覽提示", '//main//p[normalize-space()="還沒有人瀏覽你的個人資料"]')

    # 「誰在附近」分頁（沒有定位權限時）
    NEARBY_PERMISSION_TITLE = CoreLocator("需要定位權限提示", '//main//p[normalize-space()="需要定位權限"]')

    # 「誰在附近」分頁（有定位權限時）
    NEARBY_VIP_LOCK = CoreLocator("附近的人 VIP 限定遮罩", '//main//span[normalize-space()="VIP 會員限定"]', visible_only=True)

    @staticmethod
    def nearby_distance_at(index: int) -> CoreLocator:
        """第 index 張（從 1 開始）附近卡片的距離文字，例如「距離 2公里」"""
        return CoreLocator(f"第 {index} 位的距離", f'(//main//p[starts-with(normalize-space(),"距離 ")])[{index}]')

    # 首頁 banner（輪播；高峰會 banner 不一定出現，不測）
    BLACK_CARD_BANNER = CoreLocator("黑卡 banner", '//main//button[@aria-label="黑卡會員：頂級會籍，首席禮遇，限量席次"]',
                                    visible_only=True)

    @staticmethod
    def candidate_card_at(index: int) -> CoreLocator:
        """第 index 張（從 1 開始）候選人卡片，用來等捲動後載入更多"""
        return CoreLocator(f"第 {index} 張候選人卡片", f'(//main//div[starts-with(@data-video-id,"video-")])[{index}]')
