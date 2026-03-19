# pages/login_page.py
"""登录页 Page Object"""

from common.base_page import BasePage


class LoginPage(BasePage):
    """登录页封装"""

    # ==================== 元素定位 ====================
    INPUT_USERNAME = "#username"
    INPUT_PASSWORD = "#password"
    BTN_LOGIN = "button[type='submit']"
    MSG_ERROR = ".error-message"
    MSG_SUCCESS = ".welcome"
    LINK_REGISTER = "a[href*='register']"
    CHECKBOX_REMEMBER = "#remember"

    # ==================== 页面操作 ====================

    def open(self, base_url: str = ""):
        """打开登录页"""
        self.goto(f"{base_url}/login")
        self.wait_for_load()
        return self

    def login(self, username: str, password: str):
        """执行登录"""
        self.fill(self.INPUT_USERNAME, username)
        self.fill(self.INPUT_PASSWORD, password)
        self.click(self.BTN_LOGIN)
        return self

    def login_and_wait(self, username: str, password: str, base_url: str = ""):
        """登录并等待跳转"""
        self.login(username, password)
        self.wait_for_url("**/home")
        return self

    def remember_me(self):
        """勾选记住我"""
        self.check(self.CHECKBOX_REMEMBER)
        return self

    def go_to_register(self):
        """跳转到注册页"""
        self.click(self.LINK_REGISTER)
        return self

    # ==================== 页面状态 ====================

    def get_error_message(self) -> str:
        """获取错误提示"""
        return self.get_text(self.MSG_ERROR)

    def is_login_successful(self) -> bool:
        """判断是否登录成功（看是否跳转或出现欢迎信息）"""
        return self.is_visible(self.MSG_SUCCESS)

    def is_on_login_page(self) -> bool:
        """判断当前是否在登录页"""
        return self.is_visible(self.BTN_LOGIN)
