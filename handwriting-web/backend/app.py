"""
Flask 主应用 - 手写字体图片生成器 Web API
"""
from flask import Flask, request, jsonify, send_file, send_from_directory
from flask_cors import CORS
from services.image_generator import ImageGenerator
from services.word_parser import WordParser
import os
import traceback

# 初始化 Flask 应用
# 配置静态文件目录为前端构建产物
app = Flask(__name__,
            static_folder='../frontend/dist',
            static_url_path='')
CORS(app)  # 启用跨域支持

# 初始化服务
generator = ImageGenerator()
parser = WordParser()


@app.route('/')
def index():
    """首页 - 返回前端页面或API信息"""
    # 检查是否存在前端构建产物
    frontend_index = os.path.join(app.static_folder, 'index.html')
    if os.path.exists(frontend_index):
        return send_from_directory(app.static_folder, 'index.html')

    # 如果前端未构建,返回 API 信息
    return jsonify({
        'name': '手写字体图片生成器 API',
        'version': '1.0.0',
        'endpoints': {
            'render': 'POST /api/render',
            'download': 'GET /api/download/{image_id}.png',
            'upload_word': 'POST /api/upload/word',
            'fonts': 'GET /api/fonts',
            'backgrounds': 'GET /api/backgrounds',
            'background_preview': 'GET /api/bg-preview/{bg_name}',
            'create_background': 'POST /api/create-background'
        }
    })


@app.route('/api/render', methods=['POST'])
def render_image():
    """
    渲染文本图片

    Request Body (JSON):
    {
        "text": "要显示的文字",
        "background": "letter.png",
        "font": "hand.ttf",
        "font_size": 16,
        "font_color": "#000000",
        "font_weight": 500,
        "x": 100,
        "y": 100,
        "text_width": 500,
        "text_height": 200,
        "letter_spacing": 0.1,
        "line_spacing": 1.2
    }

    Returns:
        JSON: {
            "success": true,
            "image_url": "/api/download/{uuid}.png",
            "image_id": "{uuid}"
        }
    """
    try:
        params = request.json

        # 验证必需参数
        required_fields = ['text', 'background', 'font', 'font_size', 'font_color',
                           'x', 'y', 'text_width', 'letter_spacing', 'line_spacing']

        for field in required_fields:
            if field not in params:
                return jsonify({
                    'success': False,
                    'error': f'缺少必需参数: {field}'
                }), 400

        # 生成图片
        image_id = generator.generate(params)

        return jsonify({
            'success': True,
            'image_url': f'/api/download/{image_id}.png',
            'image_id': image_id
        })

    except FileNotFoundError as e:
        return jsonify({'success': False, 'error': str(e)}), 404
    except ValueError as e:
        return jsonify({'success': False, 'error': str(e)}), 400
    except Exception as e:
        print(f"渲染错误: {str(e)}")
        traceback.print_exc()
        return jsonify({'success': False, 'error': f'内部错误: {str(e)}'}), 500


@app.route('/api/download/<image_id>.png', methods=['GET'])
def download_image(image_id):
    """
    下载生成的图片

    Args:
        image_id (str): 图片 ID (UUID)

    Returns:
        PNG 图片文件
    """
    file_path = f'./uploads/{image_id}.png'

    if not os.path.exists(file_path):
        return jsonify({'error': '图片不存在'}), 404

    return send_file(file_path, mimetype='image/png')


@app.route('/api/upload/word', methods=['POST'])
def upload_word():
    """
    上传并解析 Word 文档

    Request:
        multipart/form-data
        file: Word 文件 (.docx)

    Returns:
        JSON: {
            "success": true,
            "text": "提取的文本内容",
            "filename": "document.docx"
        }
    """
    if 'file' not in request.files:
        return jsonify({'success': False, 'error': '未上传文件'}), 400

    file = request.files['file']

    if file.filename == '':
        return jsonify({'success': False, 'error': '文件名为空'}), 400

    if not file.filename.endswith('.docx'):
        return jsonify({'success': False, 'error': '只支持 .docx 格式的 Word 文档'}), 400

    # 保存临时文件
    temp_path = os.path.join('./uploads', file.filename)
    file.save(temp_path)

    try:
        # 提取文本
        text = parser.extract_text(temp_path)

        return jsonify({
            'success': True,
            'text': text,
            'filename': file.filename
        })

    except Exception as e:
        print(f"解析 Word 错误: {str(e)}")
        traceback.print_exc()
        return jsonify({'success': False, 'error': str(e)}), 500

    finally:
        # 清理临时文件
        if os.path.exists(temp_path):
            os.remove(temp_path)


