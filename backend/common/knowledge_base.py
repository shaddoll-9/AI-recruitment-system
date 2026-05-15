"""知识库管理模块"""

# pylint: disable=line-too-long

from typing import List
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()


class CompanyInfo:
    """公司信息类，用于存储公司的基本信息"""

    def __init__(self, company_name: str, address: str, benefits: str, remarks: str):
        """初始化公司信息

        Args:
            company_name: 公司名称
            address: 公司地址
            benefits: 公司福利
            remarks: 备注信息
        """
        self.company_name = company_name
        self.address = address
        self.benefits = benefits
        self.remarks = remarks


class JobInfo:
    """岗位信息类，用于存储岗位的详细信息"""

    def __init__(
        self,
        company: str,
        job_name: str,
        hiring_count: str,
        location: str,
        work_hours: str,
        salary: str,
        responsibilities: str,
        education: str,
        experience: str,
        age_requirement: str,
        skills: str,
        bonus_skills: str,
        remarks: str,
    ):
        """初始化岗位信息

        Args:
            company: 招聘公司
            job_name: 岗位名称
            hiring_count: 招聘人数
            location: 工作地点
            work_hours: 上班时间
            salary: 薪资
            responsibilities: 岗位职责
            education: 学历要求
            experience: 工作经验时长要求
            age_requirement: 年龄要求
            skills: 技能要求
            bonus_skills: 加分项
            remarks: 备注信息
        """
        self.company = company
        self.job_name = job_name
        self.hiring_count = hiring_count
        self.location = location
        self.work_hours = work_hours
        self.salary = salary
        self.responsibilities = responsibilities
        self.education = education
        self.experience = experience
        self.age_requirement = age_requirement
        self.skills = skills
        self.bonus_skills = bonus_skills
        self.remarks = remarks


# 智联数科（北京）有限公司信息
zhilian_company = CompanyInfo(
    company_name="智联数科（北京）有限公司",
    address="北京市海淀区中关村软件园二期15号楼（总部）",
    benefits=(
        "1. 带薪年假（满1年5天，每增加1年增加1天，上限15天）\n"
        "2. 年终奖（1-3个月薪资）\n"
        "3. 节日福利\n"
        "4. 年度体检\n"
        "5. 员工培训补贴"
    ),
    remarks=(
        "1. 通用招聘流程：候选人投递简历→HR初筛→业务部门筛选→初试（线上/线下）→"
        "复试（技术/业务负责人）→终面（高管）→背景调查→发放offer→入职办理\n"
        "2. 简历投递有效期：岗位发布后60天\n"
        "3. 面试结果反馈：初试3个工作日内，复试/终面5个工作日内"
    ),
)

# 岗位信息
python_dev_job = JobInfo(
    company="智联数科（北京）有限公司",
    job_name="Python开发工程师（数据方向）",
    hiring_count="6人",
    location="北京总部（4人）、上海分部（2人）",
    work_hours="9:00-18:00，午休1小时（12:00-13:00），周末双休",
    salary="18k-28k/月（14薪）",
    responsibilities=(
        "1. 负责公司大数据平台的开发与维护，处理海量业务数据\n"
        "2. 参与数据建模、数据清洗、数据可视化等工作\n"
        "3. 对接业务部门需求，提供数据支撑与技术解决方案\n"
        "4. 优化数据处理流程，提升数据处理效率"
    ),
    education="本科及以上（计算机、统计学、数学相关专业）",
    experience="3年及以上Python开发经验，有数据处理/分析项目经验",
    age_requirement="无明确要求",
    skills=(
        "1. 熟练掌握Python 3.8及以上版本，至少3年Python开发经验\n"
        "2. 精通Pandas、NumPy、Spark等数据处理框架\n"
        "3. 熟悉MySQL、PostgreSQL数据库，掌握数据仓库设计理念\n"
        "4. 了解机器学习基础算法（如回归、分类、聚类）"
    ),
    bonus_skills=(
        "1. 有大数据平台开发经验（Hadoop/ClickHouse）\n"
        "2. 有金融行业数据处理项目经验\n"
        "3. 持有阿里云/腾讯云大数据相关认证"
    ),
    remarks="汇报对象：数据技术经理",
)

