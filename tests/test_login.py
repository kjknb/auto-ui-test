# tests/test_login.py
"""登录功能测试"""

import pytest
from pages.login_page import LoginPage
from common.assert_util import AssertUtil


@pytest.mark.dependency(name="login", scope="session")
class TestLogin:

    def test_login_page_loads(self, page, login_page, base_url):
        """登录页正常加载"""
        login_page.open(base_url)
        AssertUtil.assert_visible(page, LoginPage.INPUT_USERNAME)
        AssertUtil.assert_visible(page, LoginPage.INPUT_PASSWORD)
        AssertUtil.assert_visible(page, LoginPage.BTN_LOGIN)

    def test_login_success(self, page, login_page, base_url, config):
        """正常登录"""
        login_page.open(base_url)
        login_config = config.get("login", {})
        login_page.login(login_config.get("username", "admin"), login_config.get("password", "123456"))

        # 验证跳转到首页
        login_page.wait_for_url("**/home", timeout=10000)
        AssertUtil.assert_url(page, "**/home")

    def test_login_wrong_password(self, page, login_page, base_url):
        """错误密码登录"""
        login_page.open(base_url)
        login_page.login("admin", "wrong_password")

        # 验证错误提示
        AssertUtil.assert_visible(page, LoginPage.MSG_ERROR)

    def test_login_empty_username(self, page, login_page, base_url):
        """空用户名登录"""
        login_page.open(base_url)
        login_page.login("", "123456")

        # 验证错误提示或仍在登录页
        assert login_page.is_on_login_page()

    def test_login_empty_password(self, page, login_page, base_url):
        """空密码登录"""
        login_page.open(base_url)
        login_page.login("admin", "")

        # 验证错误提示或仍在登录页
        assert login_page.is_on_login_page()
