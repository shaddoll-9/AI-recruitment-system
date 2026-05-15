// API基础URL
const API_BASE_URL = 'http://localhost:8000/api/v1';

// 全局变量
let allJobs = [];
let currentPage = 1;
const jobsPerPage = 5;
let currentView = 'jobList'; // 'jobList', 'jobDetail', 'companyDetail'
let currentJob = null;
let currentCompany = null;

// 控制是否使用流式输出
let USE_STREAM = false; // true: 使用流式输出, false: 使用普通输出

// 会话管理
let currentSessionId = '1';
let sessions = {
    '1': {
        id: '1',
        title: '会话 1',
        messages: [
            { type: 'ai', content: '您好！我是您的AI求职助手，有什么可以帮您的吗？' }
        ]
    }
};

// 用户信息映射
const userInfoMap = {
    'seeker_0': '开发者求职者',
    'seeker_1': '张三',
    'seeker_2': '李四',
    'seeker_3': '王五',
    'seeker_4': '赵六',
    'seeker_5': '钱七',
    'seeker_6': '孙八',
    'hr_0': '开发者HR',
    'hr_1': 'HR小王',
    'hr_2': 'HR小李'
};

// 初始化用户信息
function initUserInfo() {
    // 使用固定的用户ID（0号求职者，内部开发调试用）
    let userId = 'seeker_0';
    localStorage.setItem('user_id', userId);

    // 根据用户ID获取用户名
    const userName = userInfoMap[userId] || '游客登录';
    document.getElementById('userName').textContent = userName;
}

// 获取职位列表
async function fetchJobs() {
    try {
        const response = await fetch(`${API_BASE_URL}/kb/jobs/list`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ user_id: 'seeker_0', session_id: '1', data: {} })
        });
        const data = await response.json();

        if (data.status === 'success' && data.data && data.data.jobs) {
            allJobs = data.data.jobs;
            renderJobs(currentPage);
            renderPagination();
        }
    } catch (error) {
        console.error('获取职位列表失败:', error);
        // 显示错误信息
        const jobList = document.getElementById('jobList');
        jobList.innerHTML = '<p style="text-align: center; color: #666; margin: 20px 0;">获取职位列表失败，请稍后重试</p>';
    }
}

// 渲染职位列表
function renderJobs(page) {
    const jobList = document.getElementById('jobList');
    jobList.innerHTML = '';

    if (allJobs.length === 0) {
        jobList.innerHTML = '<p style="text-align: center; color: #666; margin: 20px 0;">暂无职位信息</p>';
        return;
    }

    // 计算分页索引
    const startIndex = (page - 1) * jobsPerPage;
    const endIndex = startIndex + jobsPerPage;
    const paginatedJobs = allJobs.slice(startIndex, endIndex);

    paginatedJobs.forEach(job => {
        const jobCard = document.createElement('div');
        jobCard.className = 'job-card';

        // 构建职位描述
        let jobDesc = '';
        if (job.responsibilities) {
            jobDesc = job.responsibilities.replace(/；/g, '<br>');
        }

        jobCard.innerHTML = `
            <div class="job-title">${job.job_name}</div>
            <div class="job-company">
                <span class="company-name" data-company="${job.company}">${job.company}</span> · ${job.location}
            </div>
            <div class="job-details">
                <span>经验：${job.experience || '无要求'}</span>
                <span>学历：${job.education || '无要求'}</span>
                <span>薪资：${job.salary || '面议'}</span>
            </div>
            <div class="job-desc">${jobDesc}</div>
            <button class="job-btn" data-job='${JSON.stringify(job)}'>详情</button>
        `;

        // 添加详情按钮点击事件
        const detailBtn = jobCard.querySelector('.job-btn');
        detailBtn.addEventListener('click', function () {
            const jobData = JSON.parse(this.dataset.job);
            showJobDetail(jobData);
        });

        // 添加公司名称点击事件
        const companyName = jobCard.querySelector('.company-name');
        companyName.addEventListener('click', function () {
            const companyName = this.dataset.company;
            showCompanyDetail(companyName);
        });

        jobList.appendChild(jobCard);
    });
}

