#!/bin/bash
# HandwritingGenerator Web 版本启动脚本

echo "====================================="
echo "手写字体生成器 Web 版本"
echo "====================================="
echo ""

# 检查 Python 和 Node.js
if ! command -v python3 &> /dev/null; then
    echo "错误: 未找到 Python 3，请先安装 Python 3"
    exit 1
fi

if ! command -v node &> /dev/null; then
    echo "错误: 未找到 Node.js，请先安装 Node.js"
    exit 1
fi

# 安装后端依赖
echo "[1/4] 检查后端依赖..."
cd backend
if [ ! -d "venv" ]; then
    echo "创建 Python 虚拟环境..."
    python3 -m venv venv
fi

echo "激活虚拟环境..."
source venv/bin/activate

echo "安装 Python 依赖..."
pip install -r requirements.txt -q

# 安装前端依赖
echo ""
echo "[2/4] 检查前端依赖..."
cd ../frontend
if [ ! -d "node_modules" ]; then
    echo "安装 npm 依赖..."
    npm install
fi

echo ""
echo "[3/4] 启动后端服务器..."
cd ../backend
source venv/bin/activate
python app.py &
BACKEND_PID=$!

# 等待后端启动
sleep 3

echo ""
echo "[4/4] 启动前端开发服务器..."
cd ../frontend
npm run dev &
FRONTEND_PID=$!

echo ""
echo "====================================="
echo "✅ 启动完成！"
echo "====================================="
echo ""
echo "后端 API: http://localhost:5000"
echo "前端界面: http://localhost:3000"
echo ""
echo "按 Ctrl+C 停止服务器"
echo ""

# 等待进程
wait $BACKEND_PID $FRONTEND_PID
