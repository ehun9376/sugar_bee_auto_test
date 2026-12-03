import allure


@allure.feature("Sugarbee UI Test")
@allure.story("個人資料")
@allure.title("從導覽列開啟自己的個人頁")
@allure.description("前置用 API 取得自己的個人資料；在會員首頁點導覽列「個人」，確認進入自己的個人頁，暱稱與自我介紹和 API 一致")
@allure.severity(allure.severity_level.CRITICAL)
def test_open_my_profile_from_nav(profile_service, member_home_path, profile_path, my_profile):
    profile_service.open_my_profile_from_nav_and_verify(member_home_path, profile_path, my_profile)


@allure.feature("Sugarbee UI Test")
@allure.story("個人資料")
@allure.title("編輯自我介紹")
@allure.description("前置用 API 備份個人資料；在 /app/settingintro 修改自我介紹並儲存，確認個人頁顯示新內容；測完用 API 還原")
@allure.severity(allure.severity_level.CRITICAL)
def test_edit_my_introduction(restore_my_profile, profile_service, setting_intro_path, profile_path, new_intro):
    profile_service.edit_my_introduction_and_verify(setting_intro_path, profile_path, new_intro)


@allure.feature("Sugarbee UI Test")
@allure.story("個人資料")
@allure.title("編輯身高")
@allure.description("前置用 API 備份個人資料；在 /app/settingprofile 把身高加 1 並儲存，確認導回個人頁且顯示新身高；測完用 API 整包還原")
@allure.severity(allure.severity_level.NORMAL)
def test_edit_my_height(restore_my_profile, profile_service, setting_profile_path, profile_path, delta):
    profile_service.edit_my_height_and_verify(setting_profile_path, profile_path, restore_my_profile, delta)


@allure.feature("Sugarbee UI Test")
@allure.story("個人照片")
@allure.title("上傳並刪除個人照片")
@allure.description("前置用 API 取得照片數並選第一個空格；用 UI 上傳測試圖、確認上傳，API 確認多一張；"
                    "再用 UI 移除同一格並儲存，API 確認回到原本數量（不會動到原有照片）")
@allure.severity(allure.severity_level.NORMAL)
def test_my_photo_full_crud_flow(photo_slot, setting_image_service, user_api_service, member_token,
                                 setting_image_path, profile_path, photo_file, max_photos):
    original, slot = photo_slot
    setting_image_service.upload_my_photo_and_verify(setting_image_path, profile_path, slot, photo_file)
    user_api_service.get_my_photo_count_is_and_verify(member_token, original + 1)
    setting_image_service.delete_my_photo_and_verify(setting_image_path, profile_path, slot, slot)
    user_api_service.get_my_photo_count_is_and_verify(member_token, original)


@allure.feature("Sugarbee UI Test")
@allure.story("語音自介")
@allure.title("錄製語音自介並試聽（不送審）")
@allure.description("前置授權假麥克風；錄音到指定秒數後停止，確認出現試聽與正確長度，按「重新錄製」回到初始狀態（不按「確認送審」）")
@allure.severity(allure.severity_level.MINOR)
def test_record_voice_intro_without_submit(microphone_granted, voice_intro_service, setting_voice_path, seconds):
    voice_intro_service.record_voice_intro_without_submit_and_verify(setting_voice_path, seconds)



@allure.feature("Sugarbee UI Test")
@allure.story("個人資料")
@allure.title("暱稱超過上限時儲存失敗")
@allure.description("前置用 API 備份個人資料；在自我介紹設定頁輸入超過 50 字的暱稱並儲存，確認跳出錯誤提示、停在原頁；"
                    "另一筆檢查提示不應是後端英文原文（目前是，標為 xfail）；測完用 API 還原")
@allure.severity(allure.severity_level.MINOR)
def test_save_too_long_nickname(restore_my_profile, profile_service, setting_intro_path, length, expected_title,
                                forbidden_fragments):
    profile_service.save_too_long_nickname_and_verify(setting_intro_path, length, expected_title, forbidden_fragments)