// 渲染分页控件
function renderPagination() {
    const totalPages = Math.ceil(allJobs.length / jobsPerPage);
    let paginationContainer = document.getElementById('pagination');

    if (!paginationContainer) {
        // 创建分页容器
        const jobsSection = document.querySelector('.jobs-section');
        const paginationDiv = document.createElement('div');
        paginationDiv.id = 'pagination';
        paginationDiv.style.cssText = `
            display: flex;
            justify-content: center;
            margin-top: 30px;
            gap: 10px;
        `;
        jobsSection.appendChild(paginationDiv);
        paginationContainer = paginationDiv;
    }
    paginationContainer.innerHTML = '';

    // 上一页按钮
    const prevButton = document.createElement('button');
    prevButton.textContent = '上一页';
    prevButton.disabled = currentPage === 1;
    prevButton.style.cssText = `
        padding: 8px 16px;
        border: 1px solid #ddd;
        border-radius: 6px;
        background: white;
        cursor: pointer;
        transition: all 0.3s ease;
    `;
    prevButton.addEventListener('click', function () {
        if (currentPage > 1) {
            currentPage--;
            renderJobs(currentPage);
            renderPagination();
        }
    });
    paginationContainer.appendChild(prevButton);

    // 页码按钮
    for (let i = 1; i <= totalPages; i++) {
        const pageButton = document.createElement('button');
        pageButton.textContent = i;
        pageButton.style.cssText = `
            padding: 8px 12px;
            border: 1px solid #ddd;
            border-radius: 6px;
            background: ${i === currentPage ? '#667eea' : 'white'};
            color: ${i === currentPage ? 'white' : '#333'};
            cursor: pointer;
            transition: all 0.3s ease;
        `;
        pageButton.addEventListener('click', function () {
            currentPage = i;
            renderJobs(currentPage);
            renderPagination();
        });
        paginationContainer.appendChild(pageButton);
    }

    // 下一页按钮
    const nextButton = document.createElement('button');
    nextButton.textContent = '下一页';
    nextButton.disabled = currentPage === totalPages;
    nextButton.style.cssText = `
        padding: 8px 16px;
        border: 1px solid #ddd;
        border-radius: 6px;
        background: white;
        cursor: pointer;
        transition: all 0.3s ease;
    `;
    nextButton.addEventListener('click', function () {
        if (currentPage < totalPages) {
            currentPage++;
            renderJobs(currentPage);
            renderPagination();
        }
    });
    paginationContainer.appendChild(nextButton);
}

// 显示岗位详情
function showJobDetail(job) {
    currentView = 'jobDetail';
    currentJob = job;

    const jobList = document.getElementById('jobList');
    jobList.innerHTML = '';

    // 隐藏分页
    const pagination = document.getElementById('pagination');
    if (pagination) {
        pagination.style.display = 'none';
    }

    // 构建岗位详情
    const jobDetailCard = document.createElement('div');
    jobDetailCard.className = 'job-detail-card';

    // 处理换行符
    const handleNewlines = (text) => {
        return text ? text.replace(/\n/g, '<br>') : '未指定';
    };

    jobDetailCard.innerHTML = `
        <div style="display: flex; justify-content: space-between; align-items: flex-start;">
            <button class="back-button" onclick="showJobList()">返回职位列表</button>
            <button class="ai-match-button" onclick="showAIMatchModal('${job.company}', '${job.job_name}')">AI简历匹配打分</button>
        </div>
        <h2>${job.job_name}</h2>
        <div class="detail-section">
            <h3>基本信息</h3>
            <p><strong>公司：</strong><span class="company-name" onclick="showCompanyDetail('${job.company}')">${job.company}</span></p>
            <p><strong>招聘人数：</strong>${job.hiring_count || '未指定'}</p>
            <p><strong>工作地点：</strong>${job.location || '未指定'}</p>
            <p><strong>上班时间：</strong>${job.work_hours || '未指定'}</p>
            <p><strong>薪资：</strong>${job.salary || '面议'}</p>
            <p><strong>学历要求：</strong>${job.education || '无要求'}</p>
            <p><strong>工作经验：</strong>${job.experience || '无要求'}</p>
            <p><strong>年龄要求：</strong>${job.age_requirement || '无要求'}</p>
        </div>
        <div class="detail-section">
            <h3>岗位职责</h3>
            <p>${handleNewlines(job.responsibilities)}</p>
        </div>
        <div class="detail-section">
            <h3>技能要求</h3>
            <p>${handleNewlines(job.skills)}</p>
        </div>
        <div class="detail-section">
            <h3>加分项</h3>
            <p>${handleNewlines(job.bonus_skills)}</p>
        </div>
        <div class="detail-section">
            <h3>备注信息</h3>
            <p>${handleNewlines(job.remarks)}</p>
        </div>
    `;

    jobList.appendChild(jobDetailCard);
}

