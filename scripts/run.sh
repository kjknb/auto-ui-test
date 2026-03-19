#!/bin/bash
# scripts/run.sh - 一键运行 UI 测试
set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"
cd "$PROJECT_DIR"

GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

echo -e "${GREEN}=== Auto UI Test ===${NC}"

# 检查依赖
if ! python3 -c "import playwright" 2>/dev/null; then
    echo -e "${YELLOW}安装依赖...${NC}"
    pip3 install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
fi

# 检查浏览器
if ! python3 -m playwright install --dry-run chromium 2>/dev/null; then
    echo -e "${YELLOW}安装浏览器...${NC}"
    python3 -m playwright install chromium
fi

# 清理旧报告
rm -rf reports/allure-results reports/allure-report screenshots

# 运行参数
BROWSER="${1:-chromium}"
HEADED="${2:-}"

echo -e "${GREEN}浏览器: ${BROWSER}${NC}"

EXTRA_ARGS=""
if [ "$HEADED" = "--headed" ]; then
    EXTRA_ARGS="--headed"
    echo -e "${YELLOW}有头模式${NC}"
fi

# 运行
pytest -s -v \
    --browser="$BROWSER" \
    --alluredir=reports/allure-results \
    $EXTRA_ARGS \
    "${@:3}"

# 报告
if command -v allure &>/dev/null; then
    echo -e "${GREEN}生成报告...${NC}"
    allure generate reports/allure-results -o reports/allure-report --clean
    echo -e "${GREEN}报告: reports/allure-report/index.html${NC}"
fi

echo -e "${GREEN}✅ 完成${NC}"
