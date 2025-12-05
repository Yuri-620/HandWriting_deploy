# Gunicorn 配置文件
# 使用方法: gunicorn -c gunicorn_config.py app:app

import multiprocessing
import os

# 服务器绑定地址
bind = "127.0.0.1:5000"

# Worker 进程数（推荐：CPU核心数 * 2 + 1）
workers = multiprocessing.cpu_count() * 2 + 1

# Worker 类型（sync 同步，gevent 异步）
worker_class = "sync"  # 如需异步，改为 "gevent" 并安装 gevent

# 每个 worker 的线程数
threads = 2

# Worker 超时时间（秒）
timeout = 60

# 优雅重启超时时间
graceful_timeout = 30

# 最大请求数，超过后重启worker（防止内存泄漏）
max_requests = 1000
max_requests_jitter = 50

# 进程名称
proc_name = "handwriting_backend"

# 日志目录（确保目录存在）
accesslog = "/var/log/handwriting/access.log"
errorlog = "/var/log/handwriting/error.log"
loglevel = "info"

# Pid 文件
pidfile = "/var/run/handwriting/gunicorn.pid"

# 后台运行（使用 systemd 管理时设为 False）
daemon = False

# 用户和组（生产环境建议使用专用用户）
# user = "www-data"
# group = "www-data"

# 预加载应用（节省内存，但热更新需重启）
preload_app = True

# 环境变量
raw_env = [
    "FLASK_ENV=production",
]

# 启动后的回调
def on_starting(server):
    print("=" * 60)
    print("HandwritingGenerator Backend Starting")
    print(f"Workers: {workers}")
    print(f"Bind: {bind}")
    print("=" * 60)

# Worker 启动后的回调
def post_worker_init(worker):
    print(f"Worker {worker.pid} initialized")
