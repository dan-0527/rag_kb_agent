import os
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_classic.chains import RetrievalQA
from langchain_classic.memory import ConversationBufferMemory

PROMPT = PromptTemplate(
    template="""你是一个专业的企业知识库助手。请严格根据以下上下文回答用户问题。
如果上下文中没有答案，请直接回答“根据现有知识库无法回答”，严禁编造。

要求：
1. 回答必须直接、简练，千万不要复述与用户问题无关的内容。
2. 尽可能用一句话或分点作答。

上下文：
{context}

问题：{question}
""",
    input_variables=["context", "question"]
)


def build_qa_chain(vectorstore):
    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

    llm = ChatOpenAI(
        api_key=os.getenv("DASHSCOPE_API_KEY"),
        base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
        model="qwen4-max",
        temperature=0.1,
        streaming=True  # <--- 开启流式输出
    )

    memory = ConversationBufferMemory(
        memory_key="chat_history",
        return_messages=True,
        output_key="result"
    )

    qa = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=retriever,
        return_source_documents=True,
        chain_type_kwargs={"prompt": PROMPT},
        memory=memory
    )

    return qa