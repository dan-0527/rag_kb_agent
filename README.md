# 🎬 企业私有知识库 Agent - 功能演示 (Demo)

本项目是一个基于 **LangChain** 与 **通义千问 (Qwen-Max)** 构建的企业私有知识库 RAG 问答系统。以下为该系统的真实界面展示与核心功能演示。

## 📸 界面截图

> 👇 系统前端基于 Streamlit 构建，支持流式打字机输出与引用溯源。

![企业私有知识库助手界面](img.png)

---

## 💬 核心交互演示

### 1️⃣ 精准问答与引用溯源
系统通过 Chroma 向量检索精准定位文档片段，并交由大模型生成回答，同时展示原始出处，确保业务可信度。

> **👤 用户**：公司的年假有几天？
> 
> **🤖 AI**：入职满一年有 5 天年假，满三年有 10 天年假。
> 
> **📚 溯源**：`data/公司制度.docx`

![年假问答演示](img_annual_leave.png)

### 2️⃣ 多轮对话记忆 (Memory)
引入 `ConversationBufferMemory` 机制，让 AI 具备上下文理解能力，能够从容应对用户的省略追问。

> **👤 用户**：公司的年假有几天？
> 
> **🤖 AI**：入职满一年有 5 天年假，满三年有 10 天年假。
> 
> **👤 用户**：那满三年呢？ *(注意：用户没有提“年假”)*
> 
> **🤖 AI**：满三年有 10 天年假。 *(AI 结合历史记忆精准作答)*

![多轮记忆演示](img_memory.png)

### 3️⃣ WiFi 密码查询演示
知识库不仅可以存制度，还能存日常信息。

> **👤 用户**：公司的WiFi密码是多少？
> 
> **🤖 AI**：公司的 WiFi 密码是 xingchen888。

![WiFi密码演示](wifi.png)

---

## 🛠️ 技术架构解析

| 模块 | 技术选型 | 职责说明 |
| :--- | :--- | :--- |
| **大模型** | 通义千问 (qwen4-max) | 负责语义理解与最终答案生成 |
| **开发框架** | LangChain | 串联文档解析、检索、对话记忆等全链路 |
| **向量数据库** | Chroma | 存储文档向量，提供高效的相似度检索 |
| **后端服务** | FastAPI + Uvicorn | 提供高性能的 RESTful API 及流式接口 |
| **前端交互** | Streamlit | 快速构建可视化的聊天交互界面 |
| **工程部署** | Docker | 提供环境隔离与一键部署能力 |

### 🔍 核心 RAG 检索链路
1. **文档解析**：`PyPDFLoader` / `Docx2txtLoader` 加载文档。
2. **文本切片**：`RecursiveCharacterTextSplitter` 切块（Chunk size=500, overlap=50）。
3. **向量化**：`DashScopeEmbeddings` 将文本转为高维向量。
4. **检索召回**：从 Chroma 中召回 Top-3 相关片段。
5. **生成回答**：大模型基于召回的上下文与 Prompt 约束生成最终结果。

---

## 🚀 快速启动指南

如果你想在本地运行此项目，请按以下步骤操作：

```bash
# 1. 安装依赖包
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple

# 2. 配置 API Key (在根目录创建 .env 文件)
# DASHSCOPE_API_KEY=sk-你的阿里云百炼Key

# 3. 启动 FastAPI 后端 (终端1)
uvicorn main:app --reload

# 4. 启动 Streamlit 前端 (终端2)
streamlit run app.py
浏览器访问 http://localhost:8501 即可体验。

text

---

### 🚀 最后一步：上传到 GitHub

1. 改好图片名字，粘贴好 `demo.md` 的内容。
2. 打开 PyCharm 终端，把新的图片和 `demo.md` 传上去：
   ```bash
   git add .
   git commit -m "update demo.md with all screenshots"
   git push