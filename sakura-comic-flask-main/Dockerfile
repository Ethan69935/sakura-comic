FROM python:3.13-slim

WORKDIR /app

# 把项目复制到容器
COPY . /app

# 安装系统依赖以便构建某些 Python 扩展
RUN apt-get update && apt-get install -y --no-install-recommends \
	build-essential \
	default-libmysqlclient-dev \
	gcc \
	libssl-dev \
	libffi-dev \
	ca-certificates \
 && rm -rf /var/lib/apt/lists/*

# 升级 pip 并安装 Python 依赖
RUN python -m pip install --upgrade pip setuptools wheel \
 && pip install -r requirements.txt

# 入口脚本（替换配置中的数据库 host 并启动服务）
COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

ENV FLASK_APP=run.py
EXPOSE 5000

ENTRYPOINT ["/entrypoint.sh"]