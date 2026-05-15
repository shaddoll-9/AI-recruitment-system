"""MCP 接口规范封装"""

# pylint: disable=line-too-long

import uuid
from enum import Enum
from typing import Dict, Any, Optional
from pydantic import BaseModel

# 状态码定义
class MCPStatus(Enum):
    """MCP 状态码定义"""
    SUCCESS = 200
    PARAM_ERROR = 400
    UNAUTHORIZED = 401
    NOT_FOUND = 404
    SERVER_ERROR = 500

# 统一请求模型
class MCPRequest(BaseModel):
    """MCP 统一请求模型"""
    user_id: str
    session_id: str
    data: Dict[str, Any]


# 统一响应模型
class MCPResponse(BaseModel):
    """MCP 统一响应模型"""
    code: int
    msg: str
    request_id: str
    data: Optional[Dict[str, Any]] = None


def create_response(status: MCPStatus, msg: str, data: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """创建统一响应

    Args:
        status: 状态码枚举
        msg: 提示信息
        data: 业务数据
        
    Returns:
        统一响应字典
    """
    return {
        "code": status.value,
        "msg": msg,
        "request_id": str(uuid.uuid4()),
        "data": data
    }
