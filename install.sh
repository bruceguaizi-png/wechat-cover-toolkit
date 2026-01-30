#!/bin/bash

set -e

echo "================================================"
echo "  微信封面工具包 - 安装脚本"
echo "================================================"
echo ""

# 检查 Python 3 是否安装
if ! command -v python3 &> /dev/null; then
    echo "❌ 错误：未找到 Python 3"
    echo "请先安装 Python 3.8 或更高版本"
    echo "访问：https://www.python.org/downloads/"
    exit 1
fi

# 显示 Python 版本
PYTHON_VERSION=$(python3 --version)
echo "✓ 发现 $PYTHON_VERSION"
echo ""

# 创建虚拟环境
echo "📦 正在创建虚拟环境..."
if [ -d "venv" ]; then
    echo "⚠️  虚拟环境已存在，跳过创建"
else
    python3 -m venv venv
    echo "✓ 虚拟环境创建成功"
fi
echo ""

# 激活虚拟环境并安装依赖
echo "📥 正在安装依赖包..."
if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "win32" ]]; then
    # Windows
    source venv/Scripts/activate
else
    # macOS / Linux
    source venv/bin/activate
fi

pip install --upgrade pip > /dev/null 2>&1
pip install -r requirements.txt

echo "✓ 依赖安装完成"
echo ""

# 显示成功信息
echo "================================================"
echo "✅ 安装成功！"
echo "================================================"
echo ""
echo "使用方法："
echo ""
echo "1. 激活虚拟环境："
if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "win32" ]]; then
    echo "   source venv/Scripts/activate"
else
    echo "   source venv/bin/activate"
fi
echo ""
echo "2. 运行脚本："
echo "   python scripts/crop_cover.py <input_image>"
echo "   python scripts/validate_cover.py <input_image>"
echo ""
echo "3. 退出虚拟环境："
echo "   deactivate"
echo ""
echo "================================================"
