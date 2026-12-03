"""Optional FastAPI layer. Run: uvicorn api.main:app --reload"""
from typing import Optional

from fastapi import FastAPI
from pydantic import BaseModel, Field

from recommender import engine
from recommender.parser import parse_logs

app = FastAPI(title="Rule-Based Recommendation System", version="1.0.0")


class LogsRequest(BaseModel):
    logs: str = Field(..., description="Raw activity logs, one per line")
    user: Optional[str] = None
    n: int = Field(3, ge=1, le=50)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/analyze")
def analyze(req: LogsRequest):
    events = parse_logs(req.logs)
    fav = engine.favorite_category(events, req.user)
    return {
        "events_parsed": len(events),
        "view_counts": engine.view_counts(events, req.user),
        "favorite_category": {"category": fav[0], "score": fav[1]} if fav else None,
        "top_liked": engine.top_liked(events, req.n, req.user),
        "recommend_from": engine.recommend_category(events, req.user),
    }


@app.post("/recommend")
def recommend(req: LogsRequest):
    if not req.user:
        return {"error": "user is required"}
    events = parse_logs(req.logs)
    return {"user": req.user, "recommendations": engine.recommend_items(events, req.user, req.n)}
