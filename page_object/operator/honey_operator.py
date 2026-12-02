from page_object.core_page.base_operator import BaseOperator
from page_object.locator.honey_locator import HoneyLocator


class HoneyOperator(BaseOperator):
    # ---- /app/honey ----
    def click_task(self, label: str) -> None:
        self.driver.click(HoneyLocator.task_button(label))

    def is_task_visible(self, label: str) -> bool:
        return self.driver.is_visible(HoneyLocator.task_button(label), timeout=20_000)

    def click_section(self, label: str) -> None:
        self.driver.click(HoneyLocator.section_button(label))

    def is_hub_balance_visible(self) -> bool:
        return self.driver.is_visible(HoneyLocator.HUB_BALANCE, timeout=20_000)

    def get_hub_balance(self) -> str:
        return self.driver.get_text(HoneyLocator.HUB_BALANCE)

    def is_hub_balance_showing(self, text: str) -> bool:
        return self.driver.is_visible(HoneyLocator.hub_balance_is(text))

    def get_hub_level(self) -> str:
        return self.driver.get_text(HoneyLocator.HUB_LEVEL)

    def is_section_button_visible(self, label: str) -> bool:
        return self.driver.is_visible(HoneyLocator.section_button(label), timeout=20_000)

    # ---- /app/honey/transactions ----
    def click_tx_filter(self, label: str) -> None:
        self.driver.click(HoneyLocator.tx_filter_button(label))

    def is_tx_balance_visible(self) -> bool:
        return self.driver.is_visible(HoneyLocator.TX_BALANCE, timeout=20_000)

    def get_tx_balance(self) -> str:
        return self.driver.get_text(HoneyLocator.TX_BALANCE)

    def is_tx_balance_showing(self, text: str) -> bool:
        return self.driver.is_visible(HoneyLocator.tx_balance_is(text))

    def get_tx_month_earned(self) -> str:
        return self.driver.get_text(HoneyLocator.TX_MONTH_EARNED)

    def get_tx_month_spent(self) -> str:
        return self.driver.get_text(HoneyLocator.TX_MONTH_SPENT)

    def is_tx_filter_selected(self, label: str) -> bool:
        return self.driver.is_visible(HoneyLocator.tx_filter_selected(label))

    def is_tx_empty_message_visible(self) -> bool:
        return self.driver.is_visible(HoneyLocator.TX_EMPTY_MESSAGE)

    def is_tx_empty_message_hidden(self) -> bool:
        return self.driver.is_hidden(HoneyLocator.TX_EMPTY_MESSAGE)

    # ---- /app/honey/leaderboard ----
    def is_lb_my_rank_visible(self) -> bool:
        return self.driver.is_visible(HoneyLocator.LB_MY_RANK, timeout=20_000)

    def get_lb_my_rank(self) -> str:
        return self.driver.get_text(HoneyLocator.LB_MY_RANK)

    def get_lb_my_honey(self) -> str:
        return self.driver.get_text(HoneyLocator.LB_MY_HONEY)

    # ---- /app/honey/store ----
    def is_store_balance_visible(self) -> bool:
        return self.driver.is_visible(HoneyLocator.STORE_BALANCE, timeout=20_000)

    def get_store_balance(self) -> str:
        return self.driver.get_text(HoneyLocator.STORE_BALANCE)

    def is_store_balance_showing(self, text: str) -> bool:
        return self.driver.is_visible(HoneyLocator.store_balance_is(text))

    def is_store_pack_text_visible(self, name: str, text: str) -> bool:
        return self.driver.is_visible(HoneyLocator.store_pack_text(name, text))

    # ---- /app/honey/shop ----
    def is_shop_item_visible(self, name: str, cost: str) -> bool:
        return self.driver.is_visible(HoneyLocator.shop_item(name, cost))

    # ---- 道具說明 ----
    def click_shop_item(self, name: str, cost: str) -> None:
        """只會打開說明，不會兌換"""
        self.driver.click(HoneyLocator.shop_item(name, cost))

    def click_shop_sheet_close(self) -> None:
        self.driver.click(HoneyLocator.SHOP_SHEET_CLOSE_BUTTON)

    def is_shop_sheet_visible(self, name: str) -> bool:
        return self.driver.is_visible(HoneyLocator.shop_sheet_title(name))

    def is_shop_sheet_hidden(self, name: str) -> bool:
        return self.driver.is_hidden(HoneyLocator.shop_sheet_title(name))

    def is_shop_sheet_balance_showing(self, amount: int) -> bool:
        return self.driver.is_visible(HoneyLocator.shop_sheet_balance_is(amount))

    def is_shop_sheet_shortfall_showing(self, amount: int) -> bool:
        return self.driver.is_visible(HoneyLocator.shop_sheet_shortfall_is(amount))

    # ---- /app/honey/wheel ----
    def is_wheel_modal_free_spin_visible(self) -> bool:
        return self.driver.is_visible(HoneyLocator.WHEEL_MODAL_FREE_SPIN_BUTTON, timeout=3_000)

    def click_wheel_modal_free_spin(self) -> None:
        self.driver.click(HoneyLocator.WHEEL_MODAL_FREE_SPIN_BUTTON)

    def is_wheel_free_spin_visible(self) -> bool:
        return self.driver.is_visible(HoneyLocator.WHEEL_FREE_SPIN_BUTTON, timeout=20_000)

    def click_wheel_free_spin(self) -> None:
        self.driver.click(HoneyLocator.WHEEL_FREE_SPIN_BUTTON)

    def is_wheel_result_visible(self) -> bool:
        return self.driver.is_visible(HoneyLocator.WHEEL_RESULT_TITLE, timeout=20_000)

    def is_wheel_honey_result_visible(self) -> bool:
        return self.driver.is_visible(HoneyLocator.WHEEL_HONEY_RESULT, timeout=3_000)

    def get_wheel_honey_result(self) -> str:
        return self.driver.get_text(HoneyLocator.WHEEL_HONEY_RESULT)
