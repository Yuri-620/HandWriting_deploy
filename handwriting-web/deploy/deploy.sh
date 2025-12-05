#!/bin/bash
# HandwritingGenerator 自动化部署脚本
# 在服务器上运行此脚本完成部署

set -e  # 遇到错误立即退出

echo "======================================"
echo "HandwritingGenerator 部署脚本"
echo "======================================"
echo ""

# 配置变量（请根据实际情况修改）
PROJECT_DIR="/var/www/handwriting"
BACKEND_DIR="$PROJECT_DIR/backend"
FRONTEND_DIR="$PROJECT_DIR/frontend"
DEPLOY_DIR="$PROJECT_DIR/deploy"
LOG_DIR="/var/log/handwriting"
RUN_DIR="/var/run/handwriting"

# 检查是否以 root 权限运行
if [ "$EUID" -ne 0 ]; then
    echo "错误: 请使用 sudo 运行此脚本"
    exit 1
fi

echo "[1/10] 检查系统环境..."

# 检查必要的软件
command -v python3 >/dev/null 2>&1 || { echo "错误: 未安装 Python 3"; exit 1; }
command -v node >/dev/null 2>&1 || { echo "错误: 未安装 Node.js"; exit 1; }
command -v nginx >/dev/null 2>&1 || { echo "错误: 未安装 Nginx"; exit 1; }
command -v git >/dev/null 2>&1 || { echo "错误: 未安装 Git"; exit 1; }

echo "✓ 系统环境检查通过"

echo ""
echo "[2/10] 创建必要的目录..."
mkdir -p "$PROJECT_DIR"
mkdir -p "$LOG_DIR"
mkdir -p "$RUN_DIR"
mkdir -p "$BACKEND_DIR/uploads"
echo "✓ 目录创建完成"

echo ""
echo "[3/10] 部署项目代码..."
# 假设代码已通过 git clone 或 scp 上传到服务器
if [ ! -d "$BACKEND_DIR/services" ]; then
    echo "警告: 项目代码未找到，请先上传代码到 $PROJECT_DIR"
    echo "命令示例:"
    echo "  git clone <your-repo-url> $PROJECT_DIR"
    echo "  或"
    echo "  scp -r ./handwriting-web/* user@server:$PROJECT_DIR/"
    exit 1
fi
echo "✓ 项目代码已就绪"

echo ""
echo "[4/10] 配置 Python 虚拟环境..."
cd "$BACKEND_DIR"

# 创建虚拟环境
if [ ! -d "venv" ]; then
    python3 -m venv venv
fi

# 激活虚拟环境并安装依赖
source venv/bin/activate
pip install --upgrade pip
pip install -r "$DEPLOY_DIR/requirements-production.txt"
deactivate

echo "✓ Python 环境配置完成"

echo ""
echo "[5/10] 构建前端..."
cd "$FRONTEND_DIR"

# 安装 npm 依赖
if [ ! -d "node_modules" ]; then
    npm install
fi

# 构建生产版本
npm run build

echo "✓ 前端构建完成"

echo ""
echo "[6/10] 配置 Nginx..."

# 复制 Nginx 配置
cp "$DEPLOY_DIR/nginx.conf" /etc/nginx/sites-available/handwriting

# 提示用户修改配置
echo "请编辑 Nginx 配置文件修改域名:"
echo "  sudo nano /etc/nginx/sites-available/handwriting"
echo "  将 'your-domain.com' 改为你的域名或服务器IP"
read -p "修改完成后按回车继续..."

# 创建软链接
ln -sf /etc/nginx/sites-available/handwriting /etc/nginx/sites-enabled/

# 测试 Nginx 配置
nginx -t

echo "✓ Nginx 配置完成"

echo ""
echo "[7/10] 配置日志轮转..."
cat > /etc/logrotate.d/handwriting <<EOF
$LOG_DIR/*.log {
    daily
    missingok
    rotate 30
    compress
    delaycompress
    notifempty
    create 0640 www-data www-data
    sharedscripts
    postrotate
        systemctl reload handwriting > /dev/null 2>&1 || true
    endscript
}
EOF
echo "✓ 日志轮转配置完成"

echo ""
echo "[8/10] 配置 Systemd 服务..."

# 复制服务文件
cp "$DEPLOY_DIR/handwriting.service" /etc/systemd/system/

# 重新加载 systemd
systemctl daemon-reload

echo "✓ Systemd 服务配置完成"

echo ""
echo "[9/10] 设置文件权限..."
chown -R www-data:www-data "$PROJECT_DIR"
chown -R www-data:www-data "$LOG_DIR"
chown -R www-data:www-data "$RUN_DIR"
chmod -R 755 "$PROJECT_DIR"
chmod -R 755 "$LOG_DIR"
echo "✓ 文件权限设置完成"

echo ""
echo "[10/10] 启动服务..."

# 启动后端服务
systemctl start handwriting
systemctl enable handwriting

# 重启 Nginx
systemctl restart nginx

echo "✓ 服务启动完成"

echo ""
echo "======================================"
echo "🎉 部署完成！"
echo "======================================"
echo ""
echo "服务状态检查:"
systemctl status handwriting --no-pager
echo ""
echo "访问地址:"
echo "  http://$(hostname -I | awk '{print $1}')"
echo ""
echo "常用命令:"
echo "  查看后端日志: sudo journalctl -u handwriting -f"
echo "  重启后端: sudo systemctl restart handwriting"
echo "  查看 Nginx 日志: sudo tail -f $LOG_DIR/access.log"
echo ""
echo "下一步（可选）:"
echo "  1. 配置域名解析指向服务器IP"
echo "  2. 配置 HTTPS: sudo certbot --nginx -d your-domain.com"
echo ""