// 显示公司详情
async function showCompanyDetail(companyName) {
    currentView = 'companyDetail';
    currentCompany = companyName;

    const jobList = document.getElementById('jobList');
    jobList.innerHTML = '<p style="text-align: center; color: #666; margin: 20px 0;">加载中...</p>';

    // 隐藏分页
    const pagination = document.getElementById('pagination');
    if (pagination) {
        pagination.style.display = 'none';
    }

    try {
        const response = await fetch(`${API_BASE_URL}/kb/company/info`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ user_id: 'seeker_0', session_id: '1', data: { company_name: companyName } })
        });
        const data = await response.json();

        if (data.status === 'success' && data.data) {
            const company = data.data;

            const companyDetailCard = document.createElement('div');
            companyDetailCard.className = 'company-detail-card';

            // 处理换行符
            const handleNewlines = (text) => {
                return text ? text.replace(/\n/g, '<br>') : '未指定';
            };

            companyDetailCard.innerHTML = `
                <button class="back-button" onclick="showJobList()">返回职位列表</button>
                <h2>${company.company_name}</h2>
                <div class="detail-section">
                    <h3>公司地址</h3>
                    <p>${company.address || '未指定'}</p>
                </div>
                <div class="detail-section">
                    <h3>公司福利</h3>
                    <p>${company.benefits || '未指定'}</p>
                </div>
                <div class="detail-section">
                    <h3>备注信息</h3>
                    <p>${handleNewlines(company.remarks)}</p>
                </div>
            `;

            jobList.innerHTML = '';
            jobList.appendChild(companyDetailCard);
        } else {
            jobList.innerHTML = '<p style="text-align: center; color: #666; margin: 20px 0;">获取公司信息失败，请稍后重试</p>';
        }
    } catch (error) {
        console.error('获取公司信息失败:', error);
        jobList.innerHTML = '<p style="text-align: center; color: #666; margin: 20px 0;">获取公司信息失败，请稍后重试</p>';
    }
}

// 显示职位列表
function showJobList() {
    currentView = 'jobList';
    currentJob = null;
    currentCompany = null;

    // 显示分页
    const pagination = document.getElementById('pagination');
    if (pagination) {
        pagination.style.display = 'flex';
    }

    renderJobs(currentPage);
    renderPagination();
}

// 搜索功能
function setupSearch() {
    const searchBox = document.querySelector('.search-box');
    searchBox.addEventListener('input', function (e) {
        const searchTerm = e.target.value.toLowerCase();
        const jobCards = document.querySelectorAll('.job-card');

        jobCards.forEach(card => {
            const title = card.querySelector('.job-title').textContent.toLowerCase();
            const company = card.querySelector('.job-company').textContent.toLowerCase();
            const desc = card.querySelector('.job-desc').textContent.toLowerCase();

            if (title.includes(searchTerm) || company.includes(searchTerm) || desc.includes(searchTerm)) {
                card.style.display = 'block';
            } else {
                card.style.display = 'none';
            }
        });
    });
}

// AI助手隐藏/显示功能
function setupAIToggle() {
    const aiToggle = document.querySelector('.ai-toggle');
    const aiAssistant = document.querySelector('.ai-assistant');

    function toggleAI() {
        if (aiAssistant.classList.contains('hidden')) {
            // 显示AI助手
            aiAssistant.classList.remove('hidden');
            aiToggle.textContent = '隐藏AI助手';
        } else {
            // 隐藏AI助手
            aiAssistant.classList.add('hidden');
            aiToggle.textContent = '显示AI助手';
        }
    }

    // 初始状态
    aiToggle.textContent = '隐藏AI助手';
    aiToggle.addEventListener('click', toggleAI);
}

