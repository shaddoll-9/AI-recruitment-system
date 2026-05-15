"""知识库工具模块"""

# pylint: disable=broad-except
# pylint: disable=line-too-long

from typing import Optional
from langchain_core.tools import Tool

from common.knowledge_base import KnowledgeBase


class KnowledgeBaseTool:
    """知识库工具"""

    @staticmethod
    def get_company_info(company_name: str) -> str:
        """获取公司信息

        Args:
            company_name: 公司名称

        Returns:
            str: 公司详细信息
        """
        try:
            company = KnowledgeBase.get_company_info(company_name)
            if company:
                info = f"公司：{company.company_name}\n"
                info += f"地址：{company.address}\n"
                info += f"福利：{company.benefits}\n"
                info += f"备注信息：{company.remarks}\n"
                return info
            else:
                return f"未找到公司：{company_name}"
        except Exception:
            return f"未找到公司：{company_name}"

    @staticmethod
    def get_jobs_info(company_name: Optional[str] = None) -> str:
        """获取岗位信息

        Args:
            company_name: 公司名称，不提供则获取所有公司的岗位

        Returns:
            str: 岗位详细信息
        """
        try:
            if company_name:
                jobs = KnowledgeBase.get_company_jobs(company_name)
            else:
                jobs = KnowledgeBase.get_all_jobs()

            if not jobs:
                return f"未找到公司 {company_name} 的岗位信息" if company_name else "未找到任何岗位信息"

            info = ""
            for job in jobs:
                info += f"- {job.job_name}\n"
                info += f"  公司：{job.company}\n"
                info += f"  招聘人数：{job.hiring_count}\n"
                info += f"  工作地点：{job.location}\n"
                info += f"  上班时间：{job.work_hours}\n"
                info += f"  薪资：{job.salary}\n"
                info += f"  学历要求：{job.education}\n"
                info += f"  工作经验：{job.experience}\n"
                info += f"  年龄要求：{job.age_requirement}\n"
                info += f"  技能要求：{job.skills}\n"
                info += f"  加分项：{job.bonus_skills}\n"
                info += f"  岗位职责：{job.responsibilities}\n"
                info += f"  备注信息：{job.remarks}\n\n"
            return info
        except Exception:
            return f"未找到公司 {company_name} 的岗位信息" if company_name else "未找到任何岗位信息"

    @staticmethod
    def get_companies_list(*args, **kwargs) -> str: # pylint: disable=unused-argument
        """获取所有公司列表

        Args:
            *args: 位置参数，用于接收LangChain传递的参数
            **kwargs: 关键字参数，用于接收LangChain传递的参数

        Returns:
            str: 公司列表
        """
        companies = KnowledgeBase.get_all_companies()
        return "\n".join([f"- {company}" for company in companies])

    @staticmethod
    def get_tools() -> list:
        """获取工具列表

        Returns:
            list: 工具列表
        """
        return [
            Tool(
                name="get_company_info",
                func=KnowledgeBaseTool.get_company_info,
                description="获取指定公司的详细信息，包括公司名称、地址、福利和备注信息。" \
                            "当用户询问特定公司的基本信息、办公规则、福利政策等时使用。" \
                            "入参：company_name (str) 公司名称，必须提供具体的公司全称；" \
                            "出参：str 公司详细信息，包含公司名称、地址、福利和备注信息",
            ),
            Tool(
                name="get_jobs_info",
                func=KnowledgeBaseTool.get_jobs_info,
                description="获取指定公司的岗位信息，不提供公司名称则获取所有公司的岗位。" \
                            "当用户询问公司招聘岗位、薪资待遇、技能要求等信息时使用。" \
                            "入参：company_name (str, 可选) 公司名称，不提供则返回所有公司的岗位信息；" \
                            "出参：str 岗位详细信息，包含岗位名称、招聘人数、工作地点、薪资、技能要求等信息",
            ),
            Tool(
                name="get_companies_list",
                func=KnowledgeBaseTool.get_companies_list,
                description="获取所有招聘公司的列表。" \
                            "当用户询问有哪些公司在招聘，或者需要了解可选择的公司范围时使用。" \
                            "入参：无；" \
                            "出参：str 公司列表，每行一个公司名称",
            ),
        ]
