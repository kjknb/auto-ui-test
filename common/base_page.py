# common/base_page.py
"""
页面基类 —— 所有 Page Object 继承此类

封装 Playwright 常用操作，提供统一的 API：
- 定位元素、点击、输入、获取文本
- 等待（显式等待、元素出现/消失）
- 截图、滚动、下拉选择
- 表单操作、弹窗处理
"""

from playwright.sync_api import Page, Locator, expect
from common.logger import get_logger
import os
import time


class BasePage:
    """页面基类，封装 Playwright 常用操作"""

    def __init__(self, page: Page):
        self.page = page
        self.logger = get_logger(self.__class__.__name__)

    # ==================== 定位 ====================

    def locator(self, selector: str) -> Locator:
        """定位单个元素（CSS / XPath / 文本）"""
        return self.page.locator(selector)

    def locators(self, selector: str) -> Locator:
        """定位多个元素"""
        return self.page.locator(selector)

    # ==================== 基础操作 ====================

    def click(self, selector: str, **kwargs):
        """点击元素"""
        self.logger.info(f"点击: {selector}")
        self.page.locator(selector).click(**kwargs)

    def fill(self, selector: str, value: str):
        """清空并输入"""
        self.logger.info(f"输入: {selector} = {value}")
        self.page.locator(selector).fill(value)

    def type_text(self, selector: str, text: str, delay: int = 50):
        """逐字输入（模拟人工打字）"""
        self.page.locator(selector).type(text, delay=delay)

    def get_text(self, selector: str) -> str:
        """获取元素文本"""
        text = self.page.locator(selector).text_content() or ""
        self.logger.info(f"获取文本: {selector} = {text}")
        return text.strip()

    def get_attr(self, selector: str, attr: str) -> str:
        """获取元素属性"""
        return self.page.locator(selector).get_attribute(attr) or ""

    def get_input_value(self, selector: str) -> str:
        """获取输入框的值"""
        return self.page.locator(selector).input_value()

    # ==================== 等待 ====================

    def wait_for_visible(self, selector: str, timeout: int = None):
        """等待元素可见"""
        self.page.locator(selector).wait_for(state="visible", timeout=timeout)

    def wait_for_hidden(self, selector: str, timeout: int = None):
        """等待元素隐藏"""
        self.page.locator(selector).wait_for(state="hidden", timeout=timeout)

    def wait_for_url(self, url_pattern: str, timeout: int = None):
        """等待 URL 变化（支持通配符）"""
        self.page.wait_for_url(url_pattern, timeout=timeout)

    def wait_for_load(self):
        """等待页面加载完成"""
        self.page.wait_for_load_state("networkidle")

    # ==================== 状态判断 ====================

    def is_visible(self, selector: str) -> bool:
        """元素是否可见"""
        return self.page.locator(selector).is_visible()

    def is_hidden(self, selector: str) -> bool:
        """元素是否隐藏"""
        return not self.is_visible(selector)

    def is_enabled(self, selector: str) -> bool:
        """元素是否可用"""
        return self.page.locator(selector).is_enabled()

    def count(self, selector: str) -> int:
        """匹配元素数量"""
        return self.page.locator(selector).count()

    # ==================== 页面导航 ====================

    def goto(self, url: str):
        """跳转页面"""
        self.logger.info(f"跳转: {url}")
        self.page.goto(url)

    def go_back(self):
        """后退"""
        self.page.go_back()

    def refresh(self):
        """刷新"""
        self.page.reload()

    def get_current_url(self) -> str:
        """获取当前 URL"""
        return self.page.url

    def get_title(self) -> str:
        """获取页面标题"""
        return self.page.title()

    # ==================== 高级操作 ====================

    def select_option(self, selector: str, value: str = None, label: str = None):
        """下拉选择"""
        if value:
            self.page.locator(selector).select_option(value=value)
        elif label:
            self.page.locator(selector).select_option(label=label)

    def check(self, selector: str):
        """勾选复选框"""
        self.page.locator(selector).check()

    def uncheck(self, selector: str):
        """取消勾选"""
        self.page.locator(selector).uncheck()

    def upload_file(self, selector: str, file_path: str):
        """上传文件"""
        self.page.locator(selector).set_input_files(file_path)

    def hover(self, selector: str):
        """悬停"""
        self.page.locator(selector).hover()

    def double_click(self, selector: str):
        """双击"""
        self.page.locator(selector).dblclick()

    def right_click(self, selector: str):
        """右键"""
        self.page.locator(selector).click(button="right")

    # ==================== 截图 ====================

    def screenshot(self, name: str = None, full_page: bool = False) -> str:
        """截图并返回文件路径"""
        root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        ss_dir = os.path.join(root_dir, "screenshots")
        os.makedirs(ss_dir, exist_ok=True)

        if not name:
            name = f"screenshot_{int(time.time())}.png"
        elif not name.endswith(".png"):
            name += ".png"

        path = os.path.join(ss_dir, name)
        self.page.screenshot(path=path, full_page=full_page)
        self.logger.info(f"截图: {path}")
        return path

    # ==================== 键盘操作 ====================

    def press_key(self, key: str):
        """按键（Enter, Escape, Tab, ArrowDown 等）"""
        self.page.keyboard.press(key)

    def press_enter(self, selector: str = None):
        """回车"""
        if selector:
            self.page.locator(selector).press("Enter")
        else:
            self.page.keyboard.press("Enter")

    # ==================== JS 执行 ====================

    def evaluate(self, script: str):
        """执行 JavaScript"""
        return self.page.evaluate(script)

    def scroll_to_bottom(self):
        """滚动到底部"""
        self.page.evaluate("window.scrollTo(0, document.body.scrollHeight)")

    def scroll_to_top(self):
        """滚动到顶部"""
        self.page.evaluate("window.scrollTo(0, 0)")

    def scroll_to_element(self, selector: str):
        """滚动到元素位置"""
        self.page.locator(selector).scroll_into_view_if_needed()

    # ==================== 弹窗处理 ====================

    def accept_dialog(self):
        """接受弹窗（alert/confirm）—— 只生效一次"""
        self.page.once("dialog", lambda dialog: dialog.accept())

    def dismiss_dialog(self):
        """取消弹窗 —— 只生效一次"""
        self.page.once("dialog", lambda dialog: dialog.dismiss())

    # ==================== Frame ====================

    def frame_locator(self, frame_selector: str, element_selector: str) -> Locator:
        """在 iframe 中定位元素"""
        return self.page.frame_locator(frame_selector).locator(element_selector)

    # ==================== 断言快捷方法 ====================

    def expect_visible(self, selector: str):
        """断言元素可见"""
        expect(self.page.locator(selector)).to_be_visible()

    def expect_hidden(self, selector: str):
        """断言元素隐藏"""
        expect(self.page.locator(selector)).to_be_hidden()

    def expect_text(self, selector: str, text: str):
        """断言元素包含文本"""
        expect(self.page.locator(selector)).to_contain_text(text)

    def expect_value(self, selector: str, value: str):
        """断言输入框的值"""
        expect(self.page.locator(selector)).to_have_value(value)

    def expect_url(self, url: str):
        """断言当前 URL"""
        expect(self.page).to_have_url(url)

    def expect_title(self, title: str):
        """断言页面标题"""
        expect(self.page).to_have_title(title)
