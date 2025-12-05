# HandwritingGenerator Web 版本 - 快速开始指南

## 最简单的启动方式

```bash
cd handwriting-web
./start.sh
```

脚本会自动完成所有设置，然后：
- 后端 API 运行在：http://localhost:5000
- 前端界面运行在：http://localhost:3000

在浏览器中打开 http://localhost:3000 即可使用！

## 手动启动（如果自动脚本失败）

### 终端 1 - 启动后端

```bash
cd handwriting-web/backend

# 创建并激活虚拟环境
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt

# 启动后端服务器
python app.py
```

### 终端 2 - 启动前端

```bash
cd handwriting-web/frontend

# 安装依赖（首次运行）
npm install

# 启动前端开发服务器
npm run dev
```

## 使用步骤

1. **打开浏览器** → 访问 http://localhost:3000

2. **配置参数**（左侧面板）：
   - 选择字体和背景图片
   - 输入要显示的文字
   - 调整字体颜色、大小、粗细
   - 设置文字位置和显示区域
   - 调整字间距和行间距

3. **查看预览**（右侧画布）：
   - 实时显示生成的效果
   - 可以缩放查看细节

4. **导出图片**：
   - 点击"导出图片"按钮
   - 或使用快捷键 Ctrl+S

## 高级功能

### 创建自定义背景
1. 点击"创建纯色背景"按钮
2. 选择颜色和尺寸
3. 可选择预设尺寸（A4、信纸、1080P、4K等）

### 从 Word 导入文本
1. 点击"上传 Word 文档"按钮
2. 选择 .docx 文件
3. 自动提取文本内容

## 常见问题

### 端口被占用
如果 5000 或 3000 端口被占用：
- 修改后端端口：编辑 `backend/app.py`，更改 `port=5000`
- 修改前端端口：编辑 `frontend/vite.config.js`，更改 `port: 3000`

### 字体或背景不显示
确保项目根目录存在 `fonts/` 和 `bgs/` 文件夹，且包含相应文件。

### 无法访问
检查防火墙设置，确保允许 5000 和 3000 端口的连接。

## 浏览器兼容性

支持所有现代浏览器：
- ✅ Chrome / Edge (推荐)
- ✅ Firefox
- ✅ Safari

## 局域网访问

如需让局域网内其他设备访问：

1. 修改后端绑定地址：
   ```python
   # backend/app.py 最后一行
   app.run(host='0.0.0.0', port=5000)
   ```

2. 修改前端 API 地址：
   ```bash
   # 在 frontend 目录创建 .env 文件
   echo "VITE_API_BASE_URL=http://你的IP地址:5000" > .env
   ```

3. 获取本机 IP 地址：
   ```bash
   # macOS/Linux
   ifconfig | grep "inet "

   # Windows
   ipconfig
   ```

4. 在其他设备浏览器访问：`http://你的IP地址:3000`

## 停止服务器

按 `Ctrl+C` 停止运行的服务器

## 更多信息

- 详细文档：查看 `handwriting-web/README.md`
- 桌面版本：运行 `python main.py`
- 项目主页：https://github.com/w-x-x-w/HandwritingGenerator
