"""Web 接口路由管理"""

# pylint: disable=broad-except
# pylint: disable=line-too-long

import traceback
import asyncio
import requests
from flask import Blueprint, request, jsonify, Response
from common.knowledge_base import KnowledgeBase, CompanyInfo, JobInfo
from agent.recruitment_agent import RecruitmentAgent

# 创建蓝图
web_bp = Blueprint("web", __name__, url_prefix="/api/v1")

# 初始化单个Agent实例
agent = RecruitmentAgent()


@web_bp.route("/recruit/qa", methods=["POST"])
def recruit_qa():
    """招聘问答接口"""
    try:
        # 解析请求数据
        try:
            request_data = request.get_json()
            user_id = request_data.get("user_id", "default")
            session_id = request_data.get("session_id", "default")
            # 拼接用户id和会话id，确保session_id的唯一性
            unique_session_id = f"{user_id}_{session_id}"
            question = request_data.get("data", {}).get("question", "")
        except Exception:
            traceback.print_exc()
            return jsonify({"status": "error", "message": "参数错误"})

        # 验证参数
        if not question:
            return jsonify({"status": "error", "message": "问题不能为空"})

        # 调用AI助手获取回复
        try:
            answer = asyncio.run(agent.chat(question, session_id=unique_session_id))
        except Exception:
            traceback.print_exc()
            return jsonify({"status": "error", "message": "调用AI助手失败"})

        # 确保返回有效的消息
        if not answer:
            answer = "AI response is empty"

        # 返回响应
        return jsonify(
            {"status": "success", "message": "success", "data": {"answer": answer}}
        )
    except Exception:
        traceback.print_exc()
        return jsonify({"status": "error", "message": "服务异常"})


@web_bp.route("/recruit/qa/stream", methods=["POST"])
def recruit_qa_stream():
    """招聘问答接口（流式输出）"""
    try:
        # 解析请求数据
        try:
            request_data = request.get_json()
            user_id = request_data.get("user_id", "default")
            session_id = request_data.get("session_id", "default")
            # 拼接用户id和会话id，确保session_id的唯一性
            unique_session_id = f"{user_id}_{session_id}"
            question = request_data.get("data", {}).get("question", "")
        except Exception:
            traceback.print_exc()
            return jsonify({"status": "error", "message": "参数错误"})

        # 验证参数
        if not question:
            return jsonify({"status": "error", "message": "问题不能为空"})

        # 流式输出响应
        def generate():
            try:
                # 调用AI助手获取回复（流式输出）
                answer = asyncio.run(
                    agent.chat_stream(question, session_id=unique_session_id)
                )
                # 逐字发送响应
                for char in answer:
                    yield f"data: {char}\n\n"
                # 发送结束标记
                yield "data: [DONE]\n\n"
            except Exception:
                traceback.print_exc()
                yield "data: 抱歉，服务异常\n\n"

        # 设置响应头
        return Response(generate(), mimetype="text/event-stream")
    except Exception:
        traceback.print_exc()
        return jsonify({"status": "error", "message": "服务异常"})

@web_bp.route("/recruit/clear", methods=["POST"])
def recruit_clear():
    """清空对话历史接口"""
    try:
        # 解析请求数据
        try:
            request_data = request.get_json()
            user_id = request_data.get("user_id", "default")
            session_id = request_data.get("session_id", "default")
            # 拼接用户id和会话id，确保session_id的唯一性
            unique_session_id = f"{user_id}_{session_id}"
        except Exception:
            traceback.print_exc()
            return jsonify({"status": "error", "message": "参数错误"})

        # 清空历史
        try:
            asyncio.run(agent.clear_history(session_id=unique_session_id))
            return jsonify(
                {
                    "status": "success",
                    "message": "success",
                    "data": {"message": "对话历史已清空"},
                }
            )
        except Exception:
            traceback.print_exc()
            return jsonify({"status": "error", "message": "清空对话历史出错"})
    except Exception:

        traceback.print_exc()
        return jsonify({"status": "error", "message": "服务异常"})


