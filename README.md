# 📚 AI Document Query & Analytics Automation

Implements a simple **RAG (Retrieval-Augmented Generation)** pipeline:

- `POST /docs/index` – index text documents into **Chroma** vector store
- `POST /docs/query` – ask questions over indexed docs
- `GET /analytics/daily-summary` – get a brief summary, ideal for daily email via **n8n**

## 🚀 Run

```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\\Scripts\\activate

pip install -r requirements.txt
cp .env.example .env  # then add your API key
uvicorn app.main:app --reload
```

Docs: `http://localhost:8000/docs`
