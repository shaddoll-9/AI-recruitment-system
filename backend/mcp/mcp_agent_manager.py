"""MCP Agent 管理器"""

from mcp.recruitment_mcp_agent import RecruitmentMcpAgent


class McpAgentManager:
    """Agent 实例管理器

    用于管理 RecruitmentMcpAgent 实例的创建和获取，避免使用全局变量
    """

    def __init__(self):
        """初始化 AgentManager"""
        self.recruitment_mcp_agent_instance: RecruitmentMcpAgent | None = None

    def init_recruitment_mcp_agent(self, agent: RecruitmentMcpAgent | None = None):
        """初始化 Agent 实例

        Args:
            agent: 可选的 Agent 实例，如果提供则使用该实例
        """
        if agent is not None:
            self.agent_instance = agent
        elif self.agent_instance is None:
            self.agent_instance = RecruitmentMcpAgent()

    def get_recruitment_mcp_agent(self) -> RecruitmentMcpAgent:
        """获取 Agent 实例

        Returns:
            RecruitmentMcpAgent: Agent 实例
        """
        if self.agent_instance is None:
            self.agent_instance = RecruitmentMcpAgent()
        return self.agent_instance


# 创建全局 MCPAgentManager 实例
mcp_agent_manager = McpAgentManager()