@web_bp.route("/ocr/extract", methods=["POST"])
def ocr_extract():
    """OCR 文本提取接口 - 代理到 MCP 服务"""
    try:
        # 获取上传的文件
        if "file" not in request.files:
            return jsonify({"success": False, "error": "No file uploaded"}), 400

        file = request.files["file"]

        # 转发请求到 MCP 服务
        mcp_url = "http://localhost:5000/api/v1/ocr/extract"
        files = {"file": (file.filename, file.stream, file.mimetype)}

        response = requests.post(mcp_url, files=files)
        return jsonify(response.json()), response.status_code
    except Exception as e:
        traceback.print_exc()
        return jsonify({"success": False, "error": str(e)}), 500


@web_bp.route("/match/resume-job", methods=["POST"])
def match_resume_job():
    """简历匹配接口 - 代理到 MCP 服务"""
    try:
        data = request.get_json()
        if not data:
            return (
                jsonify({"error_code": 1, "match_reason": "Invalid request data"}),
                400,
            )

        # 转发请求到 MCP 服务
        mcp_url = "http://localhost:5000/api/v1/match/resume-job"
        headers = {"Content-Type": "application/json"}

        response = requests.post(mcp_url, json=data, headers=headers)
        return jsonify(response.json()), response.status_code
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error_code": 1, "match_reason": str(e)}), 500

@web_bp.route("/kb/company/info", methods=["POST"])
def kb_company_info():
    """获取公司信息接口（新）"""
    try:
        # 解析请求数据
        try:
            request_data = request.get_json()
            company_name = request_data.get("data", {}).get("company_name", "")
        except Exception:
            traceback.print_exc()
            return jsonify({"status": "error", "message": "参数错误"})

        # 验证参数
        if not company_name:
            return jsonify({"status": "error", "message": "公司名称不能为空"})

        # 获取公司信息
        try:
            company_info = KnowledgeBase.get_company_info(company_name)
            if company_info:
                return jsonify(
                    {
                        "status": "success",
                        "message": "success",
                        "data": {
                            "company_name": company_info.company_name,
                            "address": company_info.address,
                            "benefits": company_info.benefits,
                            "remarks": company_info.remarks,
                        },
                    }
                )
            else:
                return jsonify({"status": "error", "message": "公司不存在"})
        except Exception:
            traceback.print_exc()
            return jsonify({"status": "error", "message": "获取公司信息失败"})
    except Exception:
        traceback.print_exc()
        return jsonify({"status": "error", "message": "服务异常"})


@web_bp.route("/kb/company/jobs", methods=["POST"])
def kb_company_jobs():
    """获取公司岗位信息接口（新）"""
    try:
        # 解析请求数据
        try:
            request_data = request.get_json()
            company_name = request_data.get("data", {}).get("company_name", "")
        except Exception:
            traceback.print_exc()
            return jsonify({"status": "error", "message": "参数错误"})

        # 验证参数
        if not company_name:
            return jsonify({"status": "error", "message": "公司名称不能为空"})

        # 获取公司岗位信息
        try:
            jobs = KnowledgeBase.get_company_jobs(company_name)
            if jobs:
                jobs_data = []
                for job in jobs:
                    jobs_data.append(
                        {
                            "company": job.company,
                            "job_name": job.job_name,
                            "hiring_count": job.hiring_count,
                            "location": job.location,
                            "work_hours": job.work_hours,
                            "salary": job.salary,
                            "responsibilities": job.responsibilities,
                            "education": job.education,
                            "experience": job.experience,
                            "age_requirement": job.age_requirement,
                            "skills": job.skills,
                            "bonus_skills": job.bonus_skills,
                            "remarks": job.remarks,
                        }
                    )
                return jsonify(
                    {
                        "status": "success",
                        "message": "success",
                        "data": {"jobs": jobs_data},
                    }
                )
            else:
                return jsonify({"status": "error", "message": "公司不存在或无岗位信息"})
        except Exception:
            traceback.print_exc()
            return jsonify({"status": "error", "message": "获取公司岗位信息失败"})
    except Exception:
        traceback.print_exc()
        return jsonify({"status": "error", "message": "服务异常"})