// 会话管理功能
function setupSessionManagement() {
    const sessionList = document.getElementById('sessionList');
    const newSessionBtn = document.getElementById('newSessionBtn');

    // 渲染会话列表
    function renderSessions() {
        sessionList.innerHTML = '';

        Object.values(sessions).forEach(session => {
            const sessionItem = document.createElement('div');
            sessionItem.className = `session-item ${session.id === currentSessionId ? 'active' : ''}`;
            sessionItem.dataset.sessionId = session.id;

            sessionItem.innerHTML = `
                <span class="session-title">${session.title}</span>
                <button class="session-delete">×</button>
            `;

            // 切换会话
            sessionItem.addEventListener('click', (e) => {
                if (!e.target.classList.contains('session-delete')) {
                    switchSession(session.id);
                }
            });

            // 删除会话
            const deleteBtn = sessionItem.querySelector('.session-delete');
            deleteBtn.addEventListener('click', async (e) => {
                e.stopPropagation();
                await deleteSession(session.id);
            });

            sessionList.appendChild(sessionItem);
        });
    }

    // 新建会话
    function createNewSession() {
        // 检查会话数量是否已达到上限
        if (Object.keys(sessions).length >= 3) {
            alert('最多只能创建3个会话');
            return;
        }

        // 生成新会话ID（找到最小的可用ID）
        let newSessionId = 1;
        while (sessions[newSessionId.toString()]) {
            newSessionId++;
        }
        const newSessionIdStr = newSessionId.toString();
        const newSessionTitle = `会话 ${newSessionId}`;

        // 创建新会话
        sessions[newSessionIdStr] = {
            id: newSessionIdStr,
            title: newSessionTitle,
            messages: [
                { type: 'ai', content: '您好！我是您的AI求职助手，有什么可以帮您的吗？' }
            ]
        };

        // 切换到新会话
        switchSession(newSessionIdStr);
    }

    // 切换会话
    function switchSession(sessionId) {
        currentSessionId = sessionId;
        renderSessions();
        renderSessionMessages();
    }

    // 删除会话
    async function deleteSession(sessionId) {
        // 调用后端接口清除会话历史
        try {
            // 使用固定的用户ID
            let userId = 'seeker_0';

            await fetch(`${API_BASE_URL}/recruit/clear`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    user_id: userId,
                    session_id: sessionId
                })
            });
        } catch (error) {
            console.error('清除会话历史失败:', error);
        }

        // 删除会话
        delete sessions[sessionId];

        // 检查是否删除了当前会话
        if (sessionId === currentSessionId) {
            const remainingSessionIds = Object.keys(sessions);
            if (remainingSessionIds.length > 0) {
                // 切换到第一个可用的会话
                switchSession(remainingSessionIds[0]);
            } else {
                // 创建一个新会话
                createNewSession();
            }
        }

        // 重新渲染会话列表
        renderSessions();
    }

    // 渲染会话消息
    function renderSessionMessages() {
        const chatContainer = document.getElementById('chatContainer');
        chatContainer.innerHTML = '';

        const currentSession = sessions[currentSessionId];
        if (currentSession) {
            currentSession.messages.forEach(message => {
                // 创建消息包装器
                const messageWrapper = document.createElement('div');
                messageWrapper.className = `message-wrapper ${message.type}`;

                // 创建消息元素
                const messageElement = document.createElement('div');
                messageElement.className = `message ${message.type === 'user' ? 'user-message' : 'ai-message'}`;
                messageElement.innerHTML = message.content;

                // 将消息元素添加到包装器中
                messageWrapper.appendChild(messageElement);

                // 将包装器添加到聊天容器中
                chatContainer.appendChild(messageWrapper);
            });

            // 滚动到底部
            chatContainer.scrollTop = chatContainer.scrollHeight;
        }
    }

    // 绑定新建会话按钮事件
    newSessionBtn.addEventListener('click', createNewSession);

    // 初始化会话管理
    renderSessions();
    renderSessionMessages();

    // 暴露函数供其他部分使用
    window.renderSessions = renderSessions;
    window.renderSessionMessages = renderSessionMessages;
    window.switchSession = switchSession;
    window.deleteSession = deleteSession;
    window.createNewSession = createNewSession;
}