hrbp_job = JobInfo(
    company="智联数科（北京）有限公司",
    job_name="HRBP（业务支持方向）",
    hiring_count="3人",
    location="北京总部（2人）、广州分部（1人）",
    work_hours="9:00-18:00，午休1小时（12:00-13:00），周末双休",
    salary="10k-15k/月（13薪+绩效奖金）",
    responsibilities=(
        "1. 对接业务部门，了解业务发展需求，提供人力资源支持\n"
        "2. 负责业务部门的招聘落地、员工绩效跟进、员工关系维护\n"
        "3. 组织业务部门团建、培训等活动，提升团队凝聚力\n"
        "4. 协助制定业务部门人力资源规划，优化人员配置"
    ),
    education="本科及以上（人力资源管理、工商管理相关专业）",
    experience="2年及以上HRBP经验，优秀应届生可放宽至1年",
    age_requirement="无明确要求",
    skills=(
        "1. 2年及以上HRBP相关经验，有互联网行业经验优先\n"
        "2. 熟悉人力资源全模块，重点掌握招聘、员工关系、绩效模块\n"
        "3. 具备良好的沟通协调能力、问题解决能力，能深入业务一线\n"
        "4. 熟练使用办公软件（Excel/PPT）及HR管理系统（如北森、钉钉）"
    ),
    bonus_skills=(
        "1. 有组织架构调整、人才盘点项目经验\n"
        "2. 持有人力资源管理师二级及以上证书\n"
        "3. 有跨部门项目推动经验"
    ),
    remarks="汇报对象：HRBP负责人",
)

product_manager_job = JobInfo(
    company="智联数科（北京）有限公司",
    job_name="产品经理（ToB SaaS方向）",
    hiring_count="4人",
    location="北京总部",
    work_hours="9:00-18:00，午休1小时（12:00-13:00），周末双休",
    salary="25k-35k/月（15薪）",
    responsibilities=(
        "1. 负责HR SaaS产品的需求调研、功能设计与迭代\n"
        "2. 对接客户需求，转化为产品功能点，输出PRD与原型\n"
        "3. 协调研发、测试、销售团队，推动产品上线与落地\n"
        "4. 跟踪产品数据，分析用户反馈，优化产品体验"
    ),
    education="本科及以上（计算机、产品设计、市场营销相关专业）",
    experience="3年及以上ToB产品经理经验",
    age_requirement="无明确要求",
    skills=(
        "1. 3年及以上ToB SaaS产品经理经验，有招聘/HR SaaS产品经验优先\n"
        "2. 精通产品需求分析、PRD撰写、原型设计（Axure/Figma）\n"
        "3. 熟悉产品全生命周期管理，能独立推动产品从0到1落地\n"
        "4. 具备良好的逻辑思维、沟通表达能力，能对接客户与研发团队"
    ),
    bonus_skills=(
        "1. 有大客户需求对接经验\n"
        "2. 了解低代码平台开发逻辑\n"
        "3. 有数据分析能力，能通过数据优化产品功能"
    ),
    remarks="汇报对象：产品总监",
)


# 星途智能科技（深圳）有限公司信息
xingtu_company = CompanyInfo(
    company_name="星途智能科技（深圳）有限公司",
    address="深圳市南山区科技园南区10号楼（总部）",
    benefits=(
        "1. 入职即享带薪年假（入职即有3天，满1年7天，每增加1年增加2天，上限20天）\n"
        "2. 季度绩效奖金\n"
        "3. 年度调薪\n"
        "4. 免费下午茶\n"
        "5. 健身房补贴\n"
        "6. 子女教育补贴"
    ),
    remarks=(
        "1. 通用招聘流程：候选人投递简历→AI简历初筛（自动评分）→HR人工复核（筛选高分简历）→"
        "AI模拟面试（结构化问答）→业务部门复试→终面（技术总监/HRD）→发放offer→背景调查→入职办理\n"
        "2. 简历投递有效期：岗位发布后90天\n"
        "3. 面试结果反馈：AI面试1个工作日内，复试/终面2个工作日内"
    ),
)