@web_bp.route("/kb/companies/list", methods=["POST"])
def kb_companies_list():
    """获取所有公司列表接口（新）"""
    try:
        # 获取所有公司列表
        try:
            companies = KnowledgeBase.get_all_companies()
            return jsonify(
                {
                    "status": "success",
                    "message": "success",
                    "data": {"companies": companies},
                }
            )
        except Exception:
            traceback.print_exc()
            return jsonify({"status": "error", "message": "获取公司列表失败"})
    except Exception:
        traceback.print_exc()
        return jsonify({"status": "error", "message": "服务异常"})


@web_bp.route("/kb/jobs/list", methods=["POST"])
def kb_jobs_list():
    """获取所有岗位信息接口（新）"""
    try:
        # 获取所有岗位信息
        try:
            all_jobs = KnowledgeBase.get_all_jobs()
            jobs_data = []
            for job in all_jobs:
                jobs_data.append(
                    {
                        "company": job.company,
                        "job_name": job.job_name,
                        "hiring_count": job.hiring_count,
                        "location": job.location,
                        "work_hours": job.work_hours,
                        "salary": job.salary,
                        "responsibilities": job.responsibilities,
                        "education": job.education,
                        "experience": job.experience,
                        "age_requirement": job.age_requirement,
                        "skills": job.skills,
                        "bonus_skills": job.bonus_skills,
                        "remarks": job.remarks,
                    }
                )
            return jsonify(
                {"status": "success", "message": "success", "data": {"jobs": jobs_data}}
            )
        except Exception:
            traceback.print_exc()
            return jsonify({"status": "error", "message": "获取岗位信息失败"})
    except Exception:
        traceback.print_exc()
        return jsonify({"status": "error", "message": "服务异常"})


@web_bp.route("/kb/job/description", methods=["POST"])
def kb_job_description():
    """生成岗位描述文本接口（新）"""
    try:
        # 解析请求数据
        try:
            request_data = request.get_json()
            job_data = request_data.get("data", {})
        except Exception:
            traceback.print_exc()
            return jsonify({"status": "error", "message": "参数错误"})

        # 验证参数
        if not job_data:
            return jsonify({"status": "error", "message": "岗位信息不能为空"})

        # 创建JobInfo对象
        try:
            job = JobInfo(
                company=job_data.get("company", ""),
                job_name=job_data.get("job_name", ""),
                hiring_count=job_data.get("hiring_count", ""),
                location=job_data.get("location", ""),
                work_hours=job_data.get("work_hours", ""),
                salary=job_data.get("salary", ""),
                responsibilities=job_data.get("responsibilities", ""),
                education=job_data.get("education", ""),
                experience=job_data.get("experience", ""),
                age_requirement=job_data.get("age_requirement", ""),
                skills=job_data.get("skills", ""),
                bonus_skills=job_data.get("bonus_skills", ""),
                remarks=job_data.get("remarks", ""),
            )
            # 生成岗位描述
            description = KnowledgeBase.generate_job_description(job)
            return jsonify(
                {
                    "status": "success",
                    "message": "success",
                    "data": {"description": description},
                }
            )
        except Exception:
            traceback.print_exc()
            return jsonify({"status": "error", "message": "生成岗位描述失败"})
    except Exception:
        traceback.print_exc()
        return jsonify({"status": "error", "message": "服务异常"})


@web_bp.route("/kb/company/description", methods=["POST"])
def kb_company_description():
    """生成公司描述文本接口（新）"""
    try:
        # 解析请求数据
        try:
            request_data = request.get_json()
            company_data = request_data.get("data", {})
        except Exception:
            traceback.print_exc()
            return jsonify({"status": "error", "message": "参数错误"})

        # 验证参数
        if not company_data:
            return jsonify({"status": "error", "message": "公司信息不能为空"})

        # 创建CompanyInfo对象
        try:
            company = CompanyInfo(
                company_name=company_data.get("company_name", ""),
                address=company_data.get("address", ""),
                benefits=company_data.get("benefits", ""),
                remarks=company_data.get("remarks", ""),
            )
            # 生成公司描述
            description = KnowledgeBase.generate_company_description(company)
            return jsonify(
                {
                    "status": "success",
                    "message": "success",
                    "data": {"description": description},
                }
            )
        except Exception:
            traceback.print_exc()
            return jsonify({"status": "error", "message": "生成公司描述失败"})
    except Exception:
        traceback.print_exc()
        return jsonify({"status": "error", "message": "服务异常"})
