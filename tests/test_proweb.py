import time
from time import sleep

from pages.login_page import LoginPage


def test_login_chrome(driver_chrome):
    driver_chrome.get("https://my.proweb.uz/log-in?q=/home")
    login_page = LoginPage(driver_chrome)
    login_page.enter_phone_number("998992223626")
    time.sleep(2)
    login_page.click_btn_login()
    login_page.password_enter("_Dj@CE.DbPj2vm3")
    time.sleep(2)
    login_page.click_btn_submit()
    try:
        login_page.click_btn_session()
        time.sleep(2)
        login_page.click_btn_finish()
    except:
        pass