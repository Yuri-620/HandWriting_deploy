<<<<<<< HEAD
# HandwritingGenerator Web 版本

手写字体图片生成器的 Web 版本，支持在 Chrome、Edge 等现代浏览器中访问使用。

## 功能特点

- ✅ 实时预览手写文本效果
- ✅ 完整的参数配置（字体、颜色、大小、间距等）
- ✅ 多种手写字体可选
- ✅ 自定义背景图片
- ✅ 创建纯色背景
- ✅ Word 文档上传并提取文本
- ✅ 一键导出生成的图片
- ✅ 响应式设计，适配不同屏幕

## 技术栈

### 后端
- Flask 3.0.0 - Web 框架
- Pillow 10.2.0 - 图像处理
- python-docx 1.1.0 - Word 文档解析
- Flask-CORS - 跨域支持

### 前端
- Vue 3 - 前端框架
- Element Plus - UI 组件库
- Vite - 构建工具
- Axios - HTTP 客户端

## 快速开始

### 方式一：使用启动脚本（推荐）

```bash
cd handwriting-web
./start.sh
```

脚本会自动：
1. 创建 Python 虚拟环境并安装依赖
2. 安装 npm 依赖
3. 启动后端服务器（端口 5000）
4. 启动前端开发服务器（端口 3000）

### 方式二：手动启动

#### 1. 启动后端

```bash
cd handwriting-web/backend

# 创建虚拟环境
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt

# 启动服务器
python app.py
```

后端服务将运行在 `http://localhost:5000`

#### 2. 启动前端

```bash
cd handwriting-web/frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

前端服务将运行在 `http://localhost:3000`

## 使用方法

1. 在浏览器中打开 `http://localhost:3000`
2. 左侧配置面板中输入文字并调整参数：
   - 选择字体和背景
   - 设置字体颜色、大小、粗细
   - 调整文字位置和显示区域
   - 设置字间距和行间距
3. 右侧实时预览生成的图片
4. 点击"导出图片"按钮下载

## 主要功能说明

### 背景设置
- 从列表中选择预设背景图片
- 或点击"创建纯色背景"自定义：
  - 选择颜色和透明度
  - 设置图片尺寸
  - 提供常用预设尺寸（A4、信纸、1080P、4K等）

### 文本输入
- 直接在文本框中输入要显示的文字
- 或点击"上传 Word 文档"自动提取文本

### 参数调整
- **位置和尺寸**：
  - X/Y 坐标：文字在背景上的起始位置
  - 显示宽度/高度：文字区域的范围

- **字体样式**：
  - 文字大小：1-100
  - 文字粗细：100-1000
  - 字体间距：字符之间的距离
  - 行间距：行与行之间的距离

### 实时预览
- 参数调整后自动重新渲染（1秒防抖）
- 支持缩放查看细节
- 点击"重新渲染"按钮手动刷新

### 导出图片
- 点击"导出图片"按钮
- 或使用快捷键 `Ctrl+S`
- 图片以 PNG 格式下载，支持透明背景

## 项目结构

```
handwriting-web/
├── backend/              # 后端服务
│   ├── app.py           # Flask 应用入口
│   ├── requirements.txt # Python 依赖
│   ├── services/        # 业务逻辑
│   │   ├── image_generator.py  # 图片生成
│   │   └── word_parser.py      # Word 解析
│   ├── utils/           # 工具函数
│   ├── static/          # 静态资源（字体、背景）
│   └── uploads/         # 生成的图片存储
│
├── frontend/            # 前端应用
│   ├── src/
│   │   ├── main.js      # 应用入口
│   │   ├── App.vue      # 根组件
│   │   ├── api/         # API 调用封装
│   │   ├── views/       # 页面视图
│   │   ├── components/  # UI 组件
│   │   └── styles/      # 样式文件
│   ├── index.html       # HTML 模板
│   ├── package.json     # npm 依赖
│   └── vite.config.js   # Vite 配置
│
├── start.sh             # 启动脚本
└── README.md            # 本文档
```

## 常见问题

### 1. 端口被占用
如果 5000 或 3000 端口被占用，可以修改配置：
- 后端：修改 `backend/app.py` 中的 `port=5000`
- 前端：修改 `frontend/vite.config.js` 中的 `port: 3000`

### 2. 字体或背景不显示
确保项目根目录下的 `fonts/` 和 `bgs/` 文件夹存在，且包含字体文件和背景图片。

### 3. 跨域问题
开发环境下已配置 CORS，如遇到跨域问题，检查：
- 后端是否启用了 Flask-CORS
- 前端 Vite 配置中的代理设置是否正确

## 生产环境部署

### 前端构建

```bash
cd frontend
npm run build
```

构建产物在 `frontend/dist/` 目录

### 后端生产部署

使用 gunicorn 运行：

```bash
cd backend
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

推荐配合 Nginx 作为反向代理。

## 局域网访问

要在局域网内其他设备访问：

1. 后端修改为监听所有地址（`app.run(host='0.0.0.0', port=5000)`）
2. 前端修改 API 基础 URL 为服务器 IP 地址
3. 确保防火墙允许相应端口访问

## 开发指南

### 添加新字体
1. 将 .ttf 字体文件放入项目根目录的 `fonts/` 文件夹
2. 后端会自动扫描并在 API 中返回

### 添加新背景
1. 将图片文件（PNG/JPG）放入项目根目录的 `bgs/` 文件夹
2. 后端会自动扫描并在 API 中返回

### API 接口文档

访问 `http://localhost:5000` 可查看所有可用的 API 端点。

## 许可证

MIT License

## 相关链接

- [桌面版本](../README.md) - PyQt6 桌面应用
- [项目主页](https://github.com/w-x-x-w/HandwritingGenerator)
# HandWriting_deploy
=======
# HandWriting_deploy
>>>>>>> fb527e6c8bfedc81b3946f11b81ab4380d62bfd9
