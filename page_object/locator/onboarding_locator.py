"""/app/onboarding 新手導覽（5 步）。「升級 VIP」會導到方案頁，不在測試範圍，刻意不定義。"""
from page_object.core_page.core_locator import CoreLocator


class OnboardingLocator:
    NEXT_BUTTON = CoreLocator("「下一步」", '//main//button[normalize-space()="下一步"]')
    SKIP_BUTTON = CoreLocator("「略過」", '//main//button[normalize-space()="略過"]')
    BROWSE_BUTTON = CoreLocator("「先逛逛」", '//main//button[normalize-space()="先逛逛"]')

    @staticmethod
    def step_is(step: int, total: int) -> CoreLocator:
        return CoreLocator(f"導覽第 {step}/{total} 步", f'//main//*[not(*) and normalize-space()="{step} / {total}"]')
