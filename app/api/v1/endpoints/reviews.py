from fastapi import APIRouter
from typing import List
from app.models.schema import ReviewIn, ReviewBatchIn, Insight, AnalyzeResponse
from app.services.pipeline import analyze_review, analyze_batch
from app.repositories.storage import save_insights, load_insights

router = APIRouter(tags=["reviews"])

@router.post("/reviews/analyze", response_model=AnalyzeResponse)
def analyze_single(review: ReviewIn):
    insight = analyze_review(review)
    save_insights([insight.model_dump()])
    return {"insights": [insight]}

@router.post("/reviews/batch", response_model=AnalyzeResponse)
def analyze_many(payload: ReviewBatchIn):
    insights = analyze_batch(payload.reviews)
    save_insights([i.model_dump() for i in insights])
    return {"insights": insights}

@router.get("/insights", response_model=AnalyzeResponse)
def get_all_insights():
    items = load_insights()
    # Convert dicts to Insight models for response validation
    insights = [Insight(**x) for x in items]
    return {"insights": insights}
