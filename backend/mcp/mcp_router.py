"""MCP 接口路由管理"""

# pylint: disable=broad-except

import asyncio
import tempfile
from pathlib import Path
from flask import Blueprint, request, jsonify
from mcp.mcp_agent_manager import mcp_agent_manager
from mcp.recruitment_mcp_agent import RecruitmentMcpAgent
from common.ocr import extract_file_text

# 创建蓝图
mcp_bp = Blueprint("mcp", __name__, url_prefix="/api/v1")

def mcp_route_init(agent: RecruitmentMcpAgent | None = None):
    """初始化 MCP 路由，包括初始化 Agent 实例
    
    Args:
        agent: 可选的 Agent 实例，如果提供则使用该实例
    """
    mcp_agent_manager.init_recruitment_mcp_agent(agent)


def get_recruitment_mcp_agent() -> RecruitmentMcpAgent:
    """获取 Agent 实例"""
    return mcp_agent_manager.get_recruitment_mcp_agent()

@mcp_bp.route("/ocr/extract", methods=["POST"])
def ocr_extract():
    """
    OCR 文本提取接口
    支持 PDF、PNG、JPG、JPEG 文件
    """
    try:
        # 检查是否有文件上传
        if "file" not in request.files:
            return jsonify({
                "success": False,
                "error": "No file uploaded"
            }), 400
        
        file = request.files["file"]
        if file.filename == "":
            return jsonify({
                "success": False,
                "error": "No file selected"
            }), 400
        
        # 保存临时文件
        filename = file.filename or "temp"
        suffix = Path(filename).suffix
        with tempfile.NamedTemporaryFile(suffix=suffix, delete=False) as temp_file:
            temp_file.write(file.read())
            temp_file_path = temp_file.name
        
        try:
            # 调用 OCR 提取文本
            success, error_code = asyncio.run(extract_file_text(temp_file_path))
            
            if success:
                # 读取提取结果
                output_path = Path(temp_file_path).parent / f"{Path(temp_file_path).stem}_提取结果.txt"
                with open(output_path, "r", encoding="utf-8") as f:
                    extracted_text = f.read()
                
                return jsonify({
                    "success": True,
                    "text": extracted_text
                })
            else:
                return jsonify({
                    "success": False,
                    "error": error_code.name
                }), 400
        finally:
            # 清理临时文件
            import os
            if os.path.exists(temp_file_path):
                os.unlink(temp_file_path)
            output_path = Path(temp_file_path).parent / f"{Path(temp_file_path).stem}_提取结果.txt"
            if os.path.exists(output_path):
                os.unlink(output_path)
    
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

@mcp_bp.route("/match/resume-job", methods=["POST"])
def match_resume_job():
    """
    计算简历与招聘要求的匹配度接口
    """
    try:
        data = request.json
        if not data or "resume_text" not in data or "job_text" not in data:
            return jsonify({
                "error_code": 1,
                "match_score": 0,
                "match_reason": "缺少必要参数"
            }), 400
        
        resume_text = data["resume_text"]
        job_text = data["job_text"]
        
        # 调用异步函数计算匹配度
        result = asyncio.run(get_recruitment_mcp_agent().match_resume_with_job(resume_text, job_text))
        
        # 解析结果
        import json
        result_data = json.loads(result)
        
        return jsonify(result_data)
    
    except Exception as e:
        return jsonify({
            "error_code": -1,
            "match_score": 0,
            "match_reason": f"匹配过程中发生错误: {str(e)}"
        }), 500

@mcp_bp.route("/embedding/text", methods=["POST"])
def embedding_text():
    """
    文本转 Embedding 向量接口
    """
    try:
        data = request.json
        if not data or "text" not in data:
            return jsonify({
                "success": False,
                "error": "Missing text parameter"
            }), 400
        
        text = data["text"]
        embedding = get_recruitment_mcp_agent().text_to_embedding(text)
        
        return jsonify({
            "success": True,
            "embedding": embedding,
            "dimension": len(embedding)
        })
    
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


@mcp_bp.route("/embedding/documents", methods=["POST"])
def embedding_documents():
    """
    批量文本转 Embedding 向量接口
    """
    try:
        data = request.json
        if not data or "texts" not in data:
            return jsonify({
                "success": False,
                "error": "Missing texts parameter"
            }), 400
        
        texts = data["texts"]
        if not isinstance(texts, list):
            return jsonify({
                "success": False,
                "error": "Texts must be a list"
            }), 400
        
        embeddings = get_recruitment_mcp_agent().texts_to_embeddings(texts)
        
        return jsonify({
            "success": True,
            "embeddings": embeddings,
            "count": len(embeddings),
            "dimension": len(embeddings[0]) if embeddings else 0
        })
    
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


@mcp_bp.route("/document/chunk", methods=["POST"])
def chunk_document():
    """
    文档分段接口
    """
    try:
        data = request.json
        if not data or "text" not in data:
            return jsonify({
                "success": False,
                "error": "Missing text parameter"
            }), 400
        
        text = data["text"]
        chunk_size = data.get("chunk_size", 1000)
        chunk_overlap = data.get("chunk_overlap", 100)
        
        chunks = get_recruitment_mcp_agent().chunk_document(text, chunk_size, chunk_overlap)
        
        return jsonify({
            "success": True,
            "chunks": chunks,
            "count": len(chunks)
        })
    
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500
