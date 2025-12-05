# Vercel 部署指南

## 📋 部署概述

本指南将帮助你将手写字体生成器部署到 Vercel。由于 Vercel 的限制，我们采用以下架构：

**架构方案：**
- ✅ 前端：部署到 Vercel（完全支持）
- ✅ 后端：使用 Vercel Serverless Functions（有限支持）
- ⚠️ 文件存储：使用临时存储（生成的图片不永久保存）
- ⚠️ 字体/背景：打包到项目中

## ⚠️ 重要限制

使用 Vercel 部署会有以下限制：

1. **执行时间限制**：
   - 免费版：10 秒
   - Pro 版：60 秒
   - 图片生成超时可能失败

2. **文件存储**：
   - 生成的图片只在请求期间存在
   - 每次部署后上传的文件会丢失

3. **依赖包大小**：
   - Pillow 包较大，可能接近部署包大小限制

4. **字体文件**：
   - 需要将字体打包到项目中
   - 增加部署包大小

## 🚀 快速开始

### 方式一：使用 Vercel CLI（推荐）

#### 1. 安装 Vercel CLI

```bash
npm install -g vercel
```

#### 2. 登录 Vercel

```bash
vercel login
```

#### 3. 部署项目

```bash
# 在项目根目录执行
vercel
```

按照提示选择：
- 项目名称
- 项目路径（直接回车使用当前目录）
- 构建设置（使用默认设置）

#### 4. 生产部署

```bash
vercel --prod
```

### 方式二：通过 Vercel 网站部署

#### 1. 准备 Git 仓库

确保项目已推送到 GitHub/GitLab/Bitbucket：

```bash
git add .
git commit -m "Add Vercel deployment config"
git push origin main
```

#### 2. 导入到 Vercel

