from urllib.parse import parse_qs, urlparse

import allure

from page_object.operator.avatar_frame_operator import AvatarFrameOperator
from page_object.operator.event_operator import EventOperator
from page_object.operator.line_binding_operator import LineBindingOperator
from page_object.operator.onboarding_operator import OnboardingOperator
from page_object.operator.guide_operator import GuideOperator
from page_object.operator.real_verify_operator import RealVerifyOperator
from page_object.playwright_driver.playwright_driver import PlaywrightDriver


class MiscPageService:
    """頭像框、真人認證、互動指南等只瀏覽的頁面"""

    def __init__(self, driver: PlaywrightDriver):
        self.frame = AvatarFrameOperator(driver)
        self.real_verify = RealVerifyOperator(driver)
        self.guide = GuideOperator(driver)
        self.onboarding = OnboardingOperator(driver)
        self.event = EventOperator(driver)
        self.line = LineBindingOperator(driver)

    @allure.step("UI 開啟頭像框頁，餘額應為 {balance}、使用中為「{frame_name}」（不兌換其他頭像框）")
    def open_avatar_frame_and_verify(self, avatar_frame_path: str, balance: int, frame_name: str) -> None:
        self.frame.open(avatar_frame_path)
        assert self.frame.is_title_visible(), "頭像框頁沒有標題"
        assert self.frame.is_balance_visible(balance), f"頭像框頁蜂蜜餘額應為 {balance}"
        assert self.frame.is_frame_in_use(frame_name), f"使用中的頭像框應為「{frame_name}」"

    @allure.step("UI 開啟真人認證，驗證密語應為「{prefix} + user id 後 {digits} 碼」（不錄影）")
    def open_real_verify_and_verify(self, real_verify_path: str, user_id: int, prefix: str, digits: int) -> str:
        """回傳驗證密語"""
        passphrase = f"{prefix} {str(user_id)[-digits:]}"
        self.real_verify.open(real_verify_path)
        assert self.real_verify.is_passphrase_visible(passphrase), f"驗證密語應為「{passphrase}」"
        return passphrase

    @allure.step("UI 開啟互動指南，點「看全部」應導到 {blog_path}")
    def open_guide_and_verify(self, guide_path: str, heading: str, blog_path: str) -> None:
        self.guide.open(guide_path)
        assert self.guide.is_heading_visible(heading), f"互動指南沒有標題「{heading}」"
        self.guide.click_view_all()
        assert self.guide.is_url_match(f"{blog_path}(\\?|$)"), \
            f"點「看全部」沒有導到 {blog_path}，目前網址 {self.guide.get_current_url()}"

    @allure.step("UI 新手導覽一路按「下一步」到第 {total} 步，按「先逛逛」應回到 {member_home_path}")
    def go_through_onboarding_and_verify(self, onboarding_path: str, total: int, member_home_path: str) -> None:
        self.onboarding.open(onboarding_path)
        for step in range(1, total):
            assert self.onboarding.is_step_visible(step, total), f"沒有顯示第 {step}/{total} 步"
            self.onboarding.click_next()
        assert self.onboarding.is_step_visible(total, total), f"沒有顯示最後一步 {total}/{total}"
        self.onboarding.click_browse()
        assert self.onboarding.is_url_match(f"{member_home_path}(\\?|$)"), \
            f"按「先逛逛」沒有回到會員首頁，目前網址 {self.onboarding.get_current_url()}"
        assert self.onboarding.get_onboarding_seen(), "看完導覽後應記錄 onboardingSeen"

    @allure.step("UI 新手導覽按「略過」，應回到 {member_home_path}")
    def skip_onboarding_and_verify(self, onboarding_path: str, member_home_path: str) -> None:
        self.onboarding.open(onboarding_path)
        assert self.onboarding.is_step_visible(1, 5), "新手導覽沒有顯示第 1 步"
        self.onboarding.click_skip()
        assert self.onboarding.is_url_match(f"{member_home_path}(\\?|$)"), \
            f"按「略過」沒有回到會員首頁，目前網址 {self.onboarding.get_current_url()}"

    @allure.step("UI 開啟已結束的活動頁 {event_path}，應顯示結束訊息，「查看會員方案」導到 {plan_path}")
    def open_ended_event_and_verify(self, event_path: str, heading: str, ended_message: str, plan_path: str) -> None:
        self.event.open(event_path)
        assert self.event.is_heading_visible(heading), f"活動頁沒有標題「{heading}」"
        assert self.event.is_message_visible(ended_message), f"活動頁沒有顯示「{ended_message}」"
        self.event.click_view_plan()
        assert self.event.is_url_match(f"{plan_path}(\\?|$)"), \
            f"沒有導到 {plan_path}，目前網址 {self.event.get_current_url()}"

    @allure.step("UI 開啟 LINE 綁定頁，連結應帶正確的 OAuth 參數（不點擊）")
    def open_line_binding_and_verify(self, line_path: str, authorize_url: str, expected_params: dict) -> dict:
        """回傳連結上的 query 參數"""
        self.line.open(line_path)
        assert self.line.is_bind_link_visible(), "LINE 綁定頁沒有「連結 LINE 帳號」"
        href = self.line.get_bind_link_href()
        assert href and href.startswith(authorize_url), f"連結應以 {authorize_url} 開頭，實際 {href}"
        params = {k: v[0] for k, v in parse_qs(urlparse(href).query).items()}
        for key, value in expected_params.items():
            assert params.get(key) == str(value), f"OAuth 參數 {key} 應為 {value}，實際 {params.get(key)}"
        return params
