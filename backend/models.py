from pydantic import BaseModel, Field
from typing import List, Dict, Optional

class QueryRequest(BaseModel):
    space_id: str = Field(..., description="ID/slug пространства")
    query: str

class QueryResponse(BaseModel):
    space_id: str
    space_name: str
    answer: str
    meta: Dict = {}

class AnalysisRequest(BaseModel):
    space_ids: Optional[List[str]] = None  # если None, берём все
    patient_context: str

class AnalysisResponse(BaseModel):
    results: List[QueryResponse]
    summary: str