1. 访问 [vercel.com](https://vercel.com)
2. 登录/注册账号
3. 点击 "New Project"
4. 导入你的 Git 仓库
5. 配置构建设置（见下方）
6. 点击 "Deploy"

#### 3. 构建设置

```
Framework Preset: Vite
Root Directory: handwriting-web/frontend
Build Command: npm run build
Output Directory: dist
Install Command: npm install
```

#### 4. 环境变量（可选）

如果需要自定义 API 地址：
```
VITE_API_BASE_URL=https://your-domain.vercel.app
```

## 📁 项目结构调整

为了支持 Vercel 部署，项目结构如下：

```
HandwritingGenerator/
├── vercel.json              # Vercel 配置（新建）
├── api/                     # Serverless Functions（新建）
│   ├── render.py           # 图片渲染 API
│   ├── fonts.py            # 字体列表 API
│   ├── backgrounds.py      # 背景列表 API
│   └── create-background.py # 创建背景 API
├── handwriting-web/
│   └── frontend/            # 前端代码
│       ├── src/
│       ├── package.json
│       └── vite.config.js
├── fonts/                   # 字体文件
└── bgs/                     # 背景图片
```

## 🔧 配置文件

### 1. vercel.json

这个文件已经为你创建好了，包含：
- Serverless Functions 路由配置
- 构建设置
- 环境变量
- 超时设置

### 2. 前端 API 配置

编辑 `handwriting-web/frontend/src/api/handwriting.js`，将 API 基础 URL 改为：

```javascript
const BASE_URL = import.meta.env.VITE_API_BASE_URL || '/api'
```

这样：
- 开发环境：使用 Vite proxy 代理到 `http://localhost:5001`
- 生产环境：直接使用 Vercel 的 `/api` 路由

### 3. 前端 Vite 配置

`handwriting-web/frontend/vite.config.js` 保持不变，已配置好 proxy。

## 📝 部署步骤详解

### 步骤 1：准备 Vercel 配置

我已经为你创建了 `vercel.json` 配置文件，包含了所有必要的设置。

### 步骤 2：准备 Serverless Functions

我将为你创建适配 Vercel 的 API 函数：

- `/api/render.py` - 渲染图片
- `/api/fonts.py` - 获取字体列表
- `/api/backgrounds.py` - 获取背景列表
- `/api/create-background.py` - 创建纯色背景

### 步骤 3：测试本地部署

```bash
# 安装 Vercel CLI
npm install -g vercel

# 本地测试
vercel dev
```

访问 `http://localhost:3000` 测试功能。

### 步骤 4：生产部署

```bash
# 首次部署
vercel

# 生产部署
vercel --prod
```

## 🌐 访问你的应用

部署成功后，Vercel 会提供一个域名：

```
https://your-project-name.vercel.app
```

你也可以：
1. 在 Vercel 控制台绑定自定义域名
2. 自动获得 SSL 证书
3. 全球 CDN 加速

## 🔍 常见问题

### 1. 部署失败：包太大

**问题**：Serverless Functions 超过大小限制

**解决**：
```bash
# 删除不必要的字体文件
# 只保留常用的 2-3 个字体
cd fonts/
# 保留需要的字体，删除其他
```

### 2. 图片生成超时

**问题**：生成大图片或复杂文本超过 10 秒

**解决**：
- 升级到 Vercel Pro（60 秒超时）
- 或使用其他平台（Render.com、Railway.app）

### 3. 字体不显示

**问题**：字体文件路径不正确

**解决**：
```bash
# 确保字体在正确位置
ls fonts/
# 应该看到 .ttf 文件
```

### 4. 背景图片不显示

**问题**：背景图片路径不正确

**解决**：
```bash
# 确保背景在正确位置
ls bgs/
# 应该看到 .png/.jpg 文件
```

### 5. 本地开发正常，部署后 API 404

**问题**：API 路由配置不正确

**解决**：
检查 `vercel.json` 中的路由配置：
```json
{
  "rewrites": [
    { "source": "/api/(.*)", "destination": "/api/$1" }
  ]
}
```

## 🎯 优化建议

### 1. 减小部署包大小

```bash
# 只保留必要的字体（2-3个）
cd fonts/
ls -lh  # 查看文件大小
# 删除不常用的字体

# 只保留必要的背景（3-5个）
cd bgs/
ls -lh
# 删除不常用的背景
```

### 2. 使用外部图片存储（可选）

如果需要永久保存生成的图片，可以使用：

- **Cloudinary**（推荐）：免费 25GB
- **Vercel Blob**：需要 Pro 套餐
- **AWS S3**：按使用量付费

### 3. 启用缓存

在 `vercel.json` 中已配置静态资源缓存：

```json
{
  "headers": [
    {
      "source": "/assets/(.*)",
      "headers": [
        {
          "key": "Cache-Control",
          "value": "public, max-age=31536000, immutable"
        }
      ]
    }
  ]
}
```

## 🔄 更新部署

每次修改代码后：

```bash
# 拉取最新代码
git pull

# 重新部署
vercel --prod
```

或者在 Vercel 控制台：
- 每次 Git push 到主分支会自动部署
- 可以在 Deployments 页面查看部署状态

## 📊 监控和日志

### 查看部署日志

1. 访问 [vercel.com/dashboard](https://vercel.com/dashboard)
2. 选择你的项目
3. 点击 "Deployments"
4. 查看构建日志和运行日志

### 查看实时日志

```bash
vercel logs
```

### 查看函数执行情况

在 Vercel 控制台可以看到：
- 函数调用次数
- 执行时间
- 错误率
- 带宽使用

## 🆚 Vercel vs 其他平台对比

| 平台 | 优点 | 缺点 | 适用场景 |
|------|------|------|----------|
| **Vercel** | 部署简单、免费、CDN 快 | 函数超时限制、临时存储 | 演示、小流量 |
| **Render.com** | 支持持久存储、无超时限制 | 构建时间较长 | 生产环境（推荐）|
| **Railway.app** | 配置简单、支持持久卷 | 免费额度有限 | 中小型项目 |
| **传统 VPS** | 完全控制、稳定 | 需要自己维护 | 大型生产环境 |

## 💡 推荐的混合方案

最佳实践：

1. **前端**：部署到 Vercel（免费、快速）
2. **后端**：部署到 Render.com（免费、稳定）
3. **配置 CORS**：允许 Vercel 域名访问后端

这样可以：
- ✅ 利用 Vercel 的 CDN 加速前端
- ✅ 利用 Render 的持久存储保存后端数据
- ✅ 两者都有免费套餐
- ✅ 各自发挥优势

## 📚 相关资源

- [Vercel 官方文档](https://vercel.com/docs)
- [Vercel Serverless Functions](https://vercel.com/docs/functions/serverless-functions)
- [Vercel CLI 文档](https://vercel.com/docs/cli)
- [本项目完整部署指南](./DEPLOYMENT.md)

## 🆘 获取帮助

如果遇到问题：

1. 查看 Vercel 部署日志
2. 检查浏览器控制台错误
3. 查看本项目 Issues：[GitHub Issues](https://github.com/w-x-x-w/HandwritingGenerator/issues)

---

## 下一步

现在我将为你创建必要的配置文件和 Serverless Functions。请继续等待...
