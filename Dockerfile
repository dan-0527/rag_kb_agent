# 1. 使用官方的 Python 3.10 轻量级镜像（比完整的镜像小很多）
FROM python:3.10-slim

# 2. 设置容器内部的工作目录为 /app
WORKDIR /app

# 3. 先把依赖文件拷进去，并安装依赖（用清华源加速）
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple

# 4. 把当前目录的所有代码拷进容器的 /app 目录
COPY . .

# 5. 声明容器对外开放 8000 端口
EXPOSE 8000

# 6. 启动命令
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]