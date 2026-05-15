"""OCR 工具，用于从文件中提取文本"""

# pylint: disable=broad-except
# pylint: disable=line-too-long

import asyncio
from enum import Enum
from pathlib import Path

import aiofiles
from docx import Document  # 添加Word文档处理库
from PyPDF2 import PdfReader
from rapidocr_onnxruntime import RapidOCR

class ErrorCode(Enum):
    """OCR解析错误码"""
    SUCCESS = 0
    FILE_NOT_FOUND = 1
    NO_TEXT_EXTRACTED = 2
    SAVE_FAILED = 3
    UNSUPPORTED_FORMAT = 4

# 全局只初始化一次 OCR，性能更好
ocr: RapidOCR = RapidOCR()

async def extract_file_text(file_path: str | Path, output_path: str | Path | None = None) -> tuple[bool, ErrorCode]:
    """
    异步提取文件文本，支持 PDF、图片和Word文档。
    :param file_path: 输入文件路径
    :param output_path: 输出文件路径（可选）
    :return: (成功标志, 错误码)
    """
    file_path = Path(file_path).resolve()
    loop: asyncio.AbstractEventLoop = asyncio.get_event_loop()

    if not file_path.exists():
        return False, ErrorCode.FILE_NOT_FOUND

    # 检查文件格式，添加对docx的支持
    supported_formats = [".pdf", ".png", ".jpg", ".jpeg", ".docx"]
    if file_path.suffix.lower() not in supported_formats:
        return False, ErrorCode.UNSUPPORTED_FORMAT

    full_text: str = ""

    # 处理 PDF 文件：先尝试文本提取，失败则用 OCR
    if file_path.suffix.lower() == ".pdf":
        try:
            reader: PdfReader = await loop.run_in_executor(None, PdfReader, file_path)
            pages_text: list[str] = await loop.run_in_executor(None, lambda: [page.extract_text() or "" for page in reader.pages])
            full_text = "\n".join(pages_text).strip()
        except Exception:
            full_text = ""

        if not full_text:
            try:
                result, _ = await loop.run_in_executor(None, ocr, str(file_path))
                if result:
                    full_text = "\n".join([line[1] for line in result if len(line) >= 2])
            except Exception:
                pass

    # 处理 Word 文件（.docx格式）
    elif file_path.suffix.lower() == ".docx":
        try:
            doc = await loop.run_in_executor(None, Document, str(file_path))
            full_text = "\n".join([paragraph.text for paragraph in doc.paragraphs]).strip()
        except Exception:
            pass

    # 处理图片文件：直接用 OCR
    elif file_path.suffix.lower() in [".png", ".jpg", ".jpeg"]:
        try:
            result, _ = await loop.run_in_executor(None, ocr, str(file_path))
            if result:
                full_text = "\n".join([line[1] for line in result if len(line) >= 2])
        except Exception:
            pass

    # 清理文本：移除不可打印字符
    full_text = ''.join(c for c in full_text if c.isprintable() or c in '\n\t')

    if not full_text.strip():
        return False, ErrorCode.NO_TEXT_EXTRACTED

    # 保存结果到文件
    txt_output: Path = Path(output_path).resolve() if output_path else file_path.parent / f"{file_path.stem}_提取结果.txt"
    try:
        async with aiofiles.open(txt_output, "w", encoding="utf-8") as f:
            await f.write(full_text)
        return True, ErrorCode.SUCCESS
    except Exception:
        return False, ErrorCode.SAVE_FAILED
