"""/app/avatar-frame 頭像框。網站目前沒有 data-testid，先用屬性 / 文字定位。
注意：其他頭像框要花蜂蜜或限高蜂會，點了可能直接兌換，刻意不定義。
"""
from page_object.core_page.core_locator import CoreLocator


class AvatarFrameLocator:
    TITLE = CoreLocator("頭像框標題", '//main//h1[normalize-space()="頭像框"]')

    @staticmethod
    def balance(amount: int) -> CoreLocator:
        return CoreLocator(f"蜂蜜餘額 {amount}", f'//main//*[@aria-label="蜂蜜餘額 {amount}"]')

    @staticmethod
    def frame_in_use(name: str) -> CoreLocator:
        return CoreLocator(f"使用中的頭像框「{name}」",
                           f'//main//button[@aria-pressed="true" and .//p[normalize-space()="{name}"]]')
