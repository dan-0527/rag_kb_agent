import os
from langchain_chroma import Chroma
from langchain_community.embeddings import DashScopeEmbeddings

def get_embeddings():
    return DashScopeEmbeddings(
        model="text-embedding-v2",
        dashscope_api_key=os.getenv("DASHSCOPE_API_KEY")
    )

def build_vector_store(chunks, persist_dir="./chroma_db"):
    vectordb = Chroma.from_documents(
        documents=chunks,
        embedding=get_embeddings(),
        persist_directory=persist_dir
    )
    print(f"✅ 向量库构建完成，共 {len(chunks)} 个片段")
    return vectordb

def load_vector_store(persist_dir="./chroma_db"):
    return Chroma(
        persist_directory=persist_dir,
        embedding_function=get_embeddings()
    )