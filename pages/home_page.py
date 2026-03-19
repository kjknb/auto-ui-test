# pages/home_page.py
"""首页 Page Object"""

from common.base_page import BasePage


class HomePage(BasePage):
    """首页封装"""

    # ==================== 元素定位 ====================
    HEADER = ".header"
    NAV_MENU = ".nav-menu"
    USER_AVATAR = ".user-avatar"
    USER_NAME = ".user-name"
    BTN_LOGOUT = ".logout-btn"
    LINK_PROFILE = "a[href*='profile']"
    SEARCH_INPUT = ".search-input"
    BTN_SEARCH = ".search-btn"
    WELCOME_MSG = ".welcome-message"
    NOTIFICATION_BELL = ".notification-bell"
    NOTIFICATION_COUNT = ".notification-count"

    # ==================== 页面操作 ====================

    def open(self, base_url: str = ""):
        """打开首页"""
        self.goto(f"{base_url}/home")
        self.wait_for_load()
        return self

    def search(self, keyword: str):
        """在首页搜索"""
        self.fill(self.SEARCH_INPUT, keyword)
        self.click(self.BTN_SEARCH)
        return self

    def search_with_enter(self, keyword: str):
        """输入关键词后按回车搜索"""
        self.fill(self.SEARCH_INPUT, keyword)
        self.press_enter(self.SEARCH_INPUT)
        return self

    def logout(self):
        """退出登录"""
        self.click(self.BTN_LOGOUT)
        return self

    def go_to_profile(self):
        """进入个人中心"""
        self.click(self.LINK_PROFILE)
        return self

    def click_user_avatar(self):
        """点击用户头像"""
        self.click(self.USER_AVATAR)
        return self

    # ==================== 页面状态 ====================

    def get_welcome_message(self) -> str:
        """获取欢迎信息"""
        return self.get_text(self.WELCOME_MSG)

    def get_username(self) -> str:
        """获取显示的用户名"""
        return self.get_text(self.USER_NAME)

    def get_notification_count(self) -> int:
        """获取通知数量"""
        text = self.get_text(self.NOTIFICATION_COUNT)
        return int(text) if text.isdigit() else 0

    def is_logged_in(self) -> bool:
        """判断是否已登录"""
        return self.is_visible(self.USER_AVATAR)

    def is_on_home_page(self) -> bool:
        """判断是否在首页"""
        return self.is_visible(self.HEADER)
