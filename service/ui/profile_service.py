import allure

from api.model.user_model import UserProfile
from page_object.operator.common_operator import CommonOperator
from page_object.operator.member_home_operator import MemberHomeOperator
from page_object.operator.member_nav_operator import MemberNavOperator
from page_object.operator.profile_operator import ProfileOperator
from page_object.operator.setting_intro_operator import SettingIntroOperator
from page_object.operator.setting_profile_operator import SettingProfileOperator
from page_object.playwright_driver.playwright_driver import PlaywrightDriver


class ProfileService:
    def __init__(self, driver: PlaywrightDriver):
        self.home = MemberHomeOperator(driver)
        self.common = CommonOperator(driver)
        self.nav = MemberNavOperator(driver)
        self.profile = ProfileOperator(driver)
        self.setting_intro = SettingIntroOperator(driver)
        self.setting_profile = SettingProfileOperator(driver)

    @allure.step("UI 從導覽列「個人」開啟自己的個人頁，內容應與 API 一致")
    def open_my_profile_from_nav_and_verify(self, member_home_path: str, profile_path: str,
                                            expected: UserProfile) -> None:
        self._open_member_home(member_home_path)
        self.nav.click_profile_nav()
        assert self.profile.is_url_match(f"{profile_path}\\?id={expected.id}(&|$)"), \
            f"沒有進入自己的個人頁，目前網址 {self.profile.get_current_url()}"
        assert self.profile.is_name_visible(), "個人頁沒有顯示暱稱"
        assert self.profile.get_name() == expected.name, "個人頁暱稱與 API 不一致"
        if expected.introduction:
            assert self.profile.is_introduction_shown(expected.introduction), "個人頁自我介紹與 API 不一致"

    def _open_member_home(self, member_home_path: str) -> None:
        """導覽列在載入後約 0.5 秒會往上位移一格，太早點會點到下一個項目，所以先等候選人卡片出現"""
        self.home.open(member_home_path)
        assert self.home.is_candidate_card_visible(), "會員首頁沒有載入完成"

    @allure.step("UI 編輯自我介紹為 {new_intro}")
    def edit_my_introduction_and_verify(self, setting_intro_path: str, profile_path: str, new_intro: str) -> None:
        self.setting_intro.open(setting_intro_path)
        assert self.setting_intro.is_introduction_input_visible(), "自我介紹欄位沒有出現"
        self.setting_intro.input_introduction(new_intro)
        self.setting_intro.click_save()
        assert self.profile.is_url_match(f"{profile_path}\\?id=\\d+"), "儲存後沒有導回個人頁"
        assert self.profile.is_introduction_shown(new_intro), "個人頁沒有顯示新的自我介紹"

    @allure.step("UI 在基本資料把身高加 {delta} cm 並儲存，個人頁應顯示新身高")
    def edit_my_height_and_verify(self, setting_profile_path: str, profile_path: str, original: UserProfile,
                                  delta: int) -> int:
        """回傳修改後的身高"""
        new_height = int(original.description_data["bodyShapeData"]["height"]) + delta
        self.setting_profile.open(setting_profile_path)
        assert self.setting_profile.is_height_input_visible(), "基本資料頁沒有身高欄位"
        self.setting_profile.input_height(new_height)
        self.setting_profile.click_save()
        assert self.profile.is_url_match(f"{profile_path}\\?id={original.id}(&|$)", timeout=20_000), \
            f"儲存後沒有導回個人頁，目前網址 {self.profile.get_current_url()}"
        assert self.profile.is_appearance_item_visible(f"身高:{new_height} cm"), f"個人頁沒有顯示「身高:{new_height} cm」"
        return new_height

    @allure.step("UI 把暱稱改成 {length} 字並儲存，應跳出「{expected_title}」、停在原頁（訊息不應含 {forbidden_fragments}）")
    def save_too_long_nickname_and_verify(self, setting_intro_path: str, length: int, expected_title: str,
                                          forbidden_fragments: list[str]) -> str:
        """回傳錯誤訊息"""
        self.setting_intro.open(setting_intro_path)
        assert self.setting_intro.is_introduction_input_visible(), "自我介紹設定頁沒有載入"
        self.setting_intro.input_nickname(("test_" + "長" * length)[:length])
        self.setting_intro.click_save()
        assert self.common.is_alert_dialog_visible(), "暱稱過長儲存後應跳出錯誤提示"
        assert self.common.is_alert_dialog_title_visible(expected_title), f"錯誤提示標題應為「{expected_title}」"
        message = self.common.get_alert_dialog_message()
        assert self.setting_intro.is_url_match(f"{setting_intro_path}(\\?|$)"), "儲存失敗應停在原頁"
        leaked = [f for f in forbidden_fragments if f in message]
        assert not leaked, f"錯誤提示直接顯示後端的英文驗證訊息：「{message}」"
        return message
