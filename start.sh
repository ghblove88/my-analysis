#!/bin/zsh

# 项目启动脚本：
# - 切到项目根目录
# - 确保 venv 存在（没有就用 python3 创建）
# - 激活虚拟环境
# - 进入一个已激活 venv 的交互式 zsh

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR" || exit 1

if [ ! -f "venv/bin/activate" ]; then
  echo "[info] 未找到 venv，正在使用系统 python3 创建虚拟环境 venv ..."
  python3 -m venv venv || {
    echo "[error] 创建 venv 失败，请检查是否安装了 python3。"
    exit 1
  }
fi

echo "[info] 激活虚拟环境 venv ..."
source venv/bin/activate

echo
echo "[info] 当前 Python 版本：$(python --version)"
echo "[info] 你现在已经在虚拟环境中，可以直接运行："
echo "       jupyter lab        # 启动 JupyterLab"
echo "       python -m src.xxx  # 运行项目脚本"
echo

# 进入一个已激活 venv 的交互式 shell，方便继续操作
exec zsh -i


