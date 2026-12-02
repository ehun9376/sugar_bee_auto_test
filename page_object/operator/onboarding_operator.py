from page_object.core_page.base_operator import BaseOperator
from page_object.locator.common_locator import StorageKey
from page_object.locator.onboarding_locator import OnboardingLocator as L


class OnboardingOperator(BaseOperator):
    def click_next(self) -> None:
        self.driver.click(L.NEXT_BUTTON)

    def click_skip(self) -> None:
        self.driver.click(L.SKIP_BUTTON)

    def click_browse(self) -> None:
        self.driver.click(L.BROWSE_BUTTON)

    def is_step_visible(self, step: int, total: int) -> bool:
        return self.driver.is_visible(L.step_is(step, total), timeout=20_000)

    def get_onboarding_seen(self) -> str | None:
        return self.driver.get_local_storage(StorageKey.ONBOARDING_SEEN)
