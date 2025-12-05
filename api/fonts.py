"""
获取可用字体列表 API
Vercel Serverless Function
"""
from http.server import BaseHTTPRequestHandler
import json
import os
from pathlib import Path


class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        """处理 GET 请求"""
        try:
            # 获取字体目录路径
            fonts_dir = Path(__file__).parent.parent / 'fonts'

            if not fonts_dir.exists():
                fonts_dir.mkdir(parents=True, exist_ok=True)

            # 读取字体文件列表
            fonts = []
            if fonts_dir.is_dir():
                for font_file in fonts_dir.glob('*.ttf'):
                    display_name = font_file.stem  # 去掉 .ttf 后缀
                    fonts.append({
                        'name': font_file.name,
                        'display_name': display_name
                    })

            # 排序
            fonts.sort(key=lambda x: x['name'])

            # 返回响应
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()

            response = {'fonts': fonts}
            self.wfile.write(json.dumps(response, ensure_ascii=False).encode('utf-8'))

        except Exception as e:
            self.send_response(500)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()

            error_response = {
                'success': False,
                'error': f'获取字体列表失败: {str(e)}'
            }
            self.wfile.write(json.dumps(error_response, ensure_ascii=False).encode('utf-8'))

    def do_OPTIONS(self):
        """处理 OPTIONS 请求（CORS 预检）"""
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
