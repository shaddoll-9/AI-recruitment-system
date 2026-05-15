"""后端服务主文件 - 同时启动MCP服务和Web服务"""

# pylint: disable=broad-except

import threading
from flask import Flask
from flask_cors import CORS
from dotenv import load_dotenv

# 导入MCP相关模块
from mcp.mcp_router import mcp_bp, mcp_route_init
from mcp.recruitment_mcp_agent import RecruitmentMcpAgent

# 导入Web相关模块
from web.web_router import web_bp

# 加载环境变量
load_dotenv()

# 创建MCP服务应用
mcp_app = Flask(__name__)
CORS(mcp_app)  # 允许跨域请求

# 初始化MCP路由
mcp_route_init(RecruitmentMcpAgent())

# 注册MCP蓝图
mcp_app.register_blueprint(mcp_bp)

# 创建Web服务应用
web_app = Flask(__name__)
CORS(web_app)  # 允许跨域请求

# 注册Web蓝图
web_app.register_blueprint(web_bp)


# 启动MCP服务的函数
def start_mcp_server():
    """启动MCP服务"""
    print("启动MCP服务...")
    mcp_app.run(host="0.0.0.0", port=5000, debug=True, use_reloader=False)


# 启动Web服务的函数
def start_web_server():
    """启动Web服务"""
    print("启动Web服务...")
    web_app.run(host="0.0.0.0", port=8000, debug=True, use_reloader=False)


if __name__ == "__main__":
    print("开始启动后端服务...")

    # 创建线程
    mcp_thread = threading.Thread(target=start_mcp_server)
    web_thread = threading.Thread(target=start_web_server)

    # 启动线程
    mcp_thread.start()
    web_thread.start()

    print("后端服务启动完成！")
    print("MCP服务运行在 http://localhost:5000")
    print("Web服务运行在 http://localhost:8000")

    # 等待线程结束
    mcp_thread.join()
    web_thread.join()
