# HandwritingGenerator 云服务器部署文档

本文档详细说明如何将手写字体生成器部署到云服务器，让网友可以通过互联网访问。

## 目录
- [前期准备](#前期准备)
- [服务器环境配置](#服务器环境配置)
- [代码部署](#代码部署)
- [自动化部署](#自动化部署)
- [手动部署（可选）](#手动部署可选)
- [域名和HTTPS配置](#域名和https配置)
- [维护和监控](#维护和监控)
- [常见问题](#常见问题)

---

## 前期准备

### 1. 购买云服务器

选择以下任一云服务商：

**国内**：
- [阿里云 ECS](https://www.aliyun.com/product/ecs)
- [腾讯云 CVM](https://cloud.tencent.com/product/cvm)
- [华为云 ECS](https://www.huaweicloud.com/product/ecs.html)

**国际**：
- [AWS EC2](https://aws.amazon.com/ec2/)
- [DigitalOcean](https://www.digitalocean.com/)
- [Vultr](https://www.vultr.com/)

**推荐配置**：
- CPU: 2核
- 内存: 4GB
- 硬盘: 40GB SSD
- 带宽: 3Mbps
- 操作系统: **Ubuntu 20.04 / 22.04 LTS**（推荐）

**费用参考**：
- 国内云服务商：约 100-200 元/月
- 国际云服务商：约 $10-20 USD/月

### 2. 购买域名（可选但推荐）

如果使用国内服务器，**必须完成域名备案**（约 1-2 周）。

- [阿里云万网](https://wanwang.aliyun.com/)
- [腾讯云域名](https://dnspod.cloud.tencent.com/)
- [Godaddy](https://www.godaddy.com/)
- [Namecheap](https://www.namecheap.com/)

**费用参考**：.com 域名约 60-100 元/年

### 3. 安全组/防火墙配置

在云服务器控制台配置安全组，**开放以下端口**：

| 端口 | 协议 | 用途 |
|------|------|------|
| 22 | TCP | SSH 远程连接 |
| 80 | TCP | HTTP 访问 |
| 443 | TCP | HTTPS 访问 |

---

## 服务器环境配置

### 1. 连接到服务器

```bash
# 使用 SSH 连接（将 your-server-ip 替换为实际IP）
ssh root@your-server-ip

# 如果使用密钥文件
ssh -i your-key.pem ubuntu@your-server-ip
```

### 2. 更新系统

```bash
sudo apt update
sudo apt upgrade -y
```

### 3. 安装必要软件

```bash
# 安装 Python 3.10+
sudo apt install python3 python3-pip python3-venv -y

# 安装 Node.js 18+
curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt install nodejs -y

# 安装 Nginx
sudo apt install nginx -y

# 安装 Git
sudo apt install git -y

# 验证安装
python3 --version  # 应该显示 3.10 或更高
node --version     # 应该显示 18.x 或更高
nginx -v          # 应该显示版本信息
```

### 4. 创建部署用户（可选，推荐）

```bash
# 创建 www-data 用户用于运行应用
sudo usermod -s /bin/bash www-data
sudo mkdir -p /var/www
sudo chown www-data:www-data /var/www
```

---

## 代码部署

### 方式一：使用 Git（推荐）

```bash
cd /var/www
sudo git clone https://github.com/w-x-x-w/HandwritingGenerator.git handwriting
cd handwriting
```

### 方式二：使用 SCP 上传

在**本地电脑**上运行：

```bash
# 打包项目
cd /Users/a/HandwritingGenerator
tar -czf handwriting.tar.gz handwriting-web/ fonts/ bgs/ init.sh

# 上传到服务器
scp handwriting.tar.gz root@your-server-ip:/var/www/

# 在服务器上解压
ssh root@your-server-ip
cd /var/www
tar -xzf handwriting.tar.gz
mv handwriting-web handwriting
```

---

## 自动化部署

我们提供了一键部署脚本，大大简化部署流程。

### 使用部署脚本

```bash
cd /var/www/handwriting/deploy
sudo chmod +x deploy.sh
sudo ./deploy.sh
```

脚本会自动完成：
1. ✅ 检查系统环境
2. ✅ 创建必要目录
3. ✅ 配置 Python 虚拟环境
4. ✅ 构建前端
5. ✅ 配置 Nginx
6. ✅ 配置 Systemd 服务
7. ✅ 设置日志轮转
8. ✅ 设置权限
9. ✅ 启动服务

### 修改 Nginx 配置

部署脚本会提示你修改 Nginx 配置：

```bash
sudo nano /etc/nginx/sites-available/handwriting
```

**修改这一行**：
```nginx
server_name your-domain.com;  # 改为你的域名或服务器IP
```

例如：
```nginx
server_name example.com;      # 如果有域名
# 或
server_name 123.45.67.89;     # 如果没有域名，使用服务器IP
```

保存并退出（Ctrl+X，然后 Y，然后回车）。

### 测试访问

部署完成后，在浏览器中访问：
- **http://your-domain.com** （如果配置了域名）
- **http://123.45.67.89** （使用服务器IP）

---

## 手动部署（可选）

如果自动化脚本失败，可以按以下步骤手动部署。

### 1. 配置后端

```bash
cd /var/www/handwriting/backend

# 创建虚拟环境
python3 -m venv venv
source venv/bin/activate

# 安装依赖
pip install -r ../deploy/requirements-production.txt

# 测试启动（Ctrl+C 停止）
gunicorn -c ../deploy/gunicorn_config.py app:app
```

### 2. 构建前端

```bash
cd /var/www/handwriting/frontend

# 安装依赖
npm install

# 构建生产版本
npm run build

# 构建产物在 dist/ 目录
```

### 3. 配置 Nginx

```bash
# 复制配置文件
sudo cp /var/www/handwriting/deploy/nginx.conf /etc/nginx/sites-available/handwriting

# 修改域名
sudo nano /etc/nginx/sites-available/handwriting

# 创建软链接
sudo ln -s /etc/nginx/sites-available/handwriting /etc/nginx/sites-enabled/

# 测试配置
sudo nginx -t

# 重启 Nginx
sudo systemctl restart nginx
```

### 4. 配置 Systemd 服务

```bash
# 复制服务文件
sudo cp /var/www/handwriting/deploy/handwriting.service /etc/systemd/system/

# 创建日志目录
sudo mkdir -p /var/log/handwriting
sudo mkdir -p /var/run/handwriting
sudo chown -R www-data:www-data /var/log/handwriting
sudo chown -R www-data:www-data /var/run/handwriting

# 重新加载 systemd
sudo systemctl daemon-reload

# 启动服务
sudo systemctl start handwriting
sudo systemctl enable handwriting

# 查看状态
sudo systemctl status handwriting
```

---

## 域名和HTTPS配置

### 1. 配置域名解析

在域名服务商控制台添加 A 记录：

| 记录类型 | 主机记录 | 记录值 |
|----------|----------|--------|
| A | @ | 你的服务器IP |
| A | www | 你的服务器IP |

等待 DNS 解析生效（通常 10 分钟内）。

验证解析：
```bash
ping your-domain.com
```

### 2. 配置 HTTPS（免费 SSL 证书）

使用 Let's Encrypt 免费证书：

```bash
# 安装 Certbot
sudo apt install certbot python3-certbot-nginx -y

# 自动配置 HTTPS
sudo certbot --nginx -d your-domain.com -d www.your-domain.com

# 测试自动续期
sudo certbot renew --dry-run
```

Certbot 会自动：
- ✅ 获取 SSL 证书
- ✅ 修改 Nginx 配置
- ✅ 设置 HTTP 自动跳转 HTTPS
- ✅ 配置证书自动续期

完成后，访问 **https://your-domain.com** 即可。

---

## 维护和监控

### 常用命令

```bash
# 查看后端服务状态
sudo systemctl status handwriting

# 重启后端服务
sudo systemctl restart handwriting

# 停止后端服务
sudo systemctl stop handwriting

# 查看后端日志（实时）
sudo journalctl -u handwriting -f

# 查看 Nginx 访问日志
sudo tail -f /var/log/handwriting/access.log

# 查看 Nginx 错误日志
sudo tail -f /var/log/handwriting/error.log

# 重启 Nginx
sudo systemctl restart nginx

# 测试 Nginx 配置
sudo nginx -t
```

### 更新代码

```bash
# 拉取最新代码
cd /var/www/handwriting
sudo git pull

# 重新构建前端
cd frontend
npm run build

# 重启后端服务
sudo systemctl restart handwriting
```

### 性能监控

```bash
# 查看系统资源使用
htop  # 需要安装：sudo apt install htop

# 查看磁盘使用
df -h

# 查看内存使用
free -h

# 查看网络连接
sudo netstat -tuln | grep :80
sudo netstat -tuln | grep :5000
```

---

## 常见问题

### 1. 无法访问网站

**检查步骤**：

```bash
# 1. 检查后端服务状态
sudo systemctl status handwriting

# 2. 检查 Nginx 状态
sudo systemctl status nginx

# 3. 检查端口是否监听
sudo netstat -tuln | grep :80
sudo netstat -tuln | grep :5000

# 4. 检查防火墙
sudo ufw status
sudo firewall-cmd --list-all  # CentOS

# 5. 检查云服务器安全组
# 在云服务器控制台确认 80 和 443 端口已开放
```

### 2. 502 Bad Gateway

**原因**：后端服务未运行或无法连接

**解决**：
```bash
# 查看后端日志
sudo journalctl -u handwriting -n 50

# 重启后端服务
sudo systemctl restart handwriting

# 检查后端是否在运行
curl http://127.0.0.1:5000
```

### 3. 静态资源加载失败

**原因**：前端构建文件路径不正确

**解决**：
```bash
# 检查前端构建产物
ls -la /var/www/handwriting/frontend/dist

# 确认 Nginx 配置中的路径正确
sudo nano /etc/nginx/sites-available/handwriting

# 重新构建前端
cd /var/www/handwriting/frontend
npm run build
sudo systemctl restart nginx
```

### 4. 上传 Word 文档失败

**原因**：请求体大小限制

**解决**：
```bash
# 编辑 Nginx 配置
sudo nano /etc/nginx/sites-available/handwriting

# 在 server 块中添加：
client_max_body_size 10M;

# 重启 Nginx
sudo systemctl restart nginx
```

### 5. 服务器重启后应用未自动启动

**解决**：
```bash
# 确保服务已设置为开机自启
sudo systemctl enable handwriting
sudo systemctl enable nginx

# 验证
sudo systemctl is-enabled handwriting
sudo systemctl is-enabled nginx
```

### 6. 字体或背景不显示

**原因**：软链接失效或文件权限问题

**解决**：
```bash
cd /var/www/handwriting/backend/static

# 检查软链接
ls -la

# 重新创建软链接
rm -f fonts bgs
ln -s ../../../fonts fonts
ln -s ../../../bgs bgs

# 设置权限
sudo chown -R www-data:www-data /var/www/handwriting
```

---

## 安全建议

1. **定期更新系统**：
   ```bash
   sudo apt update && sudo apt upgrade -y
   ```

2. **配置防火墙**：
   ```bash
   sudo ufw allow 22/tcp
   sudo ufw allow 80/tcp
   sudo ufw allow 443/tcp
   sudo ufw enable
   ```

3. **修改 SSH 默认端口**（可选）
4. **使用密钥登录替代密码登录**
5. **定期备份数据**
6. **监控日志，及时发现异常**

---

## 性能优化

### 1. 启用 Gzip 压缩（已在配置中）

Nginx 配置已包含 Gzip 压缩，可减少传输数据量。

### 2. 配置静态资源缓存（已在配置中）

前端静态资源已配置 1 年缓存。

### 3. 使用 CDN（可选）

对于大流量网站，可以使用 CDN 加速：
- 阿里云 CDN
- 腾讯云 CDN
- Cloudflare

### 4. 数据库优化（如需要）

目前应用不使用数据库，无需配置。

---

## 备份策略

### 1. 备份配置文件

```bash
# 创建备份目录
mkdir -p /root/backups

# 备份 Nginx 配置
sudo cp /etc/nginx/sites-available/handwriting /root/backups/

# 备份 Systemd 服务文件
sudo cp /etc/systemd/system/handwriting.service /root/backups/

# 备份项目代码
sudo tar -czf /root/backups/handwriting-$(date +%Y%m%d).tar.gz /var/www/handwriting
```

### 2. 自动备份脚本（可选）

```bash
# 创建备份脚本
sudo nano /root/backup.sh

# 内容：
#!/bin/bash
BACKUP_DIR="/root/backups"
DATE=$(date +%Y%m%d)
tar -czf $BACKUP_DIR/handwriting-$DATE.tar.gz /var/www/handwriting
find $BACKUP_DIR -name "handwriting-*.tar.gz" -mtime +7 -delete

# 设置可执行权限
sudo chmod +x /root/backup.sh

# 添加到 crontab（每天凌晨 2 点执行）
sudo crontab -e
# 添加：0 2 * * * /root/backup.sh
```

---

## 总结

完成以上步骤后，你的手写字体生成器将：

✅ 24小时在线运行
✅ 可通过域名或IP访问
✅ 支持 HTTPS 安全连接
✅ 自动重启和恢复
✅ 日志记录和监控

**访问地址**：
- HTTP: http://your-domain.com
- HTTPS: https://your-domain.com

网友现在可以通过搜索你的域名或直接访问URL来使用这个手写字体生成器了！

---

## 技术支持

如遇问题，请查看：
- [项目 Issues](https://github.com/w-x-x-w/HandwritingGenerator/issues)
- 后端日志：`sudo journalctl -u handwriting -f`
- Nginx 日志：`/var/log/handwriting/error.log`