@app.route('/api/fonts', methods=['GET'])
def get_fonts():
    """
    获取可用字体列表

    Returns:
        JSON: {
            "fonts": [
                {"name": "hand.ttf", "display_name": "手写体1"},
                ...
            ]
        }
    """
    fonts_dir = './static/fonts'

    if not os.path.exists(fonts_dir):
        return jsonify({'fonts': []})

    try:
        # 读取真实路径（处理符号链接）
        real_fonts_dir = os.path.realpath(fonts_dir)
        fonts = [f for f in os.listdir(real_fonts_dir) if f.endswith('.ttf')]

        # 生成显示名称
        font_list = []
        for font in fonts:
            display_name = font.replace('.ttf', '')
            font_list.append({
                'name': font,
                'display_name': display_name
            })

        return jsonify({'fonts': font_list})

    except Exception as e:
        print(f"读取字体列表错误: {str(e)}")
        return jsonify({'fonts': []})


@app.route('/api/backgrounds', methods=['GET'])
def get_backgrounds():
    """
    获取可用背景列表

    Returns:
        JSON: {
            "backgrounds": [
                {"name": "letter.png", "thumbnail": "/api/bg-preview/letter.png"},
                ...
            ]
        }
    """
    bgs_dir = './static/bgs'

    if not os.path.exists(bgs_dir):
        return jsonify({'backgrounds': []})

    try:
        # 读取真实路径（处理符号链接）
        real_bgs_dir = os.path.realpath(bgs_dir)
        backgrounds = [f for f in os.listdir(real_bgs_dir)
                       if f.endswith(('.png', '.jpg', '.jpeg'))]

        bg_list = []
        for bg in backgrounds:
            bg_list.append({
                'name': bg,
                'thumbnail': f'/api/bg-preview/{bg}'
            })

        return jsonify({'backgrounds': bg_list})

    except Exception as e:
        print(f"读取背景列表错误: {str(e)}")
        return jsonify({'backgrounds': []})


@app.route('/api/bg-preview/<bg_name>', methods=['GET'])
def preview_background(bg_name):
    """
    预览背景图片

    Args:
        bg_name (str): 背景图片文件名

    Returns:
        图片文件
    """
    # 读取真实路径（处理符号链接）
    real_bgs_dir = os.path.realpath('./static/bgs')
    file_path = os.path.join(real_bgs_dir, bg_name)

    if not os.path.exists(file_path):
        return jsonify({'error': '背景图片不存在'}), 404

    return send_file(file_path)


@app.route('/api/create-background', methods=['POST'])
def create_background():
    """
    创建纯色背景图片

    Request Body (JSON):
    {
        "color": "#ffffff",
        "width": 1000,
        "height": 1000,
        "opacity": 255
    }

    Returns:
        JSON: {
            "success": true,
            "background_name": "custom-bg-{uuid}.png"
        }
    """
    try:
        params = request.json

        # 验证参数
        required_fields = ['color', 'width', 'height']
        for field in required_fields:
            if field not in params:
                return jsonify({
                    'success': False,
                    'error': f'缺少必需参数: {field}'
                }), 400

        # 创建背景
        bg_name = generator.create_solid_background(
            color=params['color'],
            width=params['width'],
            height=params['height'],
            opacity=params.get('opacity', 255)
        )

        return jsonify({
            'success': True,
            'background_name': bg_name
        })

    except Exception as e:
        print(f"创建背景错误: {str(e)}")
        traceback.print_exc()
        return jsonify({'success': False, 'error': str(e)}), 500


@app.errorhandler(404)
def not_found(e):
    """处理 404 错误 - 用于支持前端路由"""
    # 如果请求路径是 API,返回 JSON 错误
    if request.path.startswith('/api/'):
        return jsonify({'error': 'API endpoint not found'}), 404

    # 否则返回前端页面(支持 Vue Router history 模式)
    frontend_index = os.path.join(app.static_folder, 'index.html')
    if os.path.exists(frontend_index):
        return send_from_directory(app.static_folder, 'index.html')

    return jsonify({'error': 'Not found'}), 404


if __name__ == '__main__':
    # 创建必要的目录
    os.makedirs('./uploads', exist_ok=True)
    os.makedirs('./static/fonts', exist_ok=True)
    os.makedirs('./static/bgs', exist_ok=True)

    print("=" * 60)
    print("手写字体图片生成器 API 服务器")
    print("=" * 60)
    print(f"服务地址: http://localhost:5001")
    print(f"API 文档: http://localhost:5001")
    print("=" * 60)

    # 运行开发服务器
    app.run(debug=True, host='0.0.0.0', port=5001)
