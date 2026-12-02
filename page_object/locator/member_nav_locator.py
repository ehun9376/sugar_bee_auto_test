"""會員區左側（桌機）導覽列。網站目前沒有 data-testid，先用文字定位。"""
from page_object.core_page.core_locator import CoreLocator


class MemberNavLocator:
    # 導覽項目是 <button>，配對頁上方分頁則是 <a role="tab">，用標籤區分
    @staticmethod
    def mobile_tab(label: str) -> CoreLocator:
        """手機版底部導覽（#mobile-tabbar，項目是 div 不是 button）"""
        return CoreLocator(f"底部導覽「{label}」", f'//*[@id="mobile-tabbar"]//div[span[normalize-space()="{label}"]]',
                           visible_only=True)

    @staticmethod
    def nav_item(label: str) -> CoreLocator:
        """導覽項目（桌機為左側、手機為底部；取畫面上看得到的那個）"""
        return CoreLocator(f"導覽列「{label}」", f'//button[.//span[normalize-space()="{label}"]]', visible_only=True)

    MATCH_NAV = CoreLocator("導覽列「配對」", '//button[.//span[normalize-space()="配對"]]', visible_only=True)
    PROFILE_NAV = CoreLocator("導覽列「個人」", '//button[.//span[normalize-space()="個人"]]', visible_only=True)
    WISH_NAV = CoreLocator("導覽列「許願瓶」", '//button[.//span[normalize-space()="許願瓶"]]', visible_only=True)
    CHAT_NAV = CoreLocator("導覽列「聊天」", '//button[.//span[normalize-space()="聊天"]]', visible_only=True)
    PLAN_NAV = CoreLocator("導覽列「會員方案」", '//button[.//span[normalize-space()="會員方案"]]', visible_only=True)
