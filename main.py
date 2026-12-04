import os
from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv
from fastapi.responses import StreamingResponse

load_dotenv()

from vector_store import load_vector_store
from qa_chain import build_qa_chain

app = FastAPI(title="企业私有知识库 Agent API")

print("正在加载本地向量库...")
vectorstore = load_vector_store()
print("🔥 当前向量库里的文档数量:", vectorstore._collection.count())

qa_chain = build_qa_chain(vectorstore)


class QuestionRequest(BaseModel):
    question: str


# --- 原有接口（非流式） ---
@app.post("/ask", tags=["知识库问答"], summary="普通问答")
def chat(request: QuestionRequest):
    user_query = str(request.question).strip()
    result = qa_chain({"query": user_query})
    sources = [{"source_file": doc.metadata.get("source", "未知"), "content_snippet": doc.page_content[:100]} for doc in
               result["source_documents"]]
    return {"code": 200, "answer": result["result"], "sources": sources}


# --- 新增接口（流式输出） ---
@app.post("/ask_stream", tags=["知识库问答"], summary="流式问答（打字机效果）")
def chat_stream(request: QuestionRequest):
    user_query = str(request.question).strip()

    def generate():
        # 调用链，stream 模式
        for chunk in qa_chain.stream({"query": user_query}):
            if "result" in chunk:
                yield chunk["result"]

    return StreamingResponse(generate(), media_type="text/event-stream")