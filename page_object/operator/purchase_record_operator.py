from page_object.core_page.base_operator import BaseOperator
from page_object.locator.purchase_record_locator import PurchaseRecordLocator


class PurchaseRecordOperator(BaseOperator):
    def click_go_to_plan(self) -> None:
        self.driver.click(PurchaseRecordLocator.GO_TO_PLAN_BUTTON)

    def is_total_count_visible(self) -> bool:
        return self.driver.is_visible(PurchaseRecordLocator.TOTAL_COUNT, timeout=20_000)

    def get_total_count(self) -> str:
        return self.driver.get_text(PurchaseRecordLocator.TOTAL_COUNT)

    def is_empty_heading_visible(self) -> bool:
        return self.driver.is_visible(PurchaseRecordLocator.EMPTY_HEADING)

    def is_empty_heading_hidden(self) -> bool:
        return self.driver.is_hidden(PurchaseRecordLocator.EMPTY_HEADING)
