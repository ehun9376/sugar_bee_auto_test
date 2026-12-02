import allure


@allure.feature("Sugarbee UI Test")
@allure.story("配對")
@allure.title("從導覽列進入配對頁")
@allure.description("在會員首頁點左側導覽列「配對」，確認進入 /app/match、四個分頁都在，且有候選人卡片與略過 / 喜歡按鈕")
@allure.severity(allure.severity_level.CRITICAL)
def test_open_match_page_from_nav(match_service, member_home_path, match_path):
    match_service.open_match_page_from_nav_and_verify(member_home_path, match_path)


@allure.feature("Sugarbee UI Test")
@allure.story("配對")
@allure.title("配對頁切換分頁")
@allure.description("在配對頁點上方分頁，確認導到對應網址")
@allure.severity(allure.severity_level.NORMAL)
def test_switch_match_tab(match_service, match_path, tab_name, tab_path):
    match_service.switch_match_tab_and_verify(match_path, tab_name, tab_path)


@allure.feature("Sugarbee UI Test")
@allure.story("配對")
@allure.title("略過候選人")
@allure.description("在探索頁按「略過」，確認卡片換成下一位候選人")
@allure.severity(allure.severity_level.CRITICAL)
def test_skip_candidate(match_service, match_path):
    match_service.skip_candidate_and_verify(match_path)


@allure.feature("Sugarbee UI Test")
@allure.story("配對")
@allure.title("喜歡候選人")
@allure.description("前置用 API 確認今日還有喜歡額度；在探索頁按「喜歡」，確認卡片換下一張，且對方出現在「我喜歡的」名單（會消耗 1 次額度）")
@allure.severity(allure.severity_level.CRITICAL)
def test_like_candidate(like_quota_available, match_service, match_path):
    match_service.like_candidate_and_verify(match_path)


@allure.feature("Sugarbee UI Test")
@allure.story("配對")
@allure.title("今日額度用完時按喜歡")
@allure.description("前置用 API 確認今日喜歡額度已用完；按「喜歡」應跳出額度用完選單、卡片不換，只點「繼續瀏覽」，不點任何付費選項")
@allure.severity(allure.severity_level.NORMAL)
def test_like_candidate_when_quota_exhausted(like_quota_exhausted, match_service, match_path):
    match_service.like_candidate_when_quota_exhausted_and_verify(match_path)


@allure.feature("Sugarbee UI Test")
@allure.story("配對")
@allure.title("我喜歡的名單與 API 一致")
@allure.description("前置用 API 取得我喜歡的名單；開啟 /app/likes-sent，確認每個人的名字與年齡都有顯示（不點進個人頁，避免留下瀏覽紀錄）")
@allure.severity(allure.severity_level.NORMAL)
def test_open_likes_sent(match_service, likes_sent_path, likes_sent_users):
    match_service.open_likes_sent_and_verify(likes_sent_path, likes_sent_users)


@allure.feature("Sugarbee UI Test")
@allure.story("配對")
@allure.title("配對列表與 API 一致")
@allure.description("前置用 API 取得配對人數；開啟 /app/matches，確認沒有配對時顯示空狀態、有配對時不顯示")
@allure.severity(allure.severity_level.NORMAL)
def test_open_matches_list(match_service, matches_path, matches_count):
    match_service.open_matches_list_and_verify(matches_path, matches_count)


@allure.feature("Sugarbee UI Test")
@allure.story("配對")
@allure.title("喜歡我的列表與 API 一致")
@allure.description("前置用 API 取得喜歡我的人數；開啟 /app/liked-me，確認沒有人時顯示空狀態、有人時不顯示")
@allure.severity(allure.severity_level.NORMAL)
def test_open_liked_me(match_service, liked_me_path, liked_me_count):
    match_service.open_liked_me_and_verify(liked_me_path, liked_me_count)
