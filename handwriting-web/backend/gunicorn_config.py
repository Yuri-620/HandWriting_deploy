"""
Gunicorn 配置文件 - 用于生产环境
"""
import multiprocessing

# 服务器绑定
bind = "0.0.0.0:5001"

# Worker 配置
workers = multiprocessing.cpu_count() * 2 + 1  # 推荐的 worker 数量
worker_class = "sync"  # 同步 worker(适合 I/O 密集型任务)
threads = 2  # 每个 worker 的线程数
worker_connections = 1000
timeout = 120  # 请求超时时间(秒) - 图片生成可能需要较长时间
keepalive = 5

# 进程命名
proc_name = "handwriting-generator"

# 日志配置
accesslog = "-"  # 输出到 stdout
errorlog = "-"   # 输出到 stderr
loglevel = "info"
access_log_format = '%(h)s %(l)s %(u)s %(t)s "%(r)s" %(s)s %(b)s "%(f)s" "%(a)s" %(D)s'

# 服务器机制
daemon = False
pidfile = None
umask = 0
user = None
group = None
tmp_upload_dir = None

# SSL (如果需要)
# keyfile = None
# certfile = None

# 重载配置
reload = False
reload_engine = "auto"
reload_extra_files = []
spew = False

# 进程钩子
def on_starting(server):
    """服务器启动时"""
    print("Gunicorn 服务器正在启动...")

def on_reload(server):
    """配置重载时"""
    print("Gunicorn 配置已重载")

def when_ready(server):
    """服务器就绪时"""
    print("Gunicorn 服务器已就绪,等待请求...")

def on_exit(server):
    """服务器退出时"""
    print("Gunicorn 服务器已停止")

def worker_int(worker):
    """Worker 收到 SIGINT/SIGQUIT 信号"""
    print(f"Worker {worker.pid} 收到终止信号")

def worker_abort(worker):
    """Worker 超时被强制终止"""
    print(f"Worker {worker.pid} 超时被终止")
