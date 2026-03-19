# Auto UI Test

基于 **Playwright + Pytest** 的通用 UI 自动化测试框架，采用 Page Object Model 模式。

## 功能

- 🎭 Playwright 浏览器自动化（Chromium / Firefox / WebKit）
- 📄 Page Object Model（POM）设计模式
- 🧪 Pytest 测试框架 + 用例依赖管理
- 📊 Allure 测试报告
- 📸 失败自动截图
- 🌍 多环境配置（dev / test / prod）
- 🐳 Docker + Jenkins CI/CD
- 📢 飞书通知
- 🔄 多浏览器支持

## 快速开始

```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 安装浏览器
playwright install chromium

# 3. 修改配置
# 编辑 config/config.yaml 设置目标 URL

# 4. 运行测试
pytest -s -v

# 5. 查看 Allure 报告
allure serve reports/allure-results
```

## 项目结构

```
auto-ui-test/
├── config/
│   └── config.yaml          # 多环境 + 浏览器配置
├── common/
│   ├── base_page.py         # 页面基类（所有 Page 继承它）
│   ├── logger.py            # 日志工具
│   ├── yaml_util.py         # YAML 读写
│   ├── assert_util.py       # 断言工具
│   ├── notify_feishu.py     # 飞书通知
│   └── screenshot.py        # 截图工具
├── pages/
│   ├── __init__.py
│   ├── login_page.py        # 登录页（示例）
│   ├── home_page.py         # 首页（示例）
│   └── search_page.py       # 搜索页（示例）
├── tests/
│   ├── __init__.py
│   ├── test_login.py        # 登录测试
│   ├── test_home.py         # 首页测试
│   └── test_search.py       # 搜索测试
├── scripts/
│   └── run.sh               # 一键运行
├── screenshots/             # 截图（gitignore）
├── reports/                 # 报告（gitignore）
├── conftest.py              # Pytest + Playwright 全局配置
├── pytest.ini
├── Dockerfile.jenkins
├── docker-compose.yml
├── Jenkinsfile
└── requirements.txt
```

## Page Object 模式

每个页面一个类，封装页面元素和操作：

```python
# pages/login_page.py
from common.base_page import BasePage

class LoginPage(BasePage):
    # 元素定位
    INPUT_USERNAME = "#username"
    INPUT_PASSWORD = "#password"
    BTN_LOGIN = "button[type='submit']"
    MSG_ERROR = ".error-message"

    def login(self, username, password):
        self.fill(self.INPUT_USERNAME, username)
        self.fill(self.INPUT_PASSWORD, password)
        self.click(self.BTN_LOGIN)

    def get_error_msg(self):
        return self.get_text(self.MSG_ERROR)
```

测试用例直接调用 Page 方法：

```python
# tests/test_login.py
def test_login_success(page, login_page):
    login_page.login("admin", "123456")
    assert login_page.is_visible(".welcome")
```

## 切换浏览器

```bash
# Chromium（默认）
pytest -s -v

# Firefox
pytest -s -v --browser firefox

# WebKit (Safari)
pytest -s -v --browser webkit

# 无头模式
pytest -s -v --headed  # 有头模式（默认无头）
```

## License

MIT
