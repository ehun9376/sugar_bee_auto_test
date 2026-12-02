import re

import allure

from api.model.honey_model import HoneyPack, HoneyStatus, HoneySummary, HoneyTransaction, LeaderboardEntry
from page_object.operator.honey_operator import HoneyOperator
from page_object.playwright_driver.playwright_driver import PlaywrightDriver


class HoneyService:
    def __init__(self, driver: PlaywrightDriver):
        self.honey = HoneyOperator(driver)

    @allure.step("UI 開啟蜂蜜頁，餘額與等級應與 API 一致")
    def open_honey_page_and_verify(self, honey_path: str, expected: HoneyStatus) -> None:
        self.honey.open(honey_path)
        assert self.honey.is_hub_balance_visible(), "蜂蜜頁沒有顯示餘額"
        assert self.honey.is_hub_balance_showing(str(expected.honey_balance)), \
            f"蜂蜜餘額應為 {expected.honey_balance}，畫面為 {self.honey.get_hub_balance()}"
        level = self.honey.get_hub_level()
        assert level.startswith(f"Lv.{expected.honey_level} "), f"等級應為 Lv.{expected.honey_level}，畫面為 {level}"

    @allure.step("UI 從蜂蜜頁點「{label}」，應導到 {section_path}")
    def open_honey_section_and_verify(self, honey_path: str, label: str, section_path: str) -> None:
        self.honey.open(honey_path)
        assert self.honey.is_section_button_visible(label), f"蜂蜜頁沒有「{label}」按鈕"
        self.honey.click_section(label)
        assert self.honey.is_url_match(f"{section_path}(\\?|$)"), \
            f"點「{label}」沒有導到 {section_path}，目前網址 {self.honey.get_current_url()}"

    @allure.step("UI 在蜂蜜頁點任務「{label}」，應導到 {target_path}")
    def open_honey_task_and_verify(self, honey_path: str, label: str, target_path: str) -> None:
        self.honey.open(honey_path)
        assert self.honey.is_task_visible(label), f"蜂蜜頁沒有「{label}」任務按鈕（任務可能已完成）"
        self.honey.click_task(label)
        assert self.honey.is_url_match(f"{target_path}(\\?|$)"), \
            f"點「{label}」沒有導到 {target_path}，目前網址 {self.honey.get_current_url()}"

    @allure.step("UI 開啟蜂蜜明細，餘額與本月收支應與 API 一致")
    def open_honey_transactions_and_verify(self, transactions_path: str, status: HoneyStatus,
                                           summary: HoneySummary) -> None:
        self.honey.open(transactions_path)
        assert self.honey.is_tx_balance_visible(), "明細頁沒有顯示目前餘額"
        assert self.honey.is_tx_balance_showing(str(status.honey_balance)), \
            f"目前餘額應為 {status.honey_balance}，畫面為 {self.honey.get_tx_balance()}"
        earned = self.honey.get_tx_month_earned()
        assert earned == f"本月賺 +{summary.month_earned}", f"本月賺應為 +{summary.month_earned}，畫面為 {earned}"
        spent = self.honey.get_tx_month_spent()
        assert spent == f"本月花 -{summary.month_spent_abs}", f"本月花應為 -{summary.month_spent_abs}，畫面為 {spent}"

    @allure.step("UI 蜂蜜明細篩選「{label}」")
    def filter_honey_transactions_and_verify(self, transactions_path: str, label: str, direction: str,
                                             transactions: list[HoneyTransaction]) -> int:
        """回傳此分類在 API 中應有的筆數（金額為 0 的紀錄畫面不顯示，不列入）"""
        self.honey.open(transactions_path)
        assert self.honey.is_tx_balance_visible(), "明細頁沒有載入完成"
        self.honey.click_tx_filter(label)
        assert self.honey.is_tx_filter_selected(label), f"篩選「{label}」沒有變成選取狀態"
        expected_count = self._count_transactions(transactions, direction)
        if expected_count == 0:
            assert self.honey.is_tx_empty_message_visible(), f"「{label}」沒有紀錄，應顯示無紀錄提示"
        else:
            assert self.honey.is_tx_empty_message_hidden(), f"「{label}」有 {expected_count} 筆紀錄，不應顯示無紀錄提示"
        return expected_count

    @allure.step("UI 開啟排行榜，我的名次與蜂蜜數應與 API 一致")
    def open_leaderboard_and_verify(self, leaderboard_path: str, expected: LeaderboardEntry) -> None:
        self.honey.open(leaderboard_path)
        assert self.honey.is_lb_my_rank_visible(), "排行榜沒有顯示我的排名"
        rank = self.honey.get_lb_my_rank()
        assert rank == str(expected.rank), f"我的名次應為 {expected.rank}，畫面為 {rank}"
        honey = self.honey.get_lb_my_honey()
        assert honey == str(expected.honey), f"我的蜂蜜數應為 {expected.honey}，畫面為 {honey}"

    @allure.step("UI 開啟蜂蜜商店，餘額與各蜂蜜包的價格、蜂蜜數應與 API 一致（不購買）")
    def open_honey_store_and_verify(self, store_path: str, status: HoneyStatus, packs: list[HoneyPack]) -> int:
        """回傳比對的蜂蜜包數量"""
        self.honey.open(store_path)
        assert self.honey.is_store_balance_visible(), "蜂蜜商店沒有顯示餘額"
        assert self.honey.is_store_balance_showing(f"{status.honey_balance:,}"), \
            f"蜂蜜餘額應為 {status.honey_balance}，畫面為 {self.honey.get_store_balance()}"
        for pack in packs:
            price = f"NT${pack.price_twd:,}"
            assert self.honey.is_store_pack_text_visible(pack.name, price), f"「{pack.name}」價格應為 {price}"
            total = f"{pack.total_honey:,}"
            assert self.honey.is_store_pack_text_visible(pack.name, total), f"「{pack.name}」總蜂蜜應為 {total}"
        return len(packs)

    @allure.step("UI 開啟蜂蜜道具頁，餘額與道具價格應正確（不兌換）")
    def open_honey_shop_and_verify(self, shop_path: str, status: HoneyStatus, items: list[dict]) -> None:
        self.honey.open(shop_path)
        assert self.honey.is_hub_balance_visible(), "道具頁沒有顯示餘額"
        assert self.honey.is_hub_balance_showing(str(status.honey_balance)), \
            f"蜂蜜餘額應為 {status.honey_balance}，畫面為 {self.honey.get_hub_balance()}"
        for item in items:
            assert self.honey.is_shop_item_visible(item["name"], str(item["cost"])), \
                f"沒有「{item['name']}」{item['cost']} 蜂蜜的道具"

    @allure.step("UI 蜂蜜不足時點道具「{name}」（{cost} 蜂蜜），說明應顯示餘額與還差多少（不兌換）")
    def open_shop_item_with_insufficient_honey_and_verify(self, shop_path: str, name: str, cost: int,
                                                          balance: int) -> int:
        """回傳還差的蜂蜜數"""
        shortfall = cost - balance
        assert shortfall > 0, f"餘額 {balance} 已足夠兌換 {cost}，不應執行此測試"
        self.honey.open(shop_path)
        assert self.honey.is_shop_item_visible(name, str(cost)), f"沒有「{name}」{cost} 蜂蜜的道具"
        self.honey.click_shop_item(name, str(cost))
        assert self.honey.is_shop_sheet_visible(name), f"點「{name}」沒有跳出說明"
        assert self.honey.is_shop_sheet_balance_showing(balance), f"說明的目前餘額應為 {balance}"
        assert self.honey.is_shop_sheet_shortfall_showing(shortfall), f"說明應顯示還差 {shortfall}"
        self.honey.click_shop_sheet_close()
        assert self.honey.is_shop_sheet_hidden(name), "按「關閉」後說明沒有關閉"
        return shortfall

    @allure.step("UI 在轉盤頁免費抽一次（不付費重抽）")
    def spin_daily_free_wheel_and_verify(self, wheel_path: str) -> int:
        """回傳抽中的蜂蜜數（抽中 VIP、曝光等非蜂蜜獎品時回傳 0）"""
        self.honey.open(wheel_path)
        if self.honey.is_wheel_modal_free_spin_visible():
            self.honey.click_wheel_modal_free_spin()
        else:
            assert self.honey.is_wheel_free_spin_visible(), "轉盤頁沒有「每日首抽1次」（今天可能已抽過）"
            self.honey.click_wheel_free_spin()
        assert self.honey.is_wheel_result_visible(), "抽完沒有顯示「恭喜抽中」"
        if not self.honey.is_wheel_honey_result_visible():
            return 0
        text = self.honey.get_wheel_honey_result()
        matched = re.search(r"已獲得\s*(\d+)\s*蜂蜜", text)
        assert matched, f"抽中結果格式不對：{text}"
        return int(matched.group(1))

    @staticmethod
    def _count_transactions(transactions: list[HoneyTransaction], direction: str) -> int:
        if direction == "income":
            return sum(1 for t in transactions if t.amount > 0)
        if direction == "expense":
            return sum(1 for t in transactions if t.amount < 0)
        return sum(1 for t in transactions if t.amount != 0)