// 聊天功能
function setupChat() {
    const chatInput = document.getElementById('chatInput');
    const sendBtn = document.getElementById('sendBtn');
    const chatContainer = document.getElementById('chatContainer');

    async function sendMessage() {
        const message = chatInput.value.trim();
        if (message) {
            // 将用户输入中的换行符转换为<br>标签
            let processedMessage = message.replace(/\n/g, '<br>');
            // 添加用户消息到当前会话
            sessions[currentSessionId].messages.push({ type: 'user', content: processedMessage });

            // 渲染会话消息
            window.renderSessionMessages();

            // 清空输入框
            chatInput.value = '';

            // 显示加载状态
            const loadingMessage = document.createElement('div');
            loadingMessage.className = 'message ai-message';
            loadingMessage.id = 'loadingMessage';
            loadingMessage.textContent = '正在分析您的问题...';
            chatContainer.appendChild(loadingMessage);
            chatContainer.scrollTop = chatContainer.scrollHeight;

            // 使用固定的用户ID（0号求职者，内部开发调试用）
            let userId = 'seeker_0';
            localStorage.setItem('user_id', userId);

            // 检查用户是否为游客
            const userName = userInfoMap[userId] || '游客登录';
            if (userName === '游客登录') {
                // 移除加载状态
                document.getElementById('loadingMessage').remove();
                // 显示游客提示
                const errorMessage = '抱歉，游客不提供AI服务，请登录后使用';
                sessions[currentSessionId].messages.push({ type: 'ai', content: errorMessage });
                window.renderSessionMessages();
                return;
            }

            // 调用AI对话API
            try {
                if (USE_STREAM) {
                    // 使用流式输出
                    // 创建一个唯一的URL用于SSE
                    const sseUrl = `${API_BASE_URL}/recruit/qa/stream`;

                    // 发送POST请求获取SSE连接
                    const response = await fetch(sseUrl, {
                        method: 'POST',
                        headers: {
                            'Content-Type': 'application/json'
                        },
                        body: JSON.stringify({
                            user_id: userId,
                            session_id: currentSessionId,
                            data: { question: message }
                        })
                    });

                    // 检查响应状态
                    if (!response.ok) {
                        throw new Error('API请求失败');
                    }

                    // 移除加载状态
                    document.getElementById('loadingMessage').remove();

                    // 添加一个空的AI消息用于实时更新
                    const aiMessageId = Date.now();
                    sessions[currentSessionId].messages.push({
                        type: 'ai',
                        content: '',
                        id: aiMessageId
                    });
                    window.renderSessionMessages();

                    // 读取响应流
                    const reader = response.body.getReader();
                    const decoder = new TextDecoder();
                    let buffer = '';
                    let aiMessage = '';

                    while (true) {
                        const { done, value } = await reader.read();
                        if (done) break;

                        // 解码响应
                        const chunk = decoder.decode(value, { stream: true });
                        buffer += chunk;

                        // 处理SSE事件
                        const lines = buffer.split('\n');
                        for (const line of lines) {
                            if (line.startsWith('data: ')) {
                                const data = line.substring(6);
                                if (data === '[DONE]') {
                                    // 结束标记
                                    break;
                                } else {
                                    // 累加AI回复
                                    aiMessage += data;
                                    // 更新会话中的AI消息
                                    const messageIndex = sessions[currentSessionId].messages.findIndex(msg => msg.id === aiMessageId);
                                    if (messageIndex !== -1) {
                                        // 将换行符转换为<br>标签
                                        sessions[currentSessionId].messages[messageIndex].content = aiMessage.replace(/\n/g, '<br>');
                                        window.renderSessionMessages();
                                    }
                                }
                            }
                        }

                        // 保留未处理的部分
                        buffer = lines[lines.length - 1];
                    }
                } else {
                    // 使用普通输出
                    const response = await fetch(`${API_BASE_URL}/recruit/qa`, {
                        method: 'POST',
                        headers: {
                            'Content-Type': 'application/json'
                        },
                        body: JSON.stringify({
                            user_id: userId,
                            session_id: currentSessionId,
                            data: { question: message }
                        })
                    });

                    const data = await response.json();

                    // 移除加载状态
                    document.getElementById('loadingMessage').remove();

                    // 添加AI回复到当前会话
                    let answer = data.data && data.data.answer ? data.data.answer : '抱歉，我无法回答这个问题';
                    // 将换行符转换为<br>标签
                    answer = answer.replace(/\n/g, '<br>');
                    sessions[currentSessionId].messages.push({ type: 'ai', content: answer });
                    window.renderSessionMessages();
                }
            } catch (error) {
                console.error('AI对话失败:', error);
                // 移除加载状态
                document.getElementById('loadingMessage').remove();
                // 显示错误信息
                const errorMessage = '抱歉，AI服务暂时不可用，请稍后重试';
                sessions[currentSessionId].messages.push({ type: 'ai', content: errorMessage });
                window.renderSessionMessages();
            }
        }
    }

    sendBtn.addEventListener('click', sendMessage);

    chatInput.addEventListener('keypress', function (e) {
        if (e.key === 'Enter') {
            sendMessage();
        }
    });
}

