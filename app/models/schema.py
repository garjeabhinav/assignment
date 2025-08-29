from pydantic import BaseModel, Field
from typing import List, Optional, Literal
from datetime import date

class ReviewIn(BaseModel):
    review_id: str
    date: date
    rating: int = Field(ge=1, le=5)
    text: str

class Insight(BaseModel):
    review_id: str
    date: date
    rating: int
    sentiment: Literal["positive", "negative", "neutral", "mixed"]
    sentiment_score: float
    topics: List[str]
    positive_points: List[str]
    negative_points: List[str]
    problems: List[str]
    suggestions: List[str]
    key_terms: List[str]

class ReviewBatchIn(BaseModel):
    reviews: List[ReviewIn]

class AnalyzeResponse(BaseModel):
    insights: List[Insight]
