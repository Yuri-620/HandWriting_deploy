# 阿里云部署完整指南

## 📋 目录

1. [准备工作](#准备工作)
2. [购买云服务器](#购买云服务器)
3. [域名和备案](#域名和备案)
4. [服务器配置](#服务器配置)
5. [部署应用](#部署应用)
6. [配置域名和HTTPS](#配置域名和https)
7. [发布到网上](#发布到网上)
8. [维护和更新](#维护和更新)

---

## 📝 准备工作

### 需要准备的东西

1. ✅ **阿里云账号**（需要实名认证）
2. ✅ **预算**：约 100-300 元/月
3. ✅ **域名**（可选，但强烈推荐）
4. ⏰ **时间**：域名备案需要 1-2 周

### 费用预估

| 项目 | 费用 | 说明 |
|------|------|------|
| 云服务器 ECS | 100-200 元/月 | 2核4G配置 |
| 域名注册 | 50-100 元/年 | .com/.cn 域名 |
| SSL证书 | 免费 | 阿里云提供免费证书 |
| **总计** | **约 150-300 元** | 首月（含域名） |

---

## 🛒 购买云服务器

### 方式一：新用户优惠（推荐）

阿里云新用户有很大优惠！

1. **访问阿里云官网**：https://www.aliyun.com
2. **注册/登录账号**（需要实名认证）
3. **进入"云服务器ECS"**：https://www.aliyun.com/product/ecs
4. **选择"新人优惠"或"学生优惠"**

### 推荐配置

#### 基础配置（适合小流量）
```
地域：就近选择（如 华东2-上海）
实例规格：2核 2GB（计算型 c5 或通用型 g5）
操作系统：Ubuntu 22.04 64位
系统盘：40GB ESSD云盘
带宽：3Mbps（按固定带宽计费）

月费用：约 100 元/月
```

#### 推荐配置（适合中等流量）
```
地域：就近选择
实例规格：2核 4GB
操作系统：Ubuntu 22.04 64位
系统盘：40GB ESSD云盘
带宽：5Mbps

月费用：约 150-200 元/月
```

### 购买步骤

1. **选择地域**：
   - 华东2（上海）- 国内访问最快
   - 华北2（北京）- 备选
   - 华南1（深圳）- 南方用户

2. **选择实例规格**：
   - 新用户：选择"突发性能实例 t5"（便宜）
   - 稳定需求：选择"计算型 c6" 或 "通用型 g6"

3. **选择镜像**：
   - 公共镜像 → Ubuntu → 22.04 64位

4. **配置网络**：
   - 默认专有网络（VPC）
   - 带宽：3-5Mbps 即可

5. **配置安全组**：
   - ✅ 勾选 22 端口（SSH）
   - ✅ 勾选 80 端口（HTTP）
   - ✅ 勾选 443 端口（HTTPS）

6. **设置密码**：
   - 设置 root 登录密码（记住！）

7. **确认购买**：
   - 建议先买 1 个月试用
   - 后续可以续费或升级

---

## 🌐 域名和备案

### 购买域名

1. **访问阿里云域名**：https://wanwang.aliyun.com
2. **搜索想要的域名**：
   ```
   例如：handwriting.com
         mywriting.cn
         hanzi-gen.com
   ```
3. **选择后缀**：
   - `.com` - 最通用（约 60 元/年）
   - `.cn` - 中国域名（约 30 元/年）
   - `.top` - 便宜（约 10 元/年，但不专业）

4. **加入清单并付款**

### 域名备案（重要！）

**🚨 在中国大陆，使用国内服务器必须备案！**

#### 备案流程

1. **准备材料**：
   - 身份证正反面照片
   - 手机号（用于验证）
   - 邮箱
   - 备案服务号（购买ECS后自动获得）

2. **进入备案系统**：
   - 登录阿里云控制台
   - 搜索"ICP备案"
   - 点击"首次备案"

3. **填写信息**：
   ```
   网站信息：
   - 网站名称：手写字体生成器（不能包含个人名字）
   - 网站内容：工具软件
   - 网站用途：个人博客/工具

   个人信息：
   - 姓名、身份证号
   - 联系方式
   - 详细地址
   ```

4. **上传资料**：
   - 上传身份证照片
   - 手持身份证照片（可能需要）

5. **等待审核**：
   - 初审：1-2 个工作日（阿里云）
   - 管局审核：10-20 个工作日
   - 总计：**约 1-2 周**

6. **备案成功**：
   - 收到备案号（如：京ICP备12345678号）
   - 必须在网站底部显示备案号

#### 🎯 加快备案技巧

- ✅ 资料填写准确，避免退回
- ✅ 网站名称简单，避免敏感词
- ✅ 提前准备好所有照片
- ✅ 工作日提交（周末不审核）

#### 备案期间可以先用 IP 访问

```
不备案：只能用 IP 地址访问（如 http://123.45.67.89）
备案后：可以用域名访问（如 http://handwriting.com）
```

---

## 🖥️ 服务器配置

### 1. 连接到服务器

#### Mac/Linux 用户

```bash
# 使用 SSH 连接
ssh root@你的服务器IP

# 例如
ssh root@123.45.67.89

# 首次连接会提示 yes/no，输入 yes
# 然后输入购买时设置的密码
```

#### Windows 用户

**方法一：使用阿里云控制台**
1. 登录阿里云控制台
2. 找到你的 ECS 实例
3. 点击"远程连接"
4. 选择"VNC 远程连接"

**方法二：使用 Xshell/PuTTY**
1. 下载安装 Xshell：https://www.xshell.com/zh/xshell/
2. 新建连接，输入服务器 IP
3. 用户名：root，密码：购买时设置的密码

### 2. 更新系统

```bash
# 更新软件包列表
sudo apt update

# 升级所有软件包
sudo apt upgrade -y

# 安装基础工具
sudo apt install -y git curl wget vim
```

### 3. 安装 Python 3

```bash
# Ubuntu 22.04 默认带 Python 3.10，验证版本
python3 --version

# 安装 pip 和 venv
sudo apt install -y python3-pip python3-venv

# 验证安装
pip3 --version
```

### 4. 安装 Node.js

```bash
# 安装 Node.js 18.x
curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt install -y nodejs

# 验证安装
node --version  # 应该显示 v18.x
npm --version   # 应该显示 9.x 或更高
```

### 5. 安装 Nginx

```bash
# 安装 Nginx
sudo apt install -y nginx

# 启动 Nginx
sudo systemctl start nginx
sudo systemctl enable nginx

# 验证安装
sudo systemctl status nginx

# 测试访问
# 在浏览器打开 http://你的服务器IP
# 应该看到 Nginx 欢迎页面
```

### 6. 配置防火墙

```bash
# 安装 ufw（Ubuntu 防火墙）
sudo apt install -y ufw

# 允许必要端口
sudo ufw allow 22/tcp    # SSH
sudo ufw allow 80/tcp    # HTTP
sudo ufw allow 443/tcp   # HTTPS

# 启用防火墙
sudo ufw enable

# 查看状态
sudo ufw status
```

---

## 🚀 部署应用

### 方式一：自动部署（推荐）

我们已经准备好了自动部署脚本！

#### 1. 下载代码

```bash
# 进入部署目录
cd /var/www

# 克隆项目
sudo git clone https://github.com/w-x-x-w/HandwritingGenerator.git handwriting

# 或者如果你有自己的仓库
# sudo git clone https://your-repo-url.git handwriting

# 进入项目目录
cd handwriting
```

#### 2. 运行部署脚本

```bash
# 给脚本执行权限
sudo chmod +x handwriting-web/deploy/deploy.sh

# 运行部署脚本
sudo handwriting-web/deploy/deploy.sh

# 脚本会自动完成：
# - 安装 Python 依赖
# - 构建前端
# - 配置 Nginx
# - 配置 Systemd 服务
# - 启动服务
```

#### 3. 修改域名配置

```bash
# 编辑 Nginx 配置
sudo nano /etc/nginx/sites-available/handwriting

# 找到这一行：
server_name _;

# 改为你的域名或 IP：
server_name handwriting.com www.handwriting.com;
# 或者暂时用 IP：
server_name 123.45.67.89;

# 保存：按 Ctrl+X，然后 Y，然后回车

# 重启 Nginx
sudo systemctl restart nginx
```

#### 4. 测试访问

在浏览器打开：
- http://你的IP地址（例如 http://123.45.67.89）
- 或 http://你的域名（如果已配置）

应该能看到手写字体生成器界面！

### 方式二：手动部署

如果自动脚本失败，参考 `DEPLOYMENT.md` 中的手动部署步骤。

---

## 🔒 配置域名和 HTTPS

### 1. 解析域名到服务器

1. **登录阿里云控制台**
2. **进入"云解析 DNS"**
3. **选择你的域名**
4. **添加记录**：

```
记录类型：A
主机记录：@（表示 handwriting.com）
记录值：你的服务器 IP（如 123.45.67.89）
TTL：10分钟

记录类型：A
主机记录：www（表示 www.handwriting.com）
记录值：你的服务器 IP
TTL：10分钟
```

5. **等待生效**（通常 10 分钟内）

6. **验证解析**：
```bash
# 在本地电脑运行
ping handwriting.com
# 应该返回你的服务器 IP
```

### 2. 配置免费 SSL 证书（HTTPS）

#### 方式一：使用 Let's Encrypt（推荐）

```bash
# 安装 Certbot
sudo apt install -y certbot python3-certbot-nginx

# 自动配置 HTTPS
sudo certbot --nginx -d handwriting.com -d www.handwriting.com

# 按提示操作：
# 1. 输入邮箱（用于证书到期提醒）
# 2. 同意服务条款（输入 Y）
# 3. 选择是否自动重定向 HTTP 到 HTTPS（选择 2）

# 测试自动续期
sudo certbot renew --dry-run
```

#### 方式二：使用阿里云免费证书

1. **申请免费证书**：
   - 阿里云控制台 → SSL证书 → 免费证书
   - 申请 → 填写域名 → 提交审核
   - 等待审核（通常几小时）

2. **下载证书**：
   - 下载 Nginx 版本的证书
   - 会得到两个文件：`.pem` 和 `.key`

3. **上传到服务器**：
```bash
# 创建证书目录
sudo mkdir -p /etc/nginx/ssl

# 上传证书（在本地电脑执行）
scp your-domain.pem root@你的IP:/etc/nginx/ssl/
scp your-domain.key root@你的IP:/etc/nginx/ssl/
```

4. **修改 Nginx 配置**：
```bash
sudo nano /etc/nginx/sites-available/handwriting

# 添加 HTTPS 配置（参考 deploy/nginx.conf）
# 然后重启
sudo systemctl restart nginx
```

### 3. 验证 HTTPS

访问：https://handwriting.com

✅ 应该看到浏览器地址栏的锁图标
✅ 证书信息显示你的域名

---

## 🌍 发布到网上

### 最终检查清单

在正式发布前，确保：

#### 功能检查
- [ ] 所有功能正常工作（渲染、导出、上传等）
- [ ] 各种字体都能正常显示
- [ ] 背景图片加载正常
- [ ] 移动端访问正常

#### 性能检查
```bash
# 检查服务器状态
sudo systemctl status handwriting
sudo systemctl status nginx

# 查看日志（确保没有错误）
sudo journalctl -u handwriting -n 50
sudo tail -f /var/log/nginx/error.log
```

#### 安全检查
- [ ] 已启用 HTTPS
- [ ] 防火墙已配置
- [ ] 只开放必要端口（22, 80, 443）
- [ ] 定期备份数据

#### 备案检查（如果在国内）
- [ ] 域名已完成备案
- [ ] 网站底部显示备案号
- [ ] 备案号链接到工信部网站

### 添加备案号到网站

编辑前端代码，在页面底部添加：

```bash
# 编辑前端代码（需要重新构建）
cd /var/www/handwriting/handwriting-web/frontend

# 找到合适的位置添加备案信息
# 例如在 App.vue 或专门的 Footer 组件中添加：
```

```html
<footer>
  <p>
    <a href="https://beian.miit.gov.cn/" target="_blank">
      京ICP备12345678号
    </a>
  </p>
</footer>
```

```bash
# 重新构建
npm run build

# 重启服务
sudo systemctl restart nginx
```

### 推广你的网站

1. **分享到社交媒体**：
   - 微信朋友圈
   - QQ空间
   - 微博
   - 知乎

2. **提交到搜索引擎**：
   - [百度站长平台](https://ziyuan.baidu.com/)
   - [360搜索站长平台](http://zhanzhang.so.com/)
   - [Google Search Console](https://search.google.com/search-console)

3. **发布到社区**：
   - GitHub（开源项目）
   - 掘金、思否
   - V2EX
   - 少数派

---

## 🔄 维护和更新

### 日常维护

#### 查看服务状态

```bash
# 查看后端服务
sudo systemctl status handwriting

# 查看 Nginx
sudo systemctl status nginx

# 查看服务器资源
htop  # 需要先安装：sudo apt install htop

# 查看磁盘空间
df -h

# 查看内存使用
free -h
```

#### 查看日志

```bash
# 查看后端日志
sudo journalctl -u handwriting -f

# 查看 Nginx 访问日志
sudo tail -f /var/log/nginx/access.log

# 查看 Nginx 错误日志
sudo tail -f /var/log/nginx/error.log
```

### 更新代码

```bash
# 进入项目目录
cd /var/www/handwriting

# 拉取最新代码
sudo git pull

# 重新构建前端
cd handwriting-web/frontend
npm run build

# 重启后端服务
sudo systemctl restart handwriting

# 重启 Nginx
sudo systemctl restart nginx
```

### 备份数据

#### 自动备份脚本

```bash
# 创建备份脚本
sudo nano /root/backup.sh
```

添加以下内容：

```bash
#!/bin/bash
# 手写字体生成器备份脚本

BACKUP_DIR="/root/backups"
DATE=$(date +%Y%m%d_%H%M%S)
PROJECT_DIR="/var/www/handwriting"

# 创建备份目录
mkdir -p $BACKUP_DIR

# 备份项目文件
tar -czf $BACKUP_DIR/handwriting-$DATE.tar.gz $PROJECT_DIR

# 备份 Nginx 配置
cp /etc/nginx/sites-available/handwriting $BACKUP_DIR/nginx-$DATE.conf

# 删除 7 天前的备份
find $BACKUP_DIR -name "handwriting-*.tar.gz" -mtime +7 -delete

echo "备份完成: $BACKUP_DIR/handwriting-$DATE.tar.gz"
```

```bash
# 添加执行权限
sudo chmod +x /root/backup.sh

# 测试备份
sudo /root/backup.sh

# 设置定时任务（每天凌晨 2 点）
sudo crontab -e

# 添加这一行：
0 2 * * * /root/backup.sh >> /var/log/backup.log 2>&1
```

### 监控和告警（可选）

#### 使用阿里云监控

1. 登录阿里云控制台
2. 进入"云监控"
3. 配置告警规则：
   - CPU 使用率 > 80%
   - 内存使用率 > 80%
   - 磁盘使用率 > 80%
   - 带宽使用率 > 80%

#### 简单的监控脚本

```bash
# 创建监控脚本
sudo nano /root/monitor.sh
```

```bash
#!/bin/bash
# 简单的服务器监控脚本

# 检查服务是否运行
if ! systemctl is-active --quiet handwriting; then
    echo "警告：后端服务已停止！" | mail -s "服务告警" your@email.com
    sudo systemctl restart handwriting
fi

if ! systemctl is-active --quiet nginx; then
    echo "警告：Nginx 已停止！" | mail -s "服务告警" your@email.com
    sudo systemctl restart nginx
fi

# 检查磁盘空间
DISK_USE=$(df -h / | awk 'NR==2 {print $5}' | sed 's/%//')
if [ $DISK_USE -gt 80 ]; then
    echo "警告：磁盘使用率 ${DISK_USE}%！" | mail -s "磁盘告警" your@email.com
fi
```

```bash
# 添加到定时任务（每 5 分钟检查一次）
sudo crontab -e

# 添加：
*/5 * * * * /root/monitor.sh
```

---

## 📊 性能优化

### 1. 启用 Nginx Gzip 压缩

Nginx 配置中已包含 Gzip 压缩，可以减少 60-80% 的传输数据量。

### 2. 配置浏览器缓存

已在 Nginx 配置中启用静态资源缓存。

### 3. 使用 CDN（可选）

如果网站流量大，可以使用阿里云 CDN：

1. **开通 CDN**：
   - 阿里云控制台 → CDN → 开通服务

2. **添加加速域名**：
   - 加速域名：cdn.handwriting.com
   - 源站：你的服务器 IP

3. **配置 CNAME**：
   - 在域名解析中添加 CNAME 记录

4. **费用**：
   - 按流量计费，约 0.24 元/GB
   - 小网站每月几元到几十元

### 4. 数据库优化（如需要）

当前项目不使用数据库，无需配置。

---

## 💰 成本控制

### 节省费用的方法

1. **选择合适配置**：
   - 初期流量小，2核2G 即可
   - 流量增大后再升级

2. **按量付费 vs 包年包月**：
   - 测试期：按量付费（随时可删除）
   - 稳定运行：包年包月（有折扣）

3. **带宽优化**：
   - 启用 CDN（流量费用更便宜）
   - 压缩图片和静态资源
   - 使用 Gzip 压缩

4. **利用优惠**：
   - 新用户优惠（首年很便宜）
   - 学生优惠（需学生认证）
   - 双11/618 促销活动

### 成本示例

**小型网站（100人/天）**：
```
服务器：2核2G，3Mbps  →  100 元/月
域名：.com  →  60 元/年（5元/月）
CDN：1GB/天  →  10 元/月
总计：约 115 元/月
```

**中型网站（1000人/天）**：
```
服务器：2核4G，5Mbps  →  180 元/月
域名：.com  →  5 元/月
CDN：10GB/天  →  70 元/月
总计：约 255 元/月
```

---

## 🎓 学习资源

### 阿里云文档
- [ECS 快速入门](https://help.aliyun.com/document_detail/25422.html)
- [域名备案流程](https://beian.aliyun.com/order/selfBaIndex.htm)
- [SSL 证书申请](https://help.aliyun.com/document_detail/28547.html)

### Linux 基础
- [Linux 命令大全](https://www.runoob.com/linux/linux-command-manual.html)
- [Nginx 配置指南](https://nginx.org/en/docs/)

### 故障排查
- [服务器无法访问](https://help.aliyun.com/document_detail/40744.html)
- [网站打不开检查清单](https://help.aliyun.com/document_detail/148020.html)

---

## 🆘 常见问题

### 1. 无法 SSH 连接服务器

**检查**：
- 安全组是否开放 22 端口
- IP 地址是否正确
- 密码是否正确

**解决**：
```bash
# 在阿里云控制台重置密码
# 或使用 VNC 远程连接
```

### 2. 网站无法访问

**检查清单**：
```bash
# 1. 检查服务状态
sudo systemctl status handwriting
sudo systemctl status nginx

# 2. 检查端口
sudo netstat -tuln | grep :80
sudo netstat -tuln | grep :5001

# 3. 检查安全组
# 在阿里云控制台检查是否开放 80、443 端口

# 4. 检查防火墙
sudo ufw status

# 5. 检查日志
sudo journalctl -u handwriting -n 50
sudo tail -f /var/log/nginx/error.log
```

### 3. 域名无法访问，IP 可以

**原因**：域名解析未生效或未备案

**解决**：
```bash
# 检查域名解析
ping your-domain.com

# 如果 ping 不通，检查阿里云 DNS 解析设置
# 如果域名未备案，必须完成备案才能访问
```

### 4. HTTPS 证书错误

**解决**：
```bash
# 检查证书
sudo certbot certificates

# 续期证书
sudo certbot renew

# 重启 Nginx
sudo systemctl restart nginx
```

### 5. 上传图片失败

**原因**：Nginx 请求体大小限制

**解决**：
```bash
sudo nano /etc/nginx/sites-available/handwriting

# 在 server 块中添加：
client_max_body_size 10M;

# 重启
sudo systemctl restart nginx
```

---

## ✅ 总结

完成以上步骤后，你的网站就可以：

✅ 在互联网上 24 小时访问
✅ 使用自己的域名（如 handwriting.com）
✅ 支持 HTTPS 安全连接
✅ 自动备份和监控
✅ 随时更新和维护

恭喜你成功部署！🎉

---

## 📞 技术支持

遇到问题可以：

1. 查看项目 Issues：https://github.com/w-x-x-w/HandwritingGenerator/issues
2. 阿里云工单系统（有技术支持）
3. 查看本项目的其他文档：
   - `DEPLOYMENT.md` - 通用部署文档
   - `README.md` - 项目说明
   - `WEB_QUICKSTART.md` - 快速开始
