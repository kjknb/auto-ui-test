# conftest.py
# Pytest + Playwright 全局配置

import os
import pytest
import shutil
from datetime import datetime
from playwright.sync_api import sync_playwright, Browser, BrowserContext, Page

from common.yaml_util import read_yaml
from common.logger import get_logger
from common.screenshot import screenshot_on_failure
from pages.login_page import LoginPage
from pages.home_page import HomePage
from pages.search_page import SearchPage

# 路径
ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_FILE = os.path.join(ROOT_DIR, "config", "config.yaml")
STORAGE_STATE_FILE = os.path.join(ROOT_DIR, ".auth_state.json")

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


# ==================== Playwright 核心 Fixtures ====================

@pytest.fixture(scope="session")
def playwright_instance():
    """Playwright 实例（session 级）"""
    with sync_playwright() as p:
        yield p


@pytest.fixture(scope="session")
def browser(playwright_instance, config):
    """浏览器实例（session 级，所有测试共享）"""
    browser_cfg = config.get("browser", {})
    browser_name = browser_cfg.get("name", "chromium")
    headless = config.get("env_config", {}).get(
        config.get("env", "test"), {}
    ).get("headless", True)

    browser_obj = getattr(playwright_instance, browser_name).launch(headless=headless)
    yield browser_obj
    browser_obj.close()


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


# ==================== 登录状态管理 ====================

@pytest.fixture(scope="session")
def _login_and_save_state(browser, config, base_url):
    """
    Session 级：执行一次登录，保存 storage_state 到文件
    后续所有 context 都加载此状态，共享登录 cookie
    """
    ctx = browser.new_context(
        viewport={"width": 1280, "height": 720},
        locale="zh-CN",
    )
    page = ctx.new_page()

    login_cfg = config.get("login", {})
    username = login_cfg.get("username", "admin")
    password = login_cfg.get("password", "123456")

    login_page = LoginPage(page)
    login_page.open(base_url)
    login_page.login(username, password)

    # 等待登录成功跳转
    try:
        login_page.wait_for_url("**/home", timeout=10000)
        logger.info(f"✅ Session 登录成功: {username}")
    except Exception:
        logger.warning("⚠️ 登录跳转超时，仍保存当前状态")

    # 保存 storage state（cookies + localStorage）
    ctx.storage_state(path=STORAGE_STATE_FILE)
    page.close()
    ctx.close()

    return STORAGE_STATE_FILE


@pytest.fixture(scope="function")
def context(browser, _login_and_save_state):
    """
    每个测试函数：从保存的 storage_state 创建新 context
    确保所有测试共享登录状态，但互不干扰
    """
    ctx = browser.new_context(
        storage_state=_login_and_save_state,
        viewport={"width": 1280, "height": 720},
        locale="zh-CN",
    )
    yield ctx
    ctx.close()


@pytest.fixture(scope="function")
def page(context):
    """每个测试函数：独立的 page（带登录状态）"""
    pg = context.new_page()
    yield pg
    pg.close()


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
