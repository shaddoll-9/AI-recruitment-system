# AI招聘系统

基于大语言模型的智能招聘助手系统，提供简历解析、岗位匹配、招聘问答等核心功能。

## 项目架构

```
AI recruitment system/
├── backend/                    # 后端服务
│   ├── agent/                  # 招聘助手Agent模块
│   │   ├── tools/              # 工具集
│   │   │   └── knowledge_base_tool.py
│   │   ├── __init__.py
│   │   └── recruitment_agent.py
│   ├── ai/                     # AI配置模块
│   │   ├── __init__.py
│   │   └── config.py
│   ├── common/                 # 通用工具
│   │   ├── __init__.py
│   │   ├── knowledge_base.py   # 招聘知识库
│   │   └── ocr.py              # OCR文本提取
│   ├── mcp/                    # MCP服务模块
│   │   ├── __init__.py
│   │   ├── mcp_agent_manager.py
│   │   ├── mcp_router.py       # MCP路由
│   │   ├── mcp_spec.py         # MCP接口规范
│   │   └── recruitment_mcp_agent.py
│   ├── web/                    # Web服务模块
│   │   ├── __init__.py
│   │   └── web_router.py       # Web路由
│   ├── .env                    # 环境变量配置
│   ├── Dockerfile              # Docker配置
│   ├── docker-compose.yml
│   ├── backend_main.py         # 后端主入口
│   └── requirements.txt        # 依赖列表
├── frontend/                   # 前端页面
│   ├── seeker.html/js          # 求职者端页面
│   └── test_embedding.html/js  # Embedding测试页面
├── main.py                     # 项目入口
├── pyproject.toml              # 项目配置
└── requirements.txt            # 全局依赖
```

## 核心功能

### 1. 简历解析 (Resume2Json)
- 将简历文本转换为结构化JSON格式
- 提取姓名、性别、年龄、联系方式、学历、工作经验等信息
- 支持技能、项目经历、证书等多维度信息提取

### 2. 岗位解析 (Job2Json)
- 将招聘要求文本转换为结构化JSON格式
- 提取公司信息、岗位名称、薪资待遇、职责要求等
- 支持技能要求、加分项、备注信息等详细解析

### 3. 简历匹配度计算
- 基于9个维度计算简历与岗位的匹配度（满分100分）
- 包括：岗位匹配、工作地点、薪资期望、学历、工作经验、年龄、技能、加分项、备注要求
- 输出详细的打分理由和匹配分析

### 4. OCR文本提取
- 支持PDF、PNG、JPG、JPEG文件的文本提取
- 基于RapidOCR实现高效文字识别

### 5. Embedding向量生成
- 文本转Embedding向量（支持BGE-M3/Qwen3模型）
- 支持批量文本处理
- 文档分段功能

### 6. 招聘问答助手
- 基于LangChain的智能问答Agent
- 支持知识库查询
- 支持对话历史管理

### 7. 知识库管理
- 公司信息管理（智联数科、星途智能科技）
- 岗位信息管理（6个招聘岗位）
- 招聘流程、福利待遇等信息查询

## 技术栈

| 模块 | 技术 | 版本 |
|------|------|------|
| 语言 | Python | 3.10+ |
| Web框架 | Flask | 3.1+ |
| AI框架 | LangChain | 1.2+ |
| 工作流引擎 | LangGraph | 1.1+ |
| 大模型 | DeepSeek | - |
| 向量模型 | BGE-M3 / Qwen3 | - |
| OCR | RapidOCR | 1.4+ |
| 数据验证 | Pydantic | 2.13+ |

## 快速开始

### 环境要求

- Python 3.10+
- pip 或 uv

### 安装依赖

```bash
cd backend
pip install -r requirements.txt
```

### 配置环境变量

编辑 `backend/.env` 文件：

```env
# DeepSeek 配置
DEEPSEEK_MODEL="deepseek-chat"
DEEPSEEK_BASE_URL="https://api.deepseek.com/v1"
DEEPSEEK_API_KEY="your-api-key"

# Embedding 配置（BGE-M3）
BGE_M3_MODEL="bge-m3"
BGE_M3_BASE_URL="http://localhost:8082/"
BGE_M3_API_KEY="no_api_key"
```

### 启动服务

```bash
cd backend
python backend_main.py
```

服务启动后：
- MCP服务运行在 http://localhost:5000
- Web服务运行在 http://localhost:8000

## API接口

### MCP接口

| 接口 | 方法 | 描述 |
|------|------|------|
| `/api/v1/ocr/extract` | POST | OCR文本提取 |
| `/api/v1/match/resume-job` | POST | 简历岗位匹配 |
| `/api/v1/embedding/text` | POST | 文本转Embedding |
| `/api/v1/embedding/documents` | POST | 批量文本转Embedding |
| `/api/v1/document/chunk` | POST | 文档分段 |

### Web接口

