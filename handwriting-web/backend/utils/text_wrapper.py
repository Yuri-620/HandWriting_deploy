"""
文本自动换行工具
"""
from PIL import ImageFont


class TextWrapper:
    """处理文本自动换行"""

    @staticmethod
    def wrap_text(text, font, max_width):
        """
        根据最大宽度自动换行文本

        Args:
            text (str): 要换行的文本
            font (ImageFont): PIL 字体对象
            max_width (int): 最大行宽（像素）

        Returns:
            list: 换行后的文本行列表
        """
        lines = []

        # 按原始换行符分割段落
        paragraphs = text.split('\n')

        for paragraph in paragraphs:
            if not paragraph.strip():
                lines.append('')
                continue

            # 处理中文和英文混合文本
            # 对于中文，按字符换行；对于英文，按单词换行
            current_line = ''

            for char in paragraph:
                test_line = current_line + char
                bbox = font.getbbox(test_line)
                line_width = bbox[2] - bbox[0]

                if line_width <= max_width:
                    current_line += char
                else:
                    if current_line:
                        lines.append(current_line)
                    current_line = char

            if current_line:
                lines.append(current_line)

        return lines
