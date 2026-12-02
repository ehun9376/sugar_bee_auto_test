import allure


@allure.feature("Sugarbee UI Test")
@allure.story("多語系")
@allure.title("會員頁英文版沒有未翻譯的介面文字")
@allure.description("前置把會員區語言設為英文；開啟會員頁，收集按鈕、導覽、標題、分頁的文字與 aria-label，"
                    "確認沒有清單外的中文（已知未翻譯的列在 yaml，修好會提醒移除）")
@allure.severity(allure.severity_level.MINOR)
def test_open_member_page_in_english(english_language, i18n_service, path, known_untranslated, allowed):
    i18n_service.open_page_in_english_and_verify(path, known_untranslated, allowed)
