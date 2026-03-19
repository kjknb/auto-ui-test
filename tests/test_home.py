# tests/test_home.py
"""首页功能测试"""

import pytest
from pages.home_page import HomePage
from common.assert_util import AssertUtil


@pytest.mark.dependency(name="home", depends=["login"], scope="session")
class TestHome:

    def test_home_page_loads(self, page, home_page, base_url):
        """首页正常加载"""
        home_page.open(base_url)
        AssertUtil.assert_visible(page, HomePage.HEADER)

    def test_user_logged_in(self, page, home_page, base_url):
        """验证用户已登录"""
        home_page.open(base_url)
        assert home_page.is_logged_in(), "用户未登录"

    def test_search_from_home(self, page, home_page, base_url):
        """首页搜索功能"""
        home_page.open(base_url)
        home_page.search("test keyword")

        # 验证跳转到搜索结果页
        page.wait_for_url("**/search*", timeout=10000)

    def test_search_with_enter(self, page, home_page, base_url):
        """首页回车搜索"""
        home_page.open(base_url)
        home_page.search_with_enter("test")

        page.wait_for_url("**/search*", timeout=10000)

    def test_go_to_profile(self, page, home_page, base_url):
        """进入个人中心"""
        home_page.open(base_url)
        home_page.go_to_profile()

        page.wait_for_url("**/profile*", timeout=10000)
