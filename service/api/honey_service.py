import allure

from api.model.honey_model import WheelStatus, HoneyPack, HoneyStatus, HoneySummary, HoneyTransaction, InteractionQuota, LeaderboardEntry
from api.model.user_model import AuthToken
from api.operation.honey_operation import HoneyOperation
from core.rest_client import RestClient


class HoneyApiService:
    def __init__(self, client: RestClient):
        self.honey = HoneyOperation(client)

    @allure.step("API 查詢每日互動額度")
    def get_interaction_quota_and_verify(self, token: AuthToken) -> InteractionQuota:
        status, body = self.honey.get_interaction_quota(token)
        assert status == 200, f"API 查詢互動額度失敗，status={status}"
        assert body and body.success, "API 互動額度回應 success 不為 true"
        return body.data

    @allure.step("API 查詢自己的蜂蜜餘額與等級")
    def get_honey_status_and_verify(self, token: AuthToken) -> HoneyStatus:
        status, body = self.honey.get_honey_me(token)
        assert status == 200, f"API 查詢蜂蜜狀態失敗，status={status}"
        assert body and body.success, "API 蜂蜜狀態回應 success 不為 true"
        assert body.data.honey_balance >= 0, "蜂蜜餘額不應為負數"
        return body.data

    @allure.step("API 查詢蜂蜜明細")
    def get_honey_transactions_and_verify(self, token: AuthToken) -> list[HoneyTransaction]:
        status, body = self.honey.get_honey_transactions(token)
        assert status == 200, f"API 查詢蜂蜜明細失敗，status={status}"
        assert body and body.success, "API 蜂蜜明細回應 success 不為 true"
        return body.data

    @allure.step("API 查詢本月蜂蜜收支")
    def get_honey_summary_and_verify(self, token: AuthToken) -> HoneySummary:
        status, body = self.honey.get_honey_summary(token)
        assert status == 200, f"API 查詢本月收支失敗，status={status}"
        assert body and body.success, "API 本月收支回應 success 不為 true"
        return body.data

    @allure.step("API 查詢排行榜中自己的排名")
    def get_my_leaderboard_entry_and_verify(self, token: AuthToken) -> LeaderboardEntry:
        status, body = self.honey.get_honey_leaderboard(token)
        assert status == 200, f"API 查詢排行榜失敗，status={status}"
        assert body and body.success, "API 排行榜回應 success 不為 true"
        mine = [e for e in body.leaderboard if e.is_current_user]
        assert len(mine) == 1, f"排行榜中自己的資料應有 1 筆，實際 {len(mine)} 筆"
        return mine[0]

    @allure.step("API 取得蜂蜜商店的蜂蜜包")
    def get_honey_packs_and_verify(self, token: AuthToken) -> list[HoneyPack]:
        status, body = self.honey.get_honey_packs(token)
        assert status == 200, f"API 取得蜂蜜包失敗，status={status}"
        assert body and body.success and body.data.packs, "API 沒有任何蜂蜜包"
        return body.data.packs

    @allure.step("API 查詢每日轉盤狀態")
    def get_wheel_status_and_verify(self, token: AuthToken) -> WheelStatus:
        status, body = self.honey.get_wheel(token)
        assert status == 200, f"API 查詢轉盤狀態失敗，status={status}"
        assert body and body.success, "API 轉盤狀態回應 success 不為 true"
        return body.data

    @allure.step("API 免費抽後：今日免費次數應已用掉，餘額應為 {balance_before} + {prize_honey}")
    def get_wheel_after_free_spin_and_verify(self, token: AuthToken, balance_before: int, prize_honey: int) -> int:
        """回傳抽完後的餘額"""
        wheel = self.get_wheel_status_and_verify(token)
        assert not wheel.free_available, "免費抽完後 freeAvailable 應為 false"
        expected = balance_before + prize_honey
        assert wheel.honey_balance == expected, f"餘額應為 {expected}（免費抽不應扣蜂蜜），實際 {wheel.honey_balance}"
        return wheel.honey_balance

    @allure.step("API 取得全部蜂蜜明細（自動翻頁）")
    def get_all_honey_transactions_and_verify(self, token: AuthToken, page_size: int = 100) -> list[HoneyTransaction]:
        page, items = 1, []
        while True:
            status, body = self.honey.get_honey_transactions(token, page=page, page_size=page_size)
            assert status == 200 and body and body.success, f"API 取得蜂蜜明細第 {page} 頁失敗，status={status}"
            items.extend(body.data)
            if len(items) >= body.total or not body.data:
                break
            page += 1
        assert len(items) == body.total, f"明細筆數應為 {body.total}，實際取得 {len(items)}"
        return items

    @allure.step("API 蜂蜜帳目一致：餘額 = 明細加總、累計賺取 = 收入加總、本月收支 = 本月明細")
    def get_honey_ledger_consistent_and_verify(self, token: AuthToken) -> int:
        """回傳餘額"""
        status_info = self.get_honey_status_and_verify(token)
        items = self.get_all_honey_transactions_and_verify(token)
        summary = self.get_honey_summary_and_verify(token)
        total = sum(t.amount for t in items)
        assert status_info.honey_balance == total, f"餘額 {status_info.honey_balance} 應等於明細加總 {total}"
        earned = sum(t.amount for t in items if t.amount > 0)
        assert status_info.total_honey_earned == earned, \
            f"累計賺取 {status_info.total_honey_earned} 應等於收入加總 {earned}"
        month = summary.month_start[:7]
        month_items = [t for t in items if t.created_at[:7] == month]
        month_earned = sum(t.amount for t in month_items if t.amount > 0)
        month_spent = -sum(t.amount for t in month_items if t.amount < 0)
        assert summary.month_earned == month_earned, f"本月賺 {summary.month_earned} 應等於本月收入 {month_earned}"
        assert summary.month_spent_abs == month_spent, f"本月花 {summary.month_spent_abs} 應等於本月支出 {month_spent}"
        return status_info.honey_balance

    @allure.step("API 每日互動額度一致：已用 + 剩餘 = 上限 + 加購")
    def get_interaction_quota_consistent_and_verify(self, token: AuthToken) -> InteractionQuota:
        quota = self.get_interaction_quota_and_verify(token)
        if quota.is_unlimited:
            return quota
        assert quota.used >= 0 and quota.remaining >= 0, f"已用 / 剩餘不應為負數：{quota}"
        assert quota.used + quota.remaining == quota.daily_limit + quota.extra_purchased, \
            f"已用 {quota.used} + 剩餘 {quota.remaining} 應等於上限 {quota.daily_limit} + 加購 {quota.extra_purchased}"
        return quota
