import streamlit as st
import requests

# 页面配置
st.set_page_config(page_title="企业私有知识库助手", page_icon="🤖")
st.title("🤖 企业私有知识库助手")
st.markdown("基于 LangChain + RAG + 通义千问 构建")

# 初始化历史对话
if "messages" not in st.session_state:
    st.session_state.messages = []

# 渲染历史消息
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 用户输入框
if prompt := st.chat_input("请向知识库提问（例如：公司的年假有几天？）"):
    # 1. 把用户问题显示在界面上
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 2. 发送请求给 FastAPI 后端
    with st.chat_message("assistant"):
        with st.spinner("思考中..."):
            try:
                # 注意：如果你的 FastAPI 开在别的端口，这里要改
                response = requests.post(
                    "http://127.0.0.1:8000/ask",
                    json={"question": prompt}
                )
                res_data = response.json()
                answer = res_data.get("answer", "服务出错了")
                sources = res_data.get("sources", [])

                # 展示回答
                st.markdown(answer)

                # 展示溯源信息
                if sources:
                    with st.expander("📚 查看引用来源"):
                        for i, src in enumerate(sources):
                            st.info(f"**来源文件:** {src['source_file']}\n\n**原文片段:** {src['content_snippet']}...")

                # 保存到历史
                st.session_state.messages.append({"role": "assistant", "content": answer})

            except Exception as e:
                st.error(f"连接后端失败，请确保 uvicorn 服务正在运行。报错：{e}")