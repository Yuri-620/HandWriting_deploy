"""
获取可用背景列表 API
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
            # 获取背景目录路径
            bgs_dir = Path(__file__).parent.parent / 'bgs'

            if not bgs_dir.exists():
                bgs_dir.mkdir(parents=True, exist_ok=True)

            # 读取背景文件列表
            backgrounds = []
            if bgs_dir.is_dir():
                for bg_file in bgs_dir.glob('*'):
                    if bg_file.suffix.lower() in ['.png', '.jpg', '.jpeg']:
                        backgrounds.append({
                            'name': bg_file.name,
                            'thumbnail': f'/api/bg-preview?name={bg_file.name}'
                        })

            # 排序
            backgrounds.sort(key=lambda x: x['name'])

            # 返回响应
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()

            response = {'backgrounds': backgrounds}
            self.wfile.write(json.dumps(response, ensure_ascii=False).encode('utf-8'))

        except Exception as e:
            self.send_response(500)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()

            error_response = {
                'success': False,
                'error': f'获取背景列表失败: {str(e)}'
            }
            self.wfile.write(json.dumps(error_response, ensure_ascii=False).encode('utf-8'))

    def do_OPTIONS(self):
        """处理 OPTIONS 请求（CORS 预检）"""
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
