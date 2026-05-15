# 使用国内可直接拉取的Python镜像（解决所有网络问题）
FROM python:3.11

# libGL 
RUN apt-get update \
    && apt-get install -y \
        libgl1 \
        libglib2.0-0 \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# 设置工作目录
WORKDIR /app

# 配置pip国内源
RUN pip config set global.index-url https://mirrors.aliyun.com/pypi/simple/
RUN pip config set global.trusted-host mirrors.aliyun.com

# 复制依赖并安装
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 复制项目代码
COPY . .

# 暴露端口
EXPOSE 5000 8000

# 启动命令
CMD ["python", "backend_main.py"]