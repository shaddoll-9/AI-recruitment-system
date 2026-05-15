// test_embedding.js - 测试页面的JavaScript逻辑

// 页面加载完成后执行
window.addEventListener('DOMContentLoaded', function () {
    // 绑定文件上传事件
    document.getElementById('resume-file').addEventListener('change', function (e) {
        handleFileUpload(e, 'resume-text', 'resume-file-info');
    });

    document.getElementById('job-file').addEventListener('change', function (e) {
        handleFileUpload(e, 'job-text', 'job-file-info');
    });
});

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

        fetch('http://localhost:8000/api/v1/ocr/extract', {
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
function calculateMatchScore() {
    // 获取简历和岗位要求文本
    const resumeText = document.getElementById('resume-text').value;
    const jobText = document.getElementById('job-text').value;

    // 检查文本是否为空
    if (!resumeText || !jobText) {
        alert('请输入简历内容和岗位要求');
        return;
    }

    // 显示加载状态
    const resultDiv = document.getElementById('result');
    const scoreDiv = document.getElementById('similarity-score');
    const levelDiv = document.getElementById('similarity-level');
    const reasonDiv = document.getElementById('match-reason');

    resultDiv.style.display = 'block';
    scoreDiv.textContent = '计算中...';
    levelDiv.textContent = '处理中';
    levelDiv.className = 'similarity-level';
    reasonDiv.textContent = '正在分析您的简历与岗位要求...';

    // 调用后端API计算匹配度
    fetch('http://localhost:8000/api/v1/match/resume-job', {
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