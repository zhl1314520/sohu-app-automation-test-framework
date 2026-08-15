from appium import webdriver
from appium.options.android import UiAutomator2Options


def test_open_sohu_news():
    options = UiAutomator2Options()

    options.platform_name = "Android"
    options.device_name = "emulator-5554"
    options.udid = "127.0.0.1:5555"

    options.app_package = "com.sohu.newsclient"
    options.app_activity = (
        "com.sohu.newsclient.boot.activity.SplashActivity"
    )

    driver = webdriver.Remote(
        "http://127.0.0.1:4723",
        options=options,
    )

    driver.implicitly_wait(10)

    print("当前 Package:", driver.current_package)
    print("当前 Activity:", driver.current_activity)

    driver.quit()