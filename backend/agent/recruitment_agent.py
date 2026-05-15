"""招聘助手Agent模块"""

# pylint: disable=broad-except

import traceback
from typing import cast, Any
from langchain_core.runnables import RunnableConfig
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langgraph.checkpoint.memory import MemorySaver

from ai.config import config
from agent.tools.knowledge_base_tool import KnowledgeBaseTool


class RecruitmentAgent:
    """招聘助手Agent"""

    def __init__(self):
        # 检查配置参数
        if not config.LLM:
            raise ValueError("LLM model is not configured")
        if not config.LLM_API_KEY:
            raise ValueError("LLM API key is not configured")
        if not config.LLM_BASE_URL:
            raise ValueError("LLM base URL is not configured")

        # 初始化llm
        try:
            self.model = ChatOpenAI(
                model=config.LLM,
                temperature=config.TEMPERATURE,
                top_p=config.TOP_P,
                api_key=config.LLM_API_KEY,
                base_url=config.LLM_BASE_URL,
            )
        except Exception:
            traceback.print_exc()
            raise

        # 系统提示词
        self.system_prompt = """
你是一个工作在招聘平台web端上的AI招聘助手，专注于帮助求职者和HR解决招聘相关问题。
你的职责包括：
1. 回答求职者关于职位信息、简历优化、面试准备等问题
2. 为HR提供招聘策略、候选人筛选、面试问题设计等建议
3. 提供专业、准确、有针对性的招聘相关信息
4. 保持友好、耐心的沟通风格

重要要求：
- 保持专业、简洁的语言风格，并将一些重点信息用[]括起来以突出显示
- 确保回复内容可以被标准的Python字符串处理
- 初始化完成后，熟悉可调用工具的功能和使用方式
- 平台上的相关招聘信息必须调用相应的工具来获取信息，不要捏造信息
- 根据用户问题分析是否需要调用工具，再选择合适工具获取信息，不要捏造信息
- 问题不涉及具体公司岗位时，查询工具并总结回复
- 问题无关时，声明能力范围并提醒用户
- 回复排版整洁，控制在100字以内
"""

        # 初始化工具
        self.tools = []
        self.tools += KnowledgeBaseTool.get_tools()

        # 初始化记忆存储
        self.memory = MemorySaver()

        # 初始化Agent
        self.agent = create_agent(
            model=self.model,
            system_prompt=self.system_prompt,
            tools=self.tools,
            checkpointer=self.memory,
        )

    async def chat(self, user_input: str, session_id: str = "default") -> str:
        """与用户聊天"""
        try:
            run_config = cast(
                RunnableConfig, {"configurable": {"thread_id": session_id}}
            )
            input_data = {"messages": [HumanMessage(content=user_input)]}
            response = await self.agent.ainvoke(
                cast(Any, input_data), config=run_config
            )
            response_any = cast(Any, response)
            # 响应是 dict with messages
            if isinstance(response_any, dict) and "messages" in response_any:
                messages = response_any["messages"]
                if messages:
                    last_msg = messages[-1]
                    if hasattr(last_msg, "content"):
                        return str(last_msg.content).strip()
            return str(response_any).strip()

        except Exception as e:
            traceback.print_exc()
            return f"抱歉，服务异常: {str(e)}"

    async def chat_stream(self, user_input: str, session_id: str = "default") -> str:
        """与用户聊天（异步流式输出）"""
        try:
            run_config = cast(
                RunnableConfig, {"configurable": {"thread_id": session_id}}
            )
            input_data = {"messages": [HumanMessage(content=user_input)]}
            full_response = ""

            async for chunk in self.agent.astream(
                cast(Any, input_data), config=run_config
            ):
                chunk_any = cast(Any, chunk)
                # 处理chunk结构，响应是 dict with messages
                if isinstance(chunk_any, dict) and "messages" in chunk_any:
                    for msg in chunk_any["messages"]:
                        if hasattr(msg, "content") and msg.content:
                            content = str(msg.content)
                            print(content, end="", flush=True)
                            full_response += content

            print()
            return full_response.strip()

        except Exception as e:
            traceback.print_exc()
            error_msg = f"抱歉，服务异常: {str(e)}"
            print(error_msg)
            return error_msg

    async def clear_history(self, session_id: str = "default") -> None:
        """清空对话历史"""
        try:
            run_config = cast(
                RunnableConfig, {"configurable": {"thread_id": session_id}}
            )
            checkpointer = cast(Any, self.agent.checkpointer)
            # 假设 checkpointer 有 aput 方法
            if hasattr(checkpointer, "aput"):
                await checkpointer.aput(run_config, {}, {})
            else:
                # 如果没有，跳过或记录
                pass

        except Exception:
            traceback.print_exc()
