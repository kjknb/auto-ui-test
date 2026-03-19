# tests/test_search.py
"""搜索功能测试"""

import pytest
from pages.search_page import SearchPage
from common.assert_util import AssertUtil


@pytest.mark.dependency(name="search", depends=["login"], scope="session")
class TestSearch:

    def test_search_page_loads(self, page, search_page, base_url):
        """搜索页正常加载"""
        search_page.open(base_url)
        AssertUtil.assert_visible(page, SearchPage.SEARCH_INPUT)
        AssertUtil.assert_visible(page, SearchPage.BTN_SEARCH)

    def test_search_has_results(self, page, search_page, base_url):
        """搜索有结果"""
        search_page.open(base_url)
        search_page.search("test")

        assert search_page.has_results(), "搜索无结果"
        count = search_page.get_result_count()
        assert count > 0, f"结果数为 {count}"
        print(f"✅ 搜索到 {count} 条结果")

    def test_search_no_results(self, page, search_page, base_url):
        """搜索无结果"""
        search_page.open(base_url)
        search_page.search("xyznonexistent12345")

        assert search_page.is_no_result(), "应该显示无结果"
        print("✅ 无结果提示正确")

    def test_search_result_titles(self, page, search_page, base_url):
        """获取搜索结果标题"""
        search_page.open(base_url)
        search_page.search("test")

        titles = search_page.get_result_titles()
        assert len(titles) > 0, "无标题"
        print(f"✅ 结果标题: {titles[:3]}")

    def test_search_pagination(self, page, search_page, base_url):
        """搜索结果翻页"""
        search_page.open(base_url)
        search_page.search("test")

        if search_page.has_results():
            search_page.next_page()
            # 验证页面变化
            assert search_page.has_results() or search_page.is_no_result()

    def test_search_click_result(self, page, search_page, base_url):
        """点击搜索结果"""
        search_page.open(base_url)
        search_page.search("test")

        if search_page.has_results():
            search_page.click_result(0)
            # 验证跳转
            assert search_page.get_current_url() != f"{base_url}/search"
