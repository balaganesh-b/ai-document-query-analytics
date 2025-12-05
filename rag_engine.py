import os
from typing import List, Optional

from dotenv import load_dotenv

from langchain.vectorstores import Chroma
from langchain.embeddings import OpenAIEmbeddings
from langchain.chat_models import ChatOpenAI
from langchain.chains import RetrievalQA
from langchain.docstore.document import Document

load_dotenv()

VECTOR_DIR = "chroma_store"

def _get_embeddings() -> OpenAIEmbeddings:
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY is not set")
    return OpenAIEmbeddings(openai_api_key=api_key)

def _get_llm() -> ChatOpenAI:
    model_name = os.getenv("MODEL_NAME", "gpt-4.1-mini")
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY is not set")
    return ChatOpenAI(model=model_name, temperature=0.2, api_key=api_key)

def get_vector_store() -> Chroma:
    embeddings = _get_embeddings()
    vs = Chroma(
        collection_name="docs",
        embedding_function=embeddings,
        persist_directory=VECTOR_DIR,
    )
    return vs

def index_texts(texts: List[str], metadatas: Optional[List[dict]] = None) -> int:
    docs = [
        Document(page_content=texts[i], metadata=(metadatas[i] if metadatas else {}))
        for i in range(len(texts))
    ]
    vs = get_vector_store()
    vs.add_documents(docs)
    vs.persist()
    return len(docs)

def answer_query(query: str) -> str:
    vs = get_vector_store()
    llm = _get_llm()
    retriever = vs.as_retriever(search_kwargs={"k": 4})
    qa = RetrievalQA.from_chain_type(
        llm=llm,
        retriever=retriever,
        chain_type="stuff",
    )
    result = qa({"query": query})
    return result["result"]