# 星途智能科技岗位信息
java_dev_job = JobInfo(
    company="星途智能科技（深圳）有限公司",
    job_name="Java开发工程师（微服务方向）",
    hiring_count="8人",
    location="深圳总部（6人）、成都分部（2人）",
    work_hours="弹性打卡（9:00-10:00到岗，18:00-19:00离岗），核心工作时段10:00-18:00，周末双休",
    salary="20k-30k/月（15薪）",
    responsibilities=(
        "1. 负责公司智能风控系统的微服务架构设计与开发\n"
        "2. 参与需求评审、技术方案设计，解决系统性能瓶颈\n"
        "3. 对接前端团队完成接口联调，保障系统稳定运行\n"
        "4. 编写技术文档，主导团队技术攻坚与分享"
    ),
    education="本科及以上（计算机、软件工程相关专业）",
    experience="4年及以上Java开发经验，有完整微服务项目落地经验",
    age_requirement="无明确要求",
    skills=(
        "1. 熟练掌握Java 8及以上版本，至少4年Java后端开发经验\n"
        "2. 精通Spring Boot/Spring Cloud微服务框架，有分布式系统开发经验\n"
        "3. 熟悉MySQL、MongoDB数据库，掌握分库分表、索引优化技巧\n"
        "4. 熟练使用Redis、Kafka等中间件，了解其底层原理"
    ),
    bonus_skills=(
        "1. 有高并发、高可用系统设计与优化经验\n"
        "2. 熟悉容器化（Docker）、编排工具（K8s）及CI/CD流程\n"
        "3. 有金融/电商行业微服务项目经验"
    ),
    remarks="汇报对象：后端技术经理",
)

recruitment_specialist_job = JobInfo(
    company="星途智能科技（深圳）有限公司",
    job_name="招聘专员（校招方向）",
    hiring_count="4人",
    location="深圳总部（2人）、杭州分部（2人）",
    work_hours="弹性打卡（9:00-10:00到岗，18:00-19:00离岗），核心工作时段10:00-18:00，周末双休",
    salary="8k-12k/月（13薪+校招专项奖金）",
    responsibilities=(
        "1. 负责全国高校校招计划落地，包括宣讲会筹备、简历筛选、面试组织\n"
        "2. 维护高校合作关系，拓展校招渠道\n"
        "3. 跟进校招候选人面试流程，及时反馈结果\n"
        "4. 统计校招数据，优化校招流程，提升校招效率"
    ),
    education="本科及以上（人力资源、教育学、管理学相关专业优先）",
    experience="1年及以上招聘经验，应届生优秀者可放宽",
    age_requirement="无明确要求",
    skills=(
        "1. 1年及以上招聘相关经验，有校招经验优先\n"
        "2. 熟悉校招全流程（宣讲会组织、简历筛选、笔试面试安排）\n"
        "3. 具备良好的沟通表达能力、抗压能力，擅长学生群体沟通\n"
        "4. 熟练使用Excel、招聘管理系统（如智联招聘、BOSS直聘）"
    ),
    bonus_skills=(
        "1. 有理工科专业背景或技术岗校招经验\n"
        "2. 持有人力资源相关证书（三级及以上）\n"
        "3. 有高校校企合作资源"
    ),
    remarks="汇报对象：招聘主管",
)

frontend_dev_job = JobInfo(
    company="星途智能科技（深圳）有限公司",
    job_name="前端开发工程师（大模型交互方向）",
    hiring_count="3人",
    location="深圳总部",
    work_hours="弹性打卡（9:00-10:00到岗，18:00-19:00离岗），核心工作时段10:00-18:00，周末双休",
    salary="18k-28k/月（14薪）",
    responsibilities=(
        "1. 负责公司大模型智能交互平台的前端开发与迭代\n"
        "2. 优化前端页面性能，提升用户交互体验\n"
        "3. 配合产品经理完成需求落地，参与交互方案设计\n"
        "4. 与后端、算法团队协作，保障功能稳定上线"
    ),
    education="本科及以上（计算机、设计相关专业优先）",
    experience="3年及以上前端开发经验，有交互类产品开发经验",
    age_requirement="无明确要求",
    skills=(
        "1. 熟练掌握Vue3、React框架，至少3年前端开发经验\n"
        "2. 精通HTML5、CSS3、JavaScript/TypeScript，熟悉前端工程化（Webpack/Vite）\n"
        "3. 熟悉大模型交互界面开发（如对话流、可视化交互）\n"
        "4. 掌握跨端开发技术（UniApp/小程序）优先"
    ),
    bonus_skills=(
        "1. 有AIGC相关产品前端开发经验\n"
        "2. 熟悉Three.js等3D可视化技术\n"
        "3. 了解后端接口开发（Node.js），能独立完成前后端联调"
    ),
    remarks="汇报对象：前端技术负责人",
)


