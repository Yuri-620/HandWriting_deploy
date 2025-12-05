"""
图像生成服务 - 核心渲染逻辑
"""
from PIL import Image, ImageDraw, ImageFont
import os
import uuid
from utils.text_wrapper import TextWrapper


class ImageGenerator:
    """手写字体图片生成器"""

    def __init__(self, fonts_dir='./static/fonts', bgs_dir='./static/bgs', output_dir='./uploads'):
        """
        初始化图像生成器

        Args:
            fonts_dir (str): 字体文件目录
            bgs_dir (str): 背景图片目录
            output_dir (str): 输出目录
        """
        self.fonts_dir = fonts_dir
        self.bgs_dir = bgs_dir
        self.output_dir = output_dir

        # 确保输出目录存在
        os.makedirs(self.output_dir, exist_ok=True)

    def generate(self, params):
        """
        生成手写字体图片

        Args:
            params (dict): 渲染参数
                - text (str): 要显示的文字
                - background (str): 背景图片文件名
                - font (str): 字体文件名
                - font_size (int): 字体大小
                - font_color (str): 字体颜色 (#RRGGBB)
                - font_weight (int): 字体粗细 (100-1000，暂时简化处理)
                - x (int): 文字起始 X 坐标
                - y (int): 文字起始 Y 坐标
                - text_width (int): 文字区域宽度
                - text_height (int): 文字区域高度（暂未使用）
                - letter_spacing (float): 字间距（em 单位）
                - line_spacing (float): 行间距倍数

        Returns:
            str: 生成的图片 ID（UUID）

        Raises:
            FileNotFoundError: 背景或字体文件不存在
            ValueError: 参数错误
        """
        # 1. 加载背景图片
        bg_path = os.path.join(self.bgs_dir, params['background'])
        if not os.path.exists(bg_path):
            raise FileNotFoundError(f"背景图片不存在: {params['background']}")

        img = Image.open(bg_path).convert('RGBA')
        draw = ImageDraw.Draw(img)

        # 2. 加载字体
        font_path = os.path.join(self.fonts_dir, params['font'])
        if not os.path.exists(font_path):
            raise FileNotFoundError(f"字体文件不存在: {params['font']}")

        try:
            font = ImageFont.truetype(font_path, params['font_size'])
        except Exception as e:
            raise ValueError(f"加载字体失败: {str(e)}")

        # 3. 处理文本换行
        lines = TextWrapper.wrap_text(
            params['text'],
            font,
            params['text_width']
        )

        # 4. 解析颜色
        color = self._parse_color(params['font_color'])

        # 5. 计算行高
        line_height = params['font_size'] * params['line_spacing']

        # 6. 计算字间距（像素）
        letter_spacing_px = params['letter_spacing'] * params['font_size']

        # 7. 逐行绘制文本
        y_offset = params['y']

        for line in lines:
            if not line.strip():  # 空行
                y_offset += line_height
                continue

            x_offset = params['x']

            # 根据字体粗细决定是否使用描边效果
            if params.get('font_weight', 500) > 600:
                # 粗体效果：通过多次偏移绘制模拟
                stroke_width = 1 if params['font_weight'] <= 700 else 2
                for dx in range(-stroke_width, stroke_width + 1):
                    for dy in range(-stroke_width, stroke_width + 1):
                        self._draw_line_with_spacing(
                            draw, line, font, x_offset + dx, y_offset + dy,
                            letter_spacing_px, color
                        )
            else:
                # 正常绘制
                self._draw_line_with_spacing(
                    draw, line, font, x_offset, y_offset,
                    letter_spacing_px, color
                )

            y_offset += line_height

        # 8. 保存图片
        output_id = str(uuid.uuid4())
        output_path = os.path.join(self.output_dir, f'{output_id}.png')
        img.save(output_path, 'PNG')

        return output_id

    def _draw_line_with_spacing(self, draw, line, font, x, y, spacing, color):
        """
        绘制带字间距的文本行

        Args:
            draw (ImageDraw): PIL ImageDraw 对象
            line (str): 要绘制的文本行
            font (ImageFont): 字体对象
            x (int): 起始 X 坐标
            y (int): 起始 Y 坐标
            spacing (float): 字间距（像素）
            color (tuple): 颜色 RGB 元组
        """
        current_x = x

        for char in line:
            draw.text((current_x, y), char, font=font, fill=color)

            # 获取字符宽度并添加间距
            bbox = font.getbbox(char)
            char_width = bbox[2] - bbox[0]
            current_x += char_width + spacing

    def _parse_color(self, color_str):
        """
        解析颜色字符串

        Args:
            color_str (str): 颜色字符串 (#RRGGBB 或 #RGB)

        Returns:
            tuple: RGB 颜色元组 (R, G, B)
        """
        color_str = color_str.lstrip('#')

        # 处理简写格式 #RGB
        if len(color_str) == 3:
            color_str = ''.join([c * 2 for c in color_str])

        try:
            return tuple(int(color_str[i:i + 2], 16) for i in (0, 2, 4))
        except ValueError:
            # 默认返回黑色
            return (0, 0, 0)

    def create_solid_background(self, color, width, height, opacity=255):
        """
        创建纯色背景图片

        Args:
            color (str): 颜色 (#RRGGBB)
            width (int): 宽度
            height (int): 高度
            opacity (int): 不透明度 (0-255)

        Returns:
            str: 生成的背景图片文件名
        """
        rgb = self._parse_color(color)
        rgba = rgb + (opacity,)

        img = Image.new('RGBA', (width, height), rgba)

        # 生成文件名
        filename = f'custom-bg-{uuid.uuid4()}.png'
        output_path = os.path.join(self.bgs_dir, filename)
        img.save(output_path, 'PNG')

        return filename
