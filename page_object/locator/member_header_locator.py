"""會員區右上角（通知鈴鐺、頭像選單）。網站目前沒有 data-testid，先用屬性 / 文字定位。"""
from page_object.core_page.core_locator import CoreLocator

_AVATAR = '//button[@aria-label="個人" and @aria-expanded]'
_MENU = f'{_AVATAR}[@aria-expanded="true"]/following-sibling::div'


class MemberHeaderLocator:
    AVATAR_BUTTON = CoreLocator("頭像選單按鈕", _AVATAR, visible_only=True)
    # ⚠ 相對位置定位（頭像左邊的區塊），鈴鐺沒有 button / aria-label，結構一改就會壞
    BELL = CoreLocator("通知鈴鐺", f'{_AVATAR}/../preceding-sibling::div[1]', visible_only=True)

    HONEY_FLOATING_BUTTON = CoreLocator("蜂蜜浮動按鈕", '//button[@aria-label="打開蜂蜜中心"]', visible_only=True)

    @staticmethod
    def menu_name(name: str) -> CoreLocator:
        return CoreLocator(f"選單暱稱「{name}」", f'{_MENU}//button[normalize-space()="{name}"]', visible_only=True)

    @staticmethod
    def menu_plan_status(status: str) -> CoreLocator:
        return CoreLocator(f"選單目前方案「{status}」", f'{_MENU}//span[normalize-space()="{status}"]', visible_only=True)

    @staticmethod
    def menu_item(label: str) -> CoreLocator:
        """選單項目（VIP 會員專屬、蜂蜜中心、每日一問、帳號管理、訂閱、登出），點了只會換頁或登出"""
        return CoreLocator(f"選單「{label}」", f'{_MENU}//button[.//span[normalize-space()="{label}"]]', visible_only=True)