| 接口 | 方法 | 描述 |
|------|------|------|
| `/api/v1/recruit/qa` | POST | 招聘问答 |
| `/api/v1/recruit/qa/stream` | POST | 招聘问答（流式） |
| `/api/v1/recruit/clear` | POST | 清空对话历史 |
| `/api/v1/kb/company/info` | POST | 获取公司信息 |
| `/api/v1/kb/company/jobs` | POST | 获取公司岗位 |
| `/api/v1/kb/companies/list` | POST | 获取公司列表 |
| `/api/v1/kb/jobs/list` | POST | 获取所有岗位 |

## 使用示例

### 简历匹配

```bash
curl -X POST http://localhost:5000/api/v1/match/resume-job \
  -H "Content-Type: application/json" \
  -d '{
    "resume_text": "张三，男，28岁，本科，3年Python开发经验...",
    "job_text": "招聘Python开发工程师，要求本科及以上学历，3年以上经验..."
  }'
```

### 招聘问答

```bash
curl -X POST http://localhost:8000/api/v1/recruit/qa \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "user1",
    "session_id": "session1",
    "data": {
      "question": "智联数科有哪些福利？"
    }
  }'
```

## 支持的公司和岗位

### 智联数科（北京）有限公司
- Python开发工程师（数据方向）
- HRBP（业务支持方向）
- 产品经理（ToB SaaS方向）

### 星途智能科技（深圳）有限公司
- Java开发工程师（微服务方向）
- 招聘专员（校招方向）
- 前端开发工程师（大模型交互方向）

## 匹配度计算规则

| 维度 | 分值 | 说明 |
|------|------|------|
| 岗位匹配 | 0-10分 | 期望岗位与招聘岗位的匹配度 |
| 工作地点 | 0-10分 | 期望地点与工作地点的匹配度 |
| 薪资期望 | 0-5分 | 薪资匹配情况 |
| 学历要求 | 0-5分 | 学历符合程度 |
| 工作经验 | 0-5分 | 经验年限匹配 |
| 年龄要求 | 0-5分 | 年龄符合程度 |
| 技能要求 | 0-30/50分 | 技能满足程度 |
| 加分项 | 0-20分 | 符合加分项程度 |
| 备注要求 | 0-10分 | 符合特殊要求程度 |

## Docker部署

```bash
cd backend
docker-compose up -d
```

## 运行框架说明

### 系统架构

本项目采用**微服务架构**设计，包含两个核心服务：

| 服务 | 端口 | 职责 |
|------|------|------|
| **MCP服务** | 5000 | 提供AI能力接口（简历解析、岗位匹配、OCR、Embedding） |
| **Web服务** | 8000 | 提供业务逻辑接口（招聘问答、知识库查询） |

### 核心组件关系

```
用户请求 → Web服务 → 招聘Agent → 工具调用 → 知识库
                           ↓
                      MCP服务（AI能力）
```

### 数据说明 ⚠️

**重要提示：** 工程中包含的所有公司信息、岗位信息、用户账户等数据均为**虚拟演示数据**，仅用于功能演示和开发测试。

**虚拟数据位置：**

| 文件 | 内容 | 说明 |
|------|------|------|
| `backend/common/knowledge_base.py` | 公司信息、岗位信息 | 包含智联数科、星途智能科技的模拟数据 |
| `backend/.env` | API密钥、用户账户 | 包含模拟的API密钥和测试用户账户 |

### 生产环境数据替换

在实际生产使用时，请按照以下步骤替换为真实数据：

#### 1. 替换知识库数据

编辑 `backend/common/knowledge_base.py`：

```python
# 创建真实的公司信息
your_company = CompanyInfo(
    company_name="你的公司名称",
    address="公司地址",
    benefits="公司福利描述",
    remarks="备注信息"
)

# 创建真实的岗位信息
your_job = JobInfo(
    company="你的公司名称",
    job_name="岗位名称",
    hiring_count="招聘人数",
    location="工作地点",
    work_hours="上班时间",
    salary="薪资待遇",
    responsibilities="岗位职责",
    education="学历要求",
    experience="经验要求",
    age_requirement="年龄要求",
    skills="技能要求",
    bonus_skills="加分项",
    remarks="备注"
)

# 更新 total_company_jobs 字典
total_company_jobs = {
    "你的公司名称": {
        "company_info": your_company,
        "jobs": [your_job, ...]
    }
}
```

#### 2. 配置真实API密钥

编辑 `backend/.env`：

```env
# DeepSeek API（替换为你的真实密钥）
DEEPSEEK_API_KEY="your-real-api-key"

# Embedding API（替换为你的真实配置）
BGE_M3_API_KEY="your-real-api-key"
```

#### 3. 清理测试用户

`.env` 文件中的用户账户为测试用途，生产环境建议集成真实的用户认证系统。

## 项目特点

- ✅ 基于大语言模型的智能招聘助手
- ✅ 完整的MCP（Model Context Protocol）接口支持
- ✅ 多模态文本处理（OCR、Embedding）
- ✅ 知识库驱动的问答系统
- ✅ 模块化架构，易于扩展
- ✅ Docker容器化部署支持

## License

MIT License
