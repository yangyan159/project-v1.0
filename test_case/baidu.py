import pytest
import allure
from appium import webdriver
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from appium.options.android import UiAutomator2Options
from selenium.webdriver.common.by import By
from appium import webdriver


# 测试配置
desired_caps = {
    "automationName": "Appium",
    "platformName": "Android",  # 平台名称
    "platformVersion": "3.0.0",  # 移动设备的系统版本号
    "deviceName": "Mate 40 pro",  # 设备名称 安卓可以随意填写
    "appPackage": "com.svw.sc.mos",  # 包名
    "appActivity": "com.svw.sc.mos.views.SplashActivity",  # app入口
    "udid": "FVG0221805005770",  # 连接物理设备的唯一标识
    # 通过命令行 adb devices 查看到UUID
    # 'noReset':True,
    "unicodeKeyboard": True,  # 使用Unicode输入法 支持中文输入
    "resetKeyboard": True,  # 支持重置键盘
    "autoLaunch": False  # 阻止自动启动应用

}

option = UiAutomator2Options().load_capabilities(desired_caps)
TEST_DATA = {
    "valid_user": {"username": "13370031820", "password": "Abc123456"},
    "invalid_user": {"username": "wronguser", "password": "wrongpass"},
    "empty_credentials": {"username": "", "password": ""}
}

driver = webdriver.Remote("http://localhost:4723/wd/hub", desired_caps)
# 通过深层链接直接打开登录页
driver.activate_app("com.yourapp.package")  # 激活应用
driver.start_activity("com.yourapp.package", ".LoginActivity")  # 直接启动登录Activity
# 或使用深层链接（如果支持）
# driver.get("yourapp://login")

# 登陆操作
driver = webdriver.Chrome()
driver.find_element(By.ID, "com.svw.sc.mos:id/tv_normal_default_ok").click()  # 点击同意
time.sleep(10)

driver.find_element(By.ID, "com.svw.sc.mos:id/tv_guide_jump").click()  # 点击跳过
time.sleep(2)

driver.find_element(By.ID, "com.svw.sc.mos:id/img_head").click()  # 点击【头像】
time.sleep(1)
driver.find_element(By.ID, "com.svw.sc.mos:id/imv_avatar").click()  # 点击登录头像


@allure.feature("移动应用登录功能")
class TestAppLogin:
    @pytest.fixture(scope="class")
    def setup(self):
        # 初始化Appium驱动
        self.driver = webdriver.Remote("http://localhost:4723/wd/hub", options=option)
        yield
        self.driver.quit()

    @allure.story("成功登录测试")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_login_success(self, setup):
        with allure.step("输入有效凭证"):
            self.driver.find_element(AppiumBy.ID, "com.your.app:id/username").send_keys \
                (TEST_DATA["valid_user"]["username"])
            self.driver.find_element(AppiumBy.ID, "com.your.app:id/password").send_keys \
                (TEST_DATA["valid_user"]["password"])

        with allure.step("点击登录按钮"):
            self.driver.find_element(AppiumBy.ID, "com.your.app:id/login_btn").click()

        with allure.step("验证登录成功"):
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((AppiumBy.ID, "com.your.app:id/dashboard_title"))
            )
            allure.attach(
                self.driver.get_screenshot_as_png(),
                name="login_success_screenshot",
                attachment_type=allure.attachment_type.PNG
            )

    @allure.story("无效凭证登录测试")
    @allure.severity(allure.severity_level.NORMAL)
    def test_login_invalid_credentials(self, setup):
        with allure.step("输入无效凭证"):
            self.driver.find_element(AppiumBy.ID, "com.your.app:id/username").send_keys \
                (TEST_DATA["invalid_user"]["username"])
            self.driver.find_element(AppiumBy.ID, "com.your.app:id/password").send_keys \
                (TEST_DATA["invalid_user"]["password"])

        with allure.step("点击登录按钮"):
            self.driver.find_element(AppiumBy.ID, "com.your.app:id/login_btn").click()

        with allure.step("验证错误提示"):
            error_msg = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((AppiumBy.ID, "com.your.app:id/error_message"))
            ).text
            assert "Invalid credentials" in error_msg
            allure.attach(
                self.driver.get_screenshot_as_png(),
                name="invalid_credentials_screenshot",
                attachment_type=allure.attachment_type.PNG
            )

    @allure.story("空凭证登录测试")
    @allure.severity(allure.severity_level.MINOR)
    def test_login_empty_credentials(self, setup):
        with allure.step("直接点击登录按钮"):
            self.driver.find_element(AppiumBy.ID, "com.your.app:id/login_btn").click()

        with allure.step("验证表单验证提示"):
            username_error = self.driver.find_element(AppiumBy.ID, "com.your.app:id/username_error").text
            password_error = self.driver.find_element(AppiumBy.ID, "com.your.app:id/password_error").text
            assert "Username is required" in username_error
            assert "Password is required" in password_error
            allure.attach(
                self.driver.get_screenshot_as_png(),
                name="empty_credentials_screenshot",
                attachment_type=allure.attachment_type.PNG
            )
