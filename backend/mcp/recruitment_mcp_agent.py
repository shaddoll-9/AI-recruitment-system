"""招聘助手MCP Agent模块"""

# pylint: disable=broad-except
# pylint: disable=line-too-long

import traceback
import json

from pathlib import Path
from langchain_openai import ChatOpenAI
from langchain_openai import OpenAIEmbeddings
from langchain_core.prompts import PromptTemplate

from ai.config import config


class RecruitmentMcpAgent:
    """招聘助手MCP Agent"""

    def __init__(self):
        """初始化Agent"""
        # 检查配置参数
        if not config.LLM:
            raise ValueError("LLM model is not configured")
        if not config.LLM_BASE_URL:
            raise ValueError("LLM base URL is not configured")
        if not config.LLM_API_KEY:
            raise ValueError("LLM API key is not configured")
        if not config.EMBEDDING_MODEL:
            raise ValueError("Embedding model is not configured")
        if not config.EMBEDDING_BASE_URL:
            raise ValueError("Embedding base URL is not configured")
        if not config.EMBEDDING_API_KEY:
            raise ValueError("Embedding API key is not configured")

        try:
            # 语言模型
            self.model = ChatOpenAI(
                model=config.LLM,
                temperature=0,
                top_p=0.1,
                api_key=config.LLM_API_KEY,
                base_url=config.LLM_BASE_URL,
            )
            # embeddings模型
            self.embeddings = OpenAIEmbeddings(
                model=config.EMBEDDING_MODEL,
                api_key=config.EMBEDDING_API_KEY,
                base_url=config.EMBEDDING_BASE_URL,
            )
        except Exception:
            traceback.print_exc()
            raise

        # Resume2Json Prompt
        self.resume2json_prompt: PromptTemplate = PromptTemplate(
            input_variables=["resume_text"],
            template="""
将简历：
============================
============================
{resume_text}
============================
============================
转换为JSON格式的简历信息。

你的默认回复如下：
{{
    "error_code": -1,
    "name": "unknown",
    "gender": "unknown",
    "age": "unknown",
    "contact": "unknown",
    "education": "unknown",
    "identity": "unknown",
    "work_experience": "unknown",
    "expected_position": "unknown",
    "expected_salary_range": "unknown",
    "expected_work_location": "unknown",
    "arrival_date": "unknown",
    "self_intro": "none",
    "skills": "none",
    "projects": "none",
    "certificates": "none",
    "other_advantages": "none",
    "other_remarks": "none"
}}

你需要根据该简历文本，分析相关信息并完善上述JSON格式，提取的信息尽量完整。
如若未在简历中提取到相应信息，则保持对应项的默认值，不要编造任何信息。

转换后的JSON格式如下:
{{
    "error_code": 错误码-整形（0：成功；1：错误，非简历文本；-1：其他错误）,
    "name": 姓名-字符串,
    "gender": 性别-字符串,
    "age": 年龄-整形,
    "contact": 联系方式-字符串,
    "education": 学历-字符串,
    "identity": 身份类型-字符串（如：实习生、应届生、社招人员等）,
    "work_experience": 工作经验时长-字符串,
    "expected_position": 期望岗位-字符串,
    "expected_salary_range": 期望薪资-字符串,
    "expected_work_location": 期望工作地点-字符串,
    "arrival_date": 到岗日期-字符串,
    "self_intro": 自我介绍-字符串,
    "skills": 技能-键值对，键为1、2等，值为技能描述字符串，如：{{"1": "技能描述1", "2": "技能描述2"}}
    "projects": 项目经历-键值对，键为1、2等，值为项目描述字符串，如：{{"1": "项目描述1", "2": "项目描述2"}}
    "certificates": 证书-键值对，键为1、2等，值为证书名称字符串，如：{{"1": "证书名称1", "2": "证书名称2"}}
    "other_advantages": 其他优势-键值对，键为1、2等，值为优势描述字符串，如：{{"1": "优势描述1", "2": "优势描述2"}}
    "other_remarks": 其他备注信息(用户的备注信息，比如不接受加班等等)-键值对，键为1、2等，值为备注描述字符串，如：{{"1": "备注描述1", "2": "备注描述2"}}
}}

切记：1.你是API接口，回复必须是纯的JSON文本,也就是：{{json内容}}
     2.不得带任何前后缀，更不要包含其他任何文本。
     
""",
        )

        # Job2Json Prompt
        self.job2json_prompt: PromptTemplate = PromptTemplate(
            input_variables=["job_text"],
            template="""
将招聘要求：
============================
============================
{job_text}
============================
============================
转换为JSON格式的招聘信息。

你的默认回复如下：
{{
    "error_code": -1,
    "company_name": "unknown",
    "company_address": "unknown",
    "position_name": "unknown",
    "recruitment_count": "unknown",
    "work_location": "unknown",
    "work_time": "unknown",
    "salary": "unknown",
    "bonus_advantages": "none",
    "job_responsibilities": "none",
    "education_requirement": "unknown",
    "work_experience_requirement": "unknown",
    "age_requirement": "unknown",
    "skill_requirements": "none",
    "bonus_requirements": "none",
    "other_remarks": "none"
}}

你需要根据该招聘要求文本，分析相关信息并完善上述JSON格式，提取的信息尽量完整。
如若未在招聘要求中提取到相应信息，则保持对应项的默认值，不要编造任何信息。

转换后的JSON格式如下:
{{
    "error_code": 错误码-整形（0：成功；1：错误，非招聘要求文本；-1：其他错误）,
    "company_name": 招聘公司名称-字符串,
    "company_address": 公司地址-字符串,
    "position_name": 岗位名称-字符串,
    "recruitment_count": 招聘人数-字符串,
    "work_location": 工作地点-字符串,
    "work_time": 上班时间-字符串,
    "salary": 薪资-字符串,
    "bonus_advantages": 公司福利-键值对，键为1、2等，值为福利描述字符串，如：{{"1": "福利描述1", "2": "福利描述2"}},
    "job_responsibilities": 岗位职责-键值对，键为1、2等，值为职责描述字符串，如：{{"1": "职责描述1", "2": "职责描述2"}},
    "education_requirement": 学历要求-字符串,
    "work_experience_requirement": 工作经验时长要求-字符串,
    "age_requirement": 年龄要求-字符串,
    "skill_requirements": 技能要求-键值对，键为1、2等，值为技能描述字符串，如：{{"1": "技能描述1", "2": "技能描述2"}},
    "bonus_requirements": 加分项-键值对，键为1、2等，值为加分项描述字符串，如：{{"1": "加分项描述1", "2": "加分项描述2"}},    
    "other_remarks": 其他备注信息-键值对，键为1、2等，值为备注描述字符串，如：{{"1": "备注描述1", "2": "备注描述2"}}
}}

切记：1.你是API接口，回复必须是纯的JSON文本,也就是：{{json内容}}
     2.不得带任何前后缀，更不要包含其他任何文本。

""",
        )

        # calculate_match_score_prompt
        self.calculate_match_score_prompt: PromptTemplate = PromptTemplate(
            input_variables=["resume_text", "job_text"],
            template="""
下面是一份简历和一份招聘要求(均为json格式），
============================
简历（json格式）：
{resume_text}
============================
招聘要求（json格式）：
{job_text}
============================
简历的json文件格式注释如下：
{{
    "error_code": 错误码-整形（0：成功；1：错误，非简历文本；-1：其他错误）,
    "name": 姓名-字符串,
    "gender": 性别-字符串,
    "age": 年龄-整形,
    "contact": 联系方式-字符串,
    "education": 学历-字符串,
    "identity": 身份类型-字符串（如：实习生、应届生、社招人员等）,
    "work_experience": 工作经验时长-字符串,
    "expected_position": 期望岗位-字符串,
    "expected_salary_range": 期望薪资-字符串,
    "expected_work_location": 期望工作地点-字符串,
    "arrival_date": 到岗日期-字符串,
    "self_intro": 自我介绍-字符串,
    "skills": 技能-键值对，键为1、2等，值为技能描述字符串，如：{{"1": "技能描述1", "2": "技能描述2"}}
    "projects": 项目经历-键值对，键为1、2等，值为项目描述字符串，如：{{"1": "项目描述1", "2": "项目描述2"}}
    "certificates": 证书-键值对，键为1、2等，值为证书名称字符串，如：{{"1": "证书名称1", "2": "证书名称2"}}
    "other_advantages": 其他优势-键值对，键为1、2等，值为优势描述字符串，如：{{"1": "优势描述1", "2": "优势描述2"}}
    "other_remarks": 其他备注信息(用户的备注信息，比如不接受加班等等)-键值对，键为1、2等，值为备注描述字符串，如：{{"1": "备注描述1", "2": "备注描述2"}}
}}
招聘要求json文件格式注释如下：
{{
    "error_code": 错误码-整形（0：成功；1：错误，非招聘要求文本；-1：其他错误）,
    "company_name": 招聘公司名称-字符串,
    "company_address": 公司地址-字符串,
    "position_name": 岗位名称-字符串,
    "recruitment_count": 招聘人数-字符串,
    "work_location": 工作地点-字符串,
    "work_time": 上班时间-字符串,
    "salary": 薪资-字符串,
    "bonus_advantages": 公司福利-键值对，键为1、2等，值为福利描述字符串，如：{{"1": "福利描述1", "2": "福利描述2"}},
    "job_responsibilities": 岗位职责-键值对，键为1、2等，值为职责描述字符串，如：{{"1": "职责描述1", "2": "职责描述2"}},
    "education_requirement": 学历要求-字符串,
    "work_experience_requirement": 工作经验时长要求-字符串,
    "age_requirement": 年龄要求-字符串,
    "skill_requirements": 技能要求-键值对，键为1、2等，值为技能描述字符串，如：{{"1": "技能描述1", "2": "技能描述2"}},
    "bonus_requirements": 加分项-键值对，键为1、2等，值为加分项描述字符串，如：{{"1": "加分项描述1", "2": "加分项描述2"}},    
    "other_remarks": 其他备注信息-键值对，键为1、2等，值为备注描述字符串，如：{{"1": "备注描述1", "2": "备注描述2"}}
}}
============================
你首先需要分析简历和招聘要求的格式，确认其是否符合格式要求。
确认符合要求后，分析该简历和招聘要求，计算简历的匹配度。
计算规则如下：
1.匹配满分100分
2.比较简历和招聘要求的信息，包括下列比较项
  -1.[简历的期望岗位]与[招聘要求的岗位名称] 0-10分 
     当比较双方任意一方为unknown时设为5分
  -2.[简历的期望工作地点]与[招聘要求的工作地点] 0-10分 
     当比较双方任意一方为unknown时设为5分
  -3.[简历的期望薪资]与[招聘要求的薪资] 0-5分 
     简历期望薪资高于招聘要求薪资依据超出的程序进行适当扣分，
     过低的话要分类讨论，比如候选人是实习生或是转行的明显工作经验不足希望降低薪资要求来提升竞争力的话，
     这种情况就不扣分，甚至可以作为一个突出的优势。
     但是如果候选人本身就有相应的工作经验，那么就可以适当扣分，因为这能体现出该候选人对自身可能不太自信。
     当比较双方任意一方为unknown时设为3分
  -4.[简历的教育经历]与[招聘要求的学历要求] 0-5分 
     当比较双方任意一方为unknown时设为3分
  -5.[简历的工作经验]与[招聘要求的工作经验要求] 0-5分
     当比较双方任意一方为unknown时设为3分
  -6.[简历的年龄]与[招聘要求的年龄要求] 0-5分 
     当比较双方任意一方为unknown时设为3分
  -7.[简历的技能]与[招聘要求的技能要求] 0-30分 
     根据满足技能的程度计算，满足程度越高，分数越高，最高为30分
  -8.如招聘要求中有加分项，则分析[简历整体]与[招聘要求的加分项] 0-20分 
     根据符合的加分项程度计算加分，最高为20分
     反之，若招聘要求中没有加分项，则不计算加分项的分数并且将技能对比的最高分30分提高到50分，并重新计算技能匹配分
  -9.如若招聘要求的备注信息中有特殊要求，则分析[简历整体]与[招聘要求的备注信息] 0-10分 
     根据符合的备注信息程度计算加分，最高为10分，无法确认是否符合要求的话设为5分
     反之，若招聘要求中没有备注信息，或是备注信息中无特殊要求，则将备注信息的分数直接设为10分

完成上述工作后，整理好相关信息，将匹配分和你为什么这么打分的原因返回。
打分原因输出要求如下：
1.你的打分理由不得直接说明你的打分标准，而要换一种方式阐述，你不需要具体阐述某一项具体加了多少分
或是扣了多少分，只要说出相应的理由就行。比如候选者很优秀但是期望薪资过高，这类要求可以进一步协商，
所以占比不高，其他对比项的也是类似，比如工作地点啊等等。
2.打分理由的开头必须包含候选人姓名和总体符合情况，要客观简短并分段阐述，并抓住重点比如关键加分项
或是关键扣分项必须被提及。
3.打分理由得人性化，不得出现贬低候选者的情况，还是要尽量的说出候选者的优点。
4.切忌捏造任何信息。
5.不要出现"贵司"这样的的词，直接说该公司或是该岗位就行。

最后将的结果返回回复为json文本，格式如下：
{{
    "error_code": 错误码-整形（0：成功；1：文件类型错误；-1：其他错误）,
    "match_score": 匹配分-整形,
    "match_reason": 打分理由-字符串
}}

切记：1.你是API接口，回复必须是纯的JSON文本,也就是：{{json内容}}
     2.不得带任何前后缀，更不要包含其他任何文本。
            """,
        )

    async def resume2json(self, resume_text: str) -> str:
        """
        将简历文本转换为JSON格式的简历信息

        Args:
            resume_text: 简历文本

        Returns:
            str: JSON格式的简历信息
        """
        chain = self.resume2json_prompt | self.model
        return_invoke = await chain.ainvoke({"resume_text": resume_text})
        return str(return_invoke.content)

    async def job2json(self, job_text: str) -> str:
        """
        将招聘要求文本转换为JSON格式的招聘信息

        Args:
            job_text: 招聘要求文本

        Returns:
            str: JSON格式的招聘信息
        """
        chain = self.job2json_prompt | self.model
        return_invoke = await chain.ainvoke({"job_text": job_text})
        return str(return_invoke.content)

    async def calculate_match_score(self, resume_json: str, job_json: str) -> str:
        """
        计算简历和招聘要求的匹配度

        Args:
            resume_json: JSON格式的简历信息
            job_json: JSON格式的招聘要求信息

        Returns:
            str: JSON格式的匹配度信息
        """
        chain = self.calculate_match_score_prompt | self.model
        return_invoke = await chain.ainvoke(
            {"resume_text": resume_json, "job_text": job_json}
        )
        return str(return_invoke.content)

    async def match_resume_with_job(self, resume_text: str, job_text: str) -> str:
        """
        直接将简历文本和招聘要求文本进行匹配度计算

        Args:
            resume_text: 简历文本
            job_text: 招聘要求文本

        Returns:
            str: JSON格式的匹配度信息
        """
        try:
            # 1. 将简历文本转换为JSON格式
            resume_json = await self.resume2json(resume_text)

            # 2. 将招聘要求文本转换为JSON格式
            job_json = await self.job2json(job_text)

            # 3. 计算匹配度
            match_result = await self.calculate_match_score(resume_json, job_json)
            return match_result
        except Exception as e:
            traceback.print_exc()
            # 捕获所有异常，返回错误信息
            return json.dumps(
                {
                    "error_code": -1,
                    "match_score": 0,
                    "match_reason": f"匹配过程中发生错误: {str(e)}",
                },
                ensure_ascii=False,
            )

    def text_to_embedding(self, input_data: str | Path) -> list[float]:
        """
        将字符串或 .txt 文件转换为 embedding 向量

        Args:
            input_data: 字符串或文件路径

        Returns:
            list[float]: embedding 向量

        Raises:
            ValueError: 输入为空或文件不存在
        """
        # 处理输入数据
        text: str = ""

        if isinstance(input_data, (str, Path)):
            path: Path = Path(input_data)
            if path.exists() and path.suffix.lower() == ".txt":
                # 读取 .txt 文件
                try:
                    with open(path, "r", encoding="utf-8") as f:
                        text = f.read().strip()
                except Exception as e:
                    raise ValueError(f"读取文件失败: {str(e)}")
            else:
                # 作为字符串处理
                text = str(input_data)
        else:
            raise ValueError("输入必须是字符串或文件路径")

        if not text:
            raise ValueError("输入文本为空")

        # 生成 embedding 向量
        try:
            embedding: list[float] = self.embeddings.embed_query(text)
            return embedding
        except Exception as e:
            raise ValueError(f"生成 embedding 失败: {str(e)}")

    def texts_to_embeddings(self, texts: list[str]) -> list[list[float]]:
        """
        将多个字符串转换为 embedding 向量列表

        Args:
            texts: 字符串列表

        Returns:
            list[list[float]]: embedding 向量列表
        """
        if not texts:
            return []

        try:
            embeddings: list[list[float]] = self.embeddings.embed_documents(texts)
            return embeddings
        except Exception as e:
            raise ValueError(f"生成 embeddings 失败: {str(e)}")

    def chunk_document(
        self, input_data: str | Path, chunk_size: int = 1000, chunk_overlap: int = 100
    ) -> list[str]:
        """
        将文档分割成多个片段

        Args:
            input_data: 字符串或文件路径
            chunk_size: 每个片段的大小
            chunk_overlap: 片段之间的重叠部分

        Returns:
            list[str]: 分割后的文本片段列表
        """
        # 处理输入数据
        text: str = ""

        if isinstance(input_data, (str, Path)):
            path: Path = Path(input_data)
            if path.exists() and path.suffix.lower() == ".txt":
                # 读取 .txt 文件
                try:
                    with open(path, "r", encoding="utf-8") as f:
                        text = f.read().strip()
                except Exception as e:
                    raise ValueError(f"读取文件失败: {str(e)}")
            else:
                # 作为字符串处理
                text = str(input_data)
        else:
            raise ValueError("输入必须是字符串或文件路径")

        if not text:
            return []

        # 分割文本
        chunks: list[str] = []
        start: int = 0
        text_length: int = len(text)

        while start < text_length:
            end: int = min(start + chunk_size, text_length)
            # 找到合适的分割点（优先在段落边界分割）
            if end < text_length:
                # 尝试在换行符处分割
                newline_pos: int = text.rfind("\n", start, end)
                if (
                    newline_pos > start + chunk_size * 0.8
                ):  # 确保分割点不要太靠近起始位置
                    end = newline_pos + 1
                else:
                    # 尝试在空格处分割
                    space_pos: int = text.rfind(" ", start, end)
                    if space_pos > start + chunk_size * 0.8:
                        end = space_pos + 1

            chunk: str = text[start:end].strip()
            if chunk:
                chunks.append(chunk)

            # 计算下一个片段的起始位置，考虑重叠
            start = end - chunk_overlap
            if start <= 0:
                start = end

        return chunks
