import allure

from api.model.coupon_model import UserCoupon
from api.model.user_model import ReferralStats
from page_object.operator.block_operator import BlockOperator
from page_object.operator.coupon_operator import CouponOperator
from page_object.operator.purchase_record_operator import PurchaseRecordOperator
from page_object.operator.referral_operator import ReferralOperator
from page_object.playwright_driver.playwright_driver import PlaywrightDriver


class AccountRecordService:
    """帳號相關的紀錄頁（推薦、折扣券、購買記錄、封鎖名單），只瀏覽並與 API 比對"""

    def __init__(self, driver: PlaywrightDriver):
        self.referral = ReferralOperator(driver)
        self.coupon = CouponOperator(driver)
        self.purchase = PurchaseRecordOperator(driver)
        self.block = BlockOperator(driver)

    @allure.step("UI 開啟推薦好友頁，推薦碼、連結與戰績應與 API 一致")
    def open_referral_and_verify(self, referral_path: str, site_url: str, referral_code: str,
                                 stats: ReferralStats) -> None:
        self.referral.open(referral_path)
        assert self.referral.is_referral_code_visible(), "推薦頁沒有顯示推薦碼"
        code = self.referral.get_referral_code()
        assert code == referral_code, f"推薦碼應為 {referral_code}，畫面為 {code}"
        link = self.referral.get_share_link()
        expected_link = f"{site_url.rstrip('/')}/?c={referral_code}"
        assert link == expected_link, f"專屬連結應為 {expected_link}，畫面為 {link}"
        female = self.referral.get_stat_value("已帶進活躍女會員")
        assert female == str(stats.active_female), f"活躍女會員應為 {stats.active_female}，畫面為 {female}"
        male = self.referral.get_stat_value("已帶進付費男會員")
        assert male == str(stats.paying_male), f"付費男會員應為 {stats.paying_male}，畫面為 {male}"

    @allure.step("UI 開啟我的折扣券，每張券的折扣碼、活動名稱與折抵金額應與 API 一致")
    def open_my_coupons_and_verify(self, coupons_path: str, coupons: list[UserCoupon]) -> int:
        """回傳比對的折扣券數量"""
        self.coupon.open(coupons_path)
        for item in coupons:
            c = item.coupon
            assert self.coupon.is_coupon_code_visible(c.code), f"沒有顯示折扣碼 {c.code}"
            assert self.coupon.is_campaign_name_visible(c.campaign_name), f"沒有顯示活動名稱 {c.campaign_name}"
            if c.discount_type == "fixed":
                text = f"折抵 NT${c.discount_value}"
                assert self.coupon.is_discount_text_visible(text), f"沒有顯示「{text}」"
        return len(coupons)

    @allure.step("UI 開啟購買記錄，總筆數應為 {expected_count}")
    def open_purchase_record_and_verify(self, purchase_record_path: str, expected_count: int) -> None:
        self.purchase.open(purchase_record_path)
        self._verify_purchase_count(expected_count)

    @allure.step("UI 在沒有購買記錄時點「前往方案頁」，應導到 {plan_path}")
    def go_to_plan_from_empty_purchase_record_and_verify(self, purchase_record_path: str, plan_path: str) -> None:
        self.purchase.open(purchase_record_path)
        self._verify_purchase_count(0)
        self.purchase.click_go_to_plan()
        assert self.purchase.is_url_match(f"{plan_path}(\\?|$)"), \
            f"沒有導到 {plan_path}，目前網址 {self.purchase.get_current_url()}"

    @allure.step("UI 開啟封鎖名單，封鎖人數應為 {expected_count}")
    def open_block_list_and_verify(self, block_path: str, expected_count: int) -> None:
        self.block.open(block_path)
        assert self.block.is_title_visible(), "封鎖名單頁沒有標題"
        if expected_count == 0:
            assert self.block.is_empty_message_visible(), "沒有封鎖任何人時應顯示「沒有封鎖的用戶」"
        else:
            assert self.block.is_empty_message_hidden(), f"封鎖了 {expected_count} 人，不應顯示「沒有封鎖的用戶」"

    def _verify_purchase_count(self, expected_count: int) -> None:
        assert self.purchase.is_total_count_visible(), "購買記錄頁沒有顯示總筆數"
        total = self.purchase.get_total_count()
        assert total == str(expected_count), f"總筆數應為 {expected_count}，畫面為 {total}"
        if expected_count == 0:
            assert self.purchase.is_empty_heading_visible(), "0 筆時應顯示「目前沒有購買記錄」"
        else:
            assert self.purchase.is_empty_heading_hidden(), f"有 {expected_count} 筆時不應顯示「目前沒有購買記錄」"
