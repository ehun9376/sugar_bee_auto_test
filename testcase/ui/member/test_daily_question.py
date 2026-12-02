import allure


@allure.feature("Sugarbee UI Test")
@allure.story("每日一問")
@allure.title("每日一問顯示今天的題目")
@allure.description("前置用 API 取得近期題目；開啟 /app/daily-question，確認今天的題目與分類和 API 一致")
@allure.severity(allure.severity_level.NORMAL)
def test_open_daily_question(daily_question_service, daily_question_path, recent_daily_questions):
    daily_question_service.open_daily_question_and_verify(daily_question_path, recent_daily_questions[0])


@allure.feature("Sugarbee UI Test")
@allure.story("每日一問")
@allure.title("每日一問切換日期")
@allure.description("前置用 API 取得近期題目；點日期按鈕，確認顯示的題目與分類和 API 對應那天一致")
@allure.severity(allure.severity_level.MINOR)
def test_switch_daily_question_day(daily_question_service, daily_question_path, recent_daily_questions,
                                   label, day_index):
    daily_question_service.switch_daily_question_day_and_verify(
        daily_question_path, label, recent_daily_questions[day_index])


@allure.feature("Sugarbee UI Test")
@allure.story("每日一問")
@allure.title("每日一問輸入回答但不送出")
@allure.description("前置用 API 確認今天尚未回答；輸入回答後字數更新、送出按鈕變可點，清空後恢復不可點（全程不送出，回答送出後別人看得到）")
@allure.severity(allure.severity_level.MINOR)
def test_type_daily_answer_without_submit(today_question_unanswered, daily_question_service, daily_question_path,
                                          answer):
    daily_question_service.type_daily_answer_without_submit_and_verify(daily_question_path, answer)


@allure.feature("Sugarbee UI Test")
@allure.story("每日一問")
@allure.title("送出每日一問回答")
@allure.description("前置用 API 確認今天尚未回答；輸入正常回答、選「配對限定」後送出，確認顯示「已回答」、我的回答與「僅配對對象可見」（每天只能答一次，已回答時略過，改由修改回答測試）")
@allure.severity(allure.severity_level.NORMAL)
def test_submit_daily_answer(today_question_unanswered, daily_question_service, daily_question_path,
                             answers, visibility_label, visibility_note):
    daily_question_service.submit_daily_answer_and_verify(daily_question_path, answers[0], visibility_label,
                                                          visibility_note)


@allure.feature("Sugarbee UI Test")
@allure.story("每日一問")
@allure.title("修改每日一問回答")
@allure.description("前置用 API 取得今天自己的回答；點「修改」換成另一句正常回答、維持「配對限定」後儲存，確認我的回答已更新（今天還沒回答時略過）")
@allure.severity(allure.severity_level.NORMAL)
def test_edit_daily_answer(today_my_answer, daily_question_service, daily_question_path,
                           answers, visibility_label, visibility_note):
    daily_question_service.edit_daily_answer_and_verify(daily_question_path, today_my_answer, answers,
                                                        visibility_label, visibility_note)



@allure.feature("Sugarbee UI Test")
@allure.story("每日一問")
@allure.title("每日一問回答字數上限")
@allure.description("在回答輸入框逐字輸入超過上限的字數，確認停在上限且字數顯示正確（已回答時進入修改模式後按取消，全程不送出、不儲存）")
@allure.severity(allure.severity_level.MINOR)
def test_type_daily_answer_over_limit(daily_question_service, daily_question_path, max_len, over_by):
    daily_question_service.type_daily_answer_over_limit_and_verify(daily_question_path, max_len, over_by)