# 构建公司信息和岗位信息的映射
total_company_jobs = {
    "智联数科（北京）有限公司": {
        "company_info": zhilian_company,
        "jobs": [python_dev_job, hrbp_job, product_manager_job],
    },
    "星途智能科技（深圳）有限公司": {
        "company_info": xingtu_company,
        "jobs": [java_dev_job, recruitment_specialist_job, frontend_dev_job],
    },
}


class KnowledgeBase:
    """招聘知识库管理类"""

    @staticmethod
    def get_company_info(company_name: str) -> CompanyInfo | None:
        """根据公司名称获取公司信息

        Args:
            company_name: 公司名称

        Returns:
            CompanyInfo对象或None
        """
        if company_name in total_company_jobs:
            return total_company_jobs[company_name]["company_info"]
        return None

    @staticmethod
    def get_company_jobs(company_name: str) -> List[JobInfo] | None:
        """根据公司名称获取所有岗位信息

        Args:
            company_name: 公司名称

        Returns:
            JobInfo列表或None
        """
        if company_name in total_company_jobs:
            return total_company_jobs[company_name]["jobs"]
        return None

    @staticmethod
    def get_all_companies() -> List[str]:
        """获取所有公司列表

        Returns:
            公司名称列表
        """
        return list(total_company_jobs.keys())

    @staticmethod
    def get_all_jobs() -> List[JobInfo]:
        """获取所有公司的岗位信息

        Returns:
            JobInfo列表
        """
        all_jobs = []
        for company_data in total_company_jobs.values():
            all_jobs.extend(company_data["jobs"])
        return all_jobs

    @staticmethod
    def generate_job_description(job: JobInfo) -> str:
        """根据岗位信息生成一份可以阅读的文本

        Args:
            job: 岗位信息对象

        Returns:
            格式化的岗位描述文本
        """
        description = f"【{job.company}】{job.job_name}\n"
        description += "=" * 80 + "\n"
        description += f"招聘人数：{job.hiring_count}\n"
        description += f"工作地点：{job.location}\n"
        description += f"上班时间：{job.work_hours}\n"
        description += f"薪资待遇：{job.salary}\n"
        description += f"学历要求：{job.education}\n"
        description += f"工作经验：{job.experience}\n"
        description += f"年龄要求：{job.age_requirement}\n"
        description += "\n"
        description += "岗位职责：\n"
        description += f"{job.responsibilities}\n"
        description += "\n"
        description += "技能要求：\n"
        description += f"{job.skills}\n"
        description += "\n"
        description += "加分项：\n"
        description += f"{job.bonus_skills}\n"
        description += "\n"
        description += "备注信息：\n"
        description += f"{job.remarks}\n"
        description += "=" * 80
        return description

    @staticmethod
    def generate_company_description(company: CompanyInfo) -> str:
        """根据公司信息生成一份可以阅读的文本

        Args:
            company: 公司信息对象

        Returns:
            格式化的公司描述文本
        """
        description = f"【公司信息】{company.company_name}\n"
        description += "=" * 80 + "\n"
        description += f"公司地址：{company.address}\n"
        description += "\n"
        description += "公司福利：\n"
        description += f"{company.benefits}\n"
        description += "\n"
        description += "备注信息：\n"
        description += f"{company.remarks}\n"
        description += "=" * 80
        return description


def main():
    """主函数，用于打印所有公司信息和岗位信息"""
    print("=" * 100)
    print("招聘知识库信息")
    print("=" * 100)

    # 获取所有公司
    companies = KnowledgeBase.get_all_companies()

    for company_name in companies:
        # 打印公司信息
        print(f"\n\n【{company_name}】")
        print("-" * 80)

        # 获取公司信息并打印
        company_info = KnowledgeBase.get_company_info(company_name)
        if company_info:
            company_description = KnowledgeBase.generate_company_description(
                company_info
            )
            print(company_description)

        # 打印岗位信息
        print(f"\n\n【{company_name} - 招聘岗位】")
        print("-" * 80)

        # 获取公司岗位并打印
        jobs = KnowledgeBase.get_company_jobs(company_name)
        if jobs:
            for job in jobs:
                job_description = KnowledgeBase.generate_job_description(job)
                print(f"\n\n{job_description}\n\n")
        else:
            print("该公司暂无招聘岗位")

    print("=" * 100)
    print("招聘知识库信息打印完成")
    print("=" * 100)


if __name__ == "__main__":
    main()
