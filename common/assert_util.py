# common/assert_util.py
from playwright.sync_api import Page, expect
from common.logger import get_logger

logger = get_logger("AssertUtil")


class AssertUtil:
    """UI 断言工具类"""

    @staticmethod
    def assert_visible(page: Page, selector: str, msg: str = ""):
        """断言元素可见"""
        logger.info(f"断言可见: {selector}")
        expect(page.locator(selector)).to_be_visible()

    @staticmethod
    def assert_hidden(page: Page, selector: str, msg: str = ""):
        """断言元素隐藏"""
        logger.info(f"断言隐藏: {selector}")
        expect(page.locator(selector)).to_be_hidden()

    @staticmethod
    def assert_text(page: Page, selector: str, text: str):
        """断言元素包含文本"""
        logger.info(f"断言文本: {selector} 包含 '{text}'")
        expect(page.locator(selector)).to_contain_text(text)

    @staticmethod
    def assert_exact_text(page: Page, selector: str, text: str):
        """断言元素文本精确匹配"""
        logger.info(f"断言精确文本: {selector} = '{text}'")
        expect(page.locator(selector)).to_have_text(text)

    @staticmethod
    def assert_url(page: Page, url: str):
        """断言当前 URL"""
        logger.info(f"断言 URL: {url}")
        expect(page).to_have_url(url)

    @staticmethod
    def assert_title(page: Page, title: str):
        """断言页面标题"""
        logger.info(f"断言标题: {title}")
        expect(page).to_have_title(title)

    @staticmethod
    def assert_count(page: Page, selector: str, count: int):
        """断言元素数量"""
        logger.info(f"断言数量: {selector} = {count}")
        expect(page.locator(selector)).to_have_count(count)

    @staticmethod
    def assert_enabled(page: Page, selector: str):
        """断言元素可用"""
        logger.info(f"断言可用: {selector}")
        expect(page.locator(selector)).to_be_enabled()

    @staticmethod
    def assert_disabled(page: Page, selector: str):
        """断言元素禁用"""
        logger.info(f"断言禁用: {selector}")
        expect(page.locator(selector)).to_be_disabled()

    @staticmethod
    def assert_value(page: Page, selector: str, value: str):
        """断言输入框值"""
        logger.info(f"断言值: {selector} = '{value}'")
        expect(page.locator(selector)).to_have_value(value)

    @staticmethod
    def assert_checked(page: Page, selector: str):
        """断言已勾选"""
        logger.info(f"断言勾选: {selector}")
        expect(page.locator(selector)).to_be_checked()

    @staticmethod
    def assert_attribute(page: Page, selector: str, attr: str, value: str):
        """断言元素属性"""
        logger.info(f"断言属性: {selector}[{attr}] = '{value}'")
        expect(page.locator(selector)).to_have_attribute(attr, value)
