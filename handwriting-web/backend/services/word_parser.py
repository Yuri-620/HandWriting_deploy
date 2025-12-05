"""
Word 文档解析服务
"""
from docx import Document
import os


class WordParser:
    """Word 文档文本提取"""

    @staticmethod
    def extract_text(file_path):
        """
        从 Word 文档提取纯文本

        Args:
            file_path (str): Word 文件路径

        Returns:
            str: 提取的文本内容

        Raises:
            ValueError: 文件不是有效的 Word 文档
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"文件不存在: {file_path}")

        if not file_path.endswith('.docx'):
            raise ValueError("只支持 .docx 格式的 Word 文档")

        try:
            doc = Document(file_path)
            full_text = []

            for paragraph in doc.paragraphs:
                full_text.append(paragraph.text)

            return '\n'.join(full_text)

        except Exception as e:
            raise ValueError(f"解析 Word 文档失败: {str(e)}")

    @staticmethod
    def extract_with_formatting(file_path):
        """
        提取文本及格式信息（高级功能，暂未使用）

        Args:
            file_path (str): Word 文件路径

        Returns:
            list: 包含段落和格式信息的列表
        """
        doc = Document(file_path)
        formatted_text = []

        for paragraph in doc.paragraphs:
            para_info = {
                'text': paragraph.text,
                'style': paragraph.style.name,
                'runs': []
            }

            for run in paragraph.runs:
                run_info = {
                    'text': run.text,
                    'bold': run.bold,
                    'italic': run.italic,
                    'font_size': run.font.size.pt if run.font.size else None
                }
                para_info['runs'].append(run_info)

            formatted_text.append(para_info)

        return formatted_text
