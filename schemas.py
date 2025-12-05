from pydantic import BaseModel
from typing import List

class DocsIn(BaseModel):
    texts: List[str]

class QueryIn(BaseModel):
    question: str

class AnswerOut(BaseModel):
    answer: str
