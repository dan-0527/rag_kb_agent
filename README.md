把下面的内容全部复制进去（你可以把里面截图的地方换成你自己的截图）：

markdown
# 🤖 企业私有知识库问答 Agent (RAG + LangChain)

本项目是一个基于 **LangChain** 框架与 **通义千问 (Qwen)** 大模型的 RAG（检索增强生成）企业私有知识库智能问答 Agent。

旨在解决企业内部文档检索效率低、传统搜索无法理解语义的痛点。打通了“文档解析入库 -> 语义检索 -> 大模型生成 -> 溯源验证”全链路。

## ✨ 核心功能

- **📄 多格式文档解析**：支持 PDF 和 Word 文档的读取与智能切片（Chunking）。
- **🔍 向量化检索**：使用 DashScope Embedding 模型将文本向量化，并持久化存储至 **Chroma** 向量数据库。
- **🧠 防幻觉 Prompt 工程**：设计专属 Prompt 约束大模型，强制其基于上下文作答，并精简输出。
- **🔄 多轮对话记忆**：引入 `ConversationBufferMemory`，使 Agent 能结合历史上下文理解用户的追问意图。
- **📚 引用溯源功能**：回答中标注原文出处，前端可直接查看参考的文档片段，提升可信度。
- **⚡ 流式打字机效果**：采用 FastAPI 的 `StreamingResponse` 实现流式输出，配合 Streamlit 前端，提供丝滑的交互体验。
- **🛡️ 工程化与安全**：使用 `.env` 和系统环境变量双重管理 API Key，避免密钥泄露；提供 Dockerfile 实现一键部署。

## 🛠️ 技术栈

- **大模型框架**: LangChain
- **大语言模型**: 通义千问 (Qwen-Max) / OpenAI 兼容接口
- **向量数据库**: Chroma
- **后端服务**: FastAPI + Uvicorn
- **前端界面**: Streamlit
- **部署方案**: Docker

