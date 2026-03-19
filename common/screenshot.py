# common/screenshot.py
"""截图工具 —— 失败自动截图 + Allure 报告嵌入"""

import os
import time
import allure
from playwright.sync_api import Page
from common.logger import get_logger

logger = get_logger("Screenshot")

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCREENSHOT_DIR = os.path.join(ROOT_DIR, "screenshots")


def take_screenshot(page: Page, name: str = None) -> str:
    """截图并返回路径"""
    os.makedirs(SCREENSHOT_DIR, exist_ok=True)

    if not name:
        name = f"shot_{int(time.time())}.png"

    path = os.path.join(SCREENSHOT_DIR, name)
    page.screenshot(path=path, full_page=True)
    logger.info(f"截图保存: {path}")
    return path


def screenshot_on_failure(page: Page, test_name: str):
    """测试失败时截图并附加到 Allure 报告"""
    try:
        name = f"FAIL_{test_name}_{int(time.time())}.png"
        path = take_screenshot(page, name)

        # 附加到 Allure 报告
        with open(path, "rb") as f:
            allure.attach(f.read(), name=name, attachment_type=allure.attachment_type.PNG)

        logger.info(f"失败截图已附加到 Allure: {name}")
    except Exception as e:
        logger.error(f"截图失败: {e}")
