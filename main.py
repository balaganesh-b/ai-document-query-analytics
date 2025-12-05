from fastapi import FastAPI
from app.schemas import DocsIn, QueryIn, AnswerOut
from app.rag_engine import index_texts, answer_query

app = FastAPI(
    title="AI Document Query & Analytics API",
    description="RAG-style document Q&A and daily summary endpoint for automation workflows.",
    version="1.0.0",
)

@app.get("/")
def root():
    return {"message": "AI Document Query & Analytics API is running"}

@app.post("/docs/index")
def index_docs(payload: DocsIn):
    count = index_texts(
        payload.texts,
        metadatas=[{"source": f"doc_{i}"} for i, _ in enumerate(payload.texts)],
    )
    return {"status": "ok", "indexed": count}

@app.post("/docs/query", response_model=AnswerOut)
def query_docs(payload: QueryIn):
    answer = answer_query(payload.question)
    return AnswerOut(answer=answer)

@app.get("/analytics/daily-summary", response_model=AnswerOut)
def daily_summary():
    question = "Summarize the most important insights across all available documents as a short daily brief."
    answer = answer_query(question)
    return AnswerOut(answer=answer)
