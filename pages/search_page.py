# pages/search_page.py
"""搜索结果页 Page Object"""

from common.base_page import BasePage


class SearchPage(BasePage):
    """搜索结果页封装"""

    # ==================== 元素定位 ====================
    SEARCH_INPUT = ".search-input"
    BTN_SEARCH = ".search-btn"
    FILTER_DROPDOWN = ".filter-dropdown"
    SORT_DROPDOWN = ".sort-dropdown"
    RESULT_LIST = ".result-list"
    RESULT_ITEM = ".result-item"
    RESULT_TITLE = ".result-title"
    RESULT_LINK = ".result-link"
    PAGINATION = ".pagination"
    PAGE_NEXT = ".page-next"
    PAGE_PREV = ".page-prev"
    NO_RESULT = ".no-result"
    RESULT_COUNT = ".result-count"
    LOADING = ".loading"

    # ==================== 页面操作 ====================

    def open(self, base_url: str = ""):
        """打开搜索页"""
        self.goto(f"{base_url}/search")
        self.wait_for_load()
        return self

    def search(self, keyword: str):
        """搜索"""
        self.fill(self.SEARCH_INPUT, keyword)
        self.click(self.BTN_SEARCH)
        self.wait_for_load()
        return self

    def filter_by(self, option: str):
        """筛选"""
        self.select_option(self.FILTER_DROPDOWN, label=option)
        return self

    def sort_by(self, option: str):
        """排序"""
        self.select_option(self.SORT_DROPDOWN, label=option)
        return self

    def click_result(self, index: int = 0):
        """点击第 N 条结果（从 0 开始）"""
        self.locators(self.RESULT_ITEM).nth(index).click()
        return self

    def next_page(self):
        """下一页"""
        self.click(self.PAGE_NEXT)
        self.wait_for_load()
        return self

    def prev_page(self):
        """上一页"""
        self.click(self.PAGE_PREV)
        self.wait_for_load()
        return self

    # ==================== 页面状态 ====================

    def get_result_count(self) -> int:
        """获取搜索结果数量"""
        return self.count(self.RESULT_ITEM)

    def get_result_titles(self) -> list:
        """获取所有结果标题"""
        items = self.locators(self.RESULT_TITLE)
        return [items.nth(i).text_content().strip() for i in range(items.count())]

    def get_total_count_text(self) -> str:
        """获取结果总数文本"""
        return self.get_text(self.RESULT_COUNT)

    def has_results(self) -> bool:
        """是否有搜索结果"""
        return self.is_visible(self.RESULT_ITEM)

    def is_no_result(self) -> bool:
        """是否无结果"""
        return self.is_visible(self.NO_RESULT)

    def is_loading(self) -> bool:
        """是否正在加载"""
        return self.is_visible(self.LOADING)

    def wait_until_loaded(self):
        """等待加载完成"""
        if self.is_visible(self.LOADING):
            self.wait_for_hidden(self.LOADING)
        return self