// 显示AI简历匹配打分模态框
function showAIMatchModal(companyName, jobName) {
    // 创建模态框
    const modal = document.createElement('div');
    modal.className = 'ai-match-modal';
    modal.innerHTML = `
        <div class="ai-match-modal-content">
            <div class="ai-match-modal-header">
                <h3>AI简历匹配打分 - ${jobName}</h3>
                <button class="ai-match-close" onclick="this.closest('.ai-match-modal').remove()">×</button>
            </div>
            <div class="ai-match-modal-body">
                <div class="ai-match-section">
                    <h4>简历内容</h4>
                    <div class="file-upload">
                        <label for="resume-file">上传简历文件</label>
                        <input type="file" id="resume-file" accept=".pdf,.txt,.png,.jpg,.jpeg">
                        <div class="file-info" id="resume-file-info">支持 PDF、TXT、PNG、JPG、JPEG 格式</div>
                    </div>
                    <textarea id="resume-text" placeholder="请输入简历内容或上传文件..." rows="10"></textarea>
                </div>
                <div class="ai-match-actions">
                    <button class="ai-match-button" onclick="calculateMatchScore('${companyName}', '${jobName}')">计算匹配度</button>
                </div>
                <div class="ai-match-result" id="ai-match-result" style="display: none;">
                    <h4>匹配结果</h4>
                    <div class="similarity-score" id="similarity-score">0%</div>
                    <div class="similarity-level" id="similarity-level">暂无结果</div>
                    <div class="match-reason" id="match-reason">请点击计算按钮查看匹配结果</div>
                </div>
            </div>
        </div>
    `;
    
    // 添加到页面
    document.body.appendChild(modal);
    
    // 绑定文件上传事件
    document.getElementById('resume-file').addEventListener('change', function (e) {
        handleFileUpload(e, 'resume-text', 'resume-file-info');
    });
}

// 文件上传处理
function handleFileUpload(e, textareaId, infoId) {
    const file = e.target.files[0];
    if (!file) return;

    document.getElementById(infoId).textContent = `正在处理文件：${file.name}...`;

    // 对于文本文件直接读取
    if (file.type === 'text/plain') {
        const reader = new FileReader();
        reader.onload = function (e) {
            document.getElementById(textareaId).value = e.target.result;
            document.getElementById(infoId).textContent = `已处理文件：${file.name}（文本文件）`;
        };
        reader.readAsText(file);
    } else {
        // 对于PDF和图片，调用OCR接口
        const formData = new FormData();
        formData.append('file', file);

        fetch(`${API_BASE_URL}/ocr/extract`, {
            method: 'POST',
            body: formData
        })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    // 将提取的文本显示在文本框中
                    document.getElementById(textareaId).value = data.text;
                    document.getElementById(infoId).textContent = `已处理文件：${file.name}（OCR提取成功）`;
                } else {
                    document.getElementById(infoId).textContent = `处理失败：${data.error}`;
                    alert(`OCR处理失败：${data.error}`);
                }
            })
            .catch(error => {
                document.getElementById(infoId).textContent = `网络错误：${error.message}`;
                alert(`网络错误：${error.message}`);
            });
    }
};

