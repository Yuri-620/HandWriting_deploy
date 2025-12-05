# 🚀 超简单部署指南 (Render.com)

**适合不懂部署的新手 - 5分钟搞定!**

## ✅ 为什么选择 Render.com?

- 💰 **完全免费**(个人使用额度足够)
- 🌍 **不需要备案**(国外服务)
- ⚡ **超级简单**(只需点击几次)
- 📦 **持久存储**(生成的图片永久保存)
- ⏱️ **无超时限制**(图片生成不会超时)

---

## 📝 准备工作

### 第1步:确保代码在 GitHub 上

你的代码已经在 GitHub 上了:
```
https://github.com/cpython666/HandwritingGenerator
```

✅ 准备完成!

### 第2步:提交刚才的修改到 GitHub

在终端运行以下命令:

```bash
# 添加所有修改
git add .

# 提交修改
git commit -m "Add Render.com deployment config"

# 推送到 GitHub
git push
```

---

## 🎯 开始部署 (只需3步!)

### 第1步:注册 Render.com

1. 访问 [render.com](https://render.com)
2. 点击右上角 **"Get Started"** 或 **"Sign Up"**
3. 选择 **"Sign in with GitHub"**(用 GitHub 账号登录,更方便)
4. 授权 Render 访问你的 GitHub 仓库

### 第2步:创建新服务

1. 登录后,点击 **"New +"** 按钮
2. 选择 **"Blueprint"** (蓝图部署)
3. 选择你的 GitHub 仓库: **HandwritingGenerator**
4. Render 会自动检测到 `render.yaml` 配置文件
5. 点击 **"Apply"** 按钮

### 第3步:等待部署完成

1. Render 会自动开始构建和部署(大约需要 5-10 分钟)
2. 你会看到构建日志滚动显示
3. 等待状态变成 **"Live"**(绿色)
4. 点击服务名称旁边的 URL,就能访问你的网站了!

**就这样!部署完成!** 🎉

---

## 🌐 访问你的网站

部署成功后,Render 会给你一个免费域名,类似:

```
https://handwriting-generator-xxxx.onrender.com
```

这个域名可以直接分享给朋友使用!

---

## 🎨 自定义域名(可选)

如果你有自己的域名,可以绑定:

1. 在 Render 控制台,点击你的服务
2. 进入 **"Settings"** 标签
3. 找到 **"Custom Domain"** 部分
4. 点击 **"Add Custom Domain"**
5. 输入你的域名(如 `handwriting.example.com`)
6. 按照提示添加 DNS 记录(CNAME 或 A 记录)
7. 等待 SSL 证书自动配置(约 5 分钟)

**完成!现在你的网站有了专属域名!**

---

## 🔄 更新网站

当你修改了代码想更新网站时:

### 方式一:自动部署(推荐)

```bash
# 本地修改代码后
git add .
git commit -m "Update something"
git push
```

**Render 会自动检测到更新并重新部署!** (约 5 分钟)

### 方式二:手动部署

1. 登录 Render 控制台
2. 点击你的服务
3. 点击 **"Manual Deploy"** → **"Deploy latest commit"**

---

## 📊 查看状态和日志

### 查看服务状态

1. 登录 Render 控制台
2. 点击你的服务
3. 可以看到:
   - 运行状态(Live/Building/Failed)
   - CPU 和内存使用情况
   - 请求数量
   - 构建历史

### 查看日志

1. 点击 **"Logs"** 标签
2. 可以看到实时日志
3. 如果出错,这里会显示错误信息

---

## ❓ 常见问题

### Q1: 部署失败怎么办?

**A:** 查看构建日志,找到错误信息。常见问题:
- Node.js 版本不匹配 → 修改 `render.yaml` 中的 `NODE_VERSION`
- Python 版本不匹配 → 修改 `render.yaml` 中的 `PYTHON_VERSION`
- 依赖安装失败 → 检查 `requirements.txt` 和 `package.json`

### Q2: 网站访问很慢怎么办?

**A:** 免费版服务在 15 分钟无访问后会自动休眠,下次访问需要 30 秒唤醒。解决方案:
- 升级到付费版(每月 $7)
- 使用 UptimeRobot 等服务定期访问网站保持唤醒

### Q3: 可以升级服务吗?

**A:** 可以!在 Render 控制台:
1. 点击你的服务
2. 进入 **"Settings"** 标签
3. 找到 **"Instance Type"** 部分
4. 选择付费计划(更快速度、不休眠、更多资源)

### Q4: 如何查看生成了多少图片?

**A:**
1. 登录 Render 控制台
2. 点击你的服务
3. 进入 **"Disks"** 标签
4. 可以看到存储使用情况

### Q5: 免费额度够用吗?

**A:** Render 免费版提供:
- ✅ 750 小时/月运行时间(一个服务完全够用)
- ✅ 1GB 持久存储(可以存储几千张图片)
- ✅ 无限流量
- ⚠️ 服务会在无访问时休眠(下次访问需要 30 秒唤醒)

**对于个人使用和小流量网站,完全够用!**

---

## 💡 其他部署选项(如果 Render 不满意)

如果 Render 不适合,还有这些选择:

### Railway.app
- **优点**: 配置更简单,界面更漂亮
- **缺点**: 免费额度较少($5 额度/月)
- **适合**: 个人项目,预算有限

### Fly.io
- **优点**: 全球 CDN,速度快
- **缺点**: 配置稍复杂
- **适合**: 需要全球加速的项目

### Heroku
- **优点**: 老牌服务,稳定
- **缺点**: 免费版已取消,需付费
- **适合**: 商业项目

---

## 🆘 需要帮助?

如果遇到问题:

1. 查看 Render 构建日志(最详细)
2. 查看本项目的 Issues: https://github.com/cpython666/HandwritingGenerator/issues
3. 查看 Render 官方文档: https://render.com/docs

---

## 🎉 恭喜!

你已经成功把你的手写字体生成器部署到互联网上了!

现在可以:
- ✅ 随时随地访问
- ✅ 分享给朋友使用
- ✅ 不需要备案
- ✅ 完全免费

**享受你的成果吧!** 🚀
