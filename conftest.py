# conftest.py
# Pytest + Playwright 全局配置

import os
import pytest
import shutil
from datetime import datetime
from playwright.sync_api import sync_playwright

from common.yaml_util import read_yaml
from common.logger import get_logger
from common.screenshot import screenshot_on_failure
from pages.login_page import LoginPage
from pages.home_page import HomePage
from pages.search_page import SearchPage

# 路径
ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_FILE = os.path.join(ROOT_DIR, "config", "config.yaml")

logger = get_logger("conftest")


# ==================== 初始化 ====================

def pytest_sessionstart(session):
    """测试会话开始：清理旧报告和截图"""
    base = os.path.dirname(__file__)
    for d in ["reports/allure-results", "reports/allure-report", "screenshots"]:
        path = os.path.join(base, d)
        if os.path.exists(path):
            shutil.rmtree(path)
        os.makedirs(path, exist_ok=True)


# ==================== Playwright Fixtures ====================

@pytest.fixture(scope="session")
def config():
    """加载配置"""
    return read_yaml(CONFIG_FILE)


@pytest.fixture(scope="session")
def base_url(config):
    """获取当前环境 URL"""
    env = config.get("env", "test")
    url = config.get("env_config", {}).get(env, {}).get("base_url", "http://localhost:3000")
    logger.info(f"环境: {env} -> {url}")
    return url


@pytest.fixture(scope="session")
def browser_config(config):
    """获取浏览器配置"""
    return config.get("browser", {})


# ==================== 页面 Fixtures ====================

@pytest.fixture(scope="function")
def login_page(page):
    """LoginPage 实例"""
    return LoginPage(page)


@pytest.fixture(scope="function")
def home_page(page):
    """HomePage 实例"""
    return HomePage(page)


@pytest.fixture(scope="function")
def search_page(page):
    """SearchPage 实例"""
    return SearchPage(page)


# ==================== 失败截图 Hook ====================

@pytest.hookimpl(trylast=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """测试失败时自动截图"""
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        # 获取 page fixture
        page = item.funcargs.get("page")
        if page:
            screenshot_on_failure(page, item.name)


# ==================== 日志分隔 ====================

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_setup(item):
    logger.info(f"\n{'='*60}")
    logger.info(f"[TEST] {item.name} - {datetime.now().strftime('%H:%M:%S')}")
    logger.info(f"{'='*60}")
    yield