// 计算匹配度（调用后端API）
async function calculateMatchScore(companyName, jobName) {
    // 获取简历文本
    const resumeText = document.getElementById('resume-text').value;
    
    // 检查文本是否为空
    if (!resumeText) {
        alert('请输入简历内容或上传文件');
        return;
    }
    
    // 获取公司信息和岗位信息
    let companyInfo = '';
    let jobInfo = '';
    
    try {
        // 获取公司信息
        const companyResponse = await fetch(`${API_BASE_URL}/kb/company/info`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ user_id: 'seeker_0', session_id: '1', data: { company_name: companyName } })
        });
        const companyData = await companyResponse.json();
        
        if (companyData.status === 'success' && companyData.data) {
            const company = companyData.data;
            companyInfo = `公司名称：${company.company_name}\n地址：${company.address}\n福利：${company.benefits}\n备注：${company.remarks}`;
        }
        
        // 获取岗位信息
        const jobResponse = await fetch(`${API_BASE_URL}/kb/jobs/list`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ user_id: 'seeker_0', session_id: '1', data: {} })
        });
        const jobData = await jobResponse.json();
        
        if (jobData.status === 'success' && jobData.data && jobData.data.jobs) {
            const job = jobData.data.jobs.find(j => j.job_name === jobName && j.company === companyName);
            if (job) {
                jobInfo = `岗位名称：${job.job_name}\n招聘人数：${job.hiring_count}\n工作地点：${job.location}\n上班时间：${job.work_hours}\n薪资：${job.salary}\n学历要求：${job.education}\n工作经验：${job.experience}\n年龄要求：${job.age_requirement}\n岗位职责：${job.responsibilities}\n技能要求：${job.skills}\n加分项：${job.bonus_skills}\n备注：${job.remarks}`;
            }
        }
    } catch (error) {
        console.error('获取公司和岗位信息失败:', error);
        alert('获取公司和岗位信息失败，请稍后重试');
        return;
    }
    
    // 组合招聘要求文本（公司信息在前，岗位信息在后）
    const jobText = `${companyInfo}\n\n${jobInfo}`;
    
    // 显示加载状态
    const resultDiv = document.getElementById('ai-match-result');
    const scoreDiv = document.getElementById('similarity-score');
    const levelDiv = document.getElementById('similarity-level');
    const reasonDiv = document.getElementById('match-reason');

    resultDiv.style.display = 'block';
    scoreDiv.textContent = '计算中...';
    levelDiv.textContent = '处理中';
    levelDiv.className = 'similarity-level';
    reasonDiv.textContent = '正在分析您的简历与岗位要求...';

    // 调用后端API计算匹配度
    fetch(`${API_BASE_URL}/match/resume-job`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            resume_text: resumeText,
            job_text: jobText
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.error_code === 0) {
            const matchScore = data.match_score;
            const matchReason = data.match_reason;

            // 确定匹配等级
            let level, message;
            if (matchScore >= 80) {
                level = '高度匹配';
                message = '恭喜！您的简历与岗位要求非常匹配，建议积极申请。';
                levelDiv.className = 'similarity-level level-high';
            } else if (matchScore >= 60) {
                level = '中度匹配';
                message = '您的简历与岗位要求有一定匹配度，可以考虑申请并突出相关技能。';
                levelDiv.className = 'similarity-level level-medium';
            } else {
                level = '低度匹配';
                message = '您的简历与岗位要求匹配度较低，建议调整简历或考虑其他岗位。';
                levelDiv.className = 'similarity-level level-low';
            }

            scoreDiv.textContent = `${matchScore}%`;
            levelDiv.textContent = level;
            reasonDiv.innerHTML = `
                <p><strong>匹配分析：</strong></p>
                <p>${matchReason}</p>
            `;
        } else {
            scoreDiv.textContent = '错误';
            levelDiv.textContent = '计算失败';
            levelDiv.className = 'similarity-level level-low';
            reasonDiv.textContent = `错误: ${data.match_reason || '计算失败'}`;
        }
    })
    .catch(error => {
        scoreDiv.textContent = '错误';
        levelDiv.textContent = '计算失败';
        levelDiv.className = 'similarity-level level-low';
        reasonDiv.textContent = `网络错误: ${error.message}`;
    });
}

// 页面加载时初始化
document.addEventListener('DOMContentLoaded', function () {
    // 初始化用户信息
    initUserInfo();

    // 初始化会话管理
    setupSessionManagement();

    // 获取职位列表
    fetchJobs();

    // 设置搜索功能
    setupSearch();

    // 设置AI助手切换
    setupAIToggle();

    // 设置聊天功能
    setupChat();
});