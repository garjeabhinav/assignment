from typing import List
from app.models.schema import ReviewIn, Insight
from app.services.nlp import (
    vader_sentiment_score, sentiment_label, extract_topics,
    split_positive_negative_points, extract_problems, extract_suggestions,
    extract_key_terms, normalize_whitespace
)

def analyze_review(review: ReviewIn) -> Insight:
    text = normalize_whitespace(review.text)
    score = vader_sentiment_score(text)
    label = sentiment_label(score, review.rating)
    topics = extract_topics(text)
    pos_pts, neg_pts = split_positive_negative_points(text)
    problems = extract_problems(text)
    suggestions = extract_suggestions(text)
    key_terms = extract_key_terms([text], top_k=8)

    return Insight(
        review_id=review.review_id,
        date=review.date,
        rating=review.rating,
        sentiment=label,
        sentiment_score=round(score, 4),
        topics=topics,
        positive_points=pos_pts,
        negative_points=neg_pts,
        problems=problems,
        suggestions=suggestions,
        key_terms=key_terms
    )

def analyze_batch(reviews: List[ReviewIn]) -> List[Insight]:
    return [analyze_review(r) for r in reviews]
