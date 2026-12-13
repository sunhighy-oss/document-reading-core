#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
python3 -m pip install -r requirements-optional.txt
printf '%s\n' 'PDF组件已安装。DOC另需在自己的环境安装antiword，例如Termux: pkg install antiword；此脚本不自动修改系统包。'
