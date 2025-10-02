from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List
from .models import QueryRequest, QueryResponse, AnalysisRequest, AnalysisResponse
from .settings import SPACES
from .adapters.perplexity import PerplexityAdapter
from .orchestrator import summarize
import anyio

app = FastAPI(title="Vet Spaces API", version="0.1.0")

# CORS для фронтенда
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # сузьте при желании
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

adapter = PerplexityAdapter()

@app.get("/api/spaces")
def list_spaces():
    return [{"id": k, "name": v} for k, v in SPACES.items()]

@app.post("/api/query", response_model=QueryResponse)
async def query_space(req: QueryRequest):
    if req.space_id not in SPACES:
        raise HTTPException(status_code=404, detail="Space not found")
    data = await adapter.ask_space(req.space_id, req.query)
    return QueryResponse(space_id=req.space_id, space_name=SPACES[req.space_id], answer=data["answer"], meta=data.get("meta", {}))

@app.post("/api/analysis", response_model=AnalysisResponse)
async def analysis(req: AnalysisRequest):
    space_ids: List[str] = req.space_ids or list(SPACES.keys())
    for s in space_ids:
        if s not in SPACES:
            raise HTTPException(status_code=404, detail=f"Unknown space: {s}")

    async def one(space_id: str):
        data = await adapter.ask_space(space_id, req.patient_context)
        return QueryResponse(space_id=space_id, space_name=SPACES[space_id], answer=data["answer"], meta=data.get("meta", {}))

    # Параллельное выполнение
    results = await anyio.gather(*[one(s) for s in space_ids])

    return AnalysisResponse(results=results, summary=summarize(results))
