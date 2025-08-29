import nltk
from nltk.sentiment import SentimentIntensityAnalyzer
from sklearn.feature_extraction.text import TfidfVectorizer
from typing import List, Dict, Tuple
import math
import os

from app.utils.text_rules import (
    TOPIC_KEYWORDS, PROBLEM_PATTERNS, SUGGESTION_PATTERNS,
    POSITIVE_CLUES, NEGATIVE_CLUES, WORD_TOKEN, SENTENCE_SPLIT, find_matches
)

# Ensure resources
try:
    nltk.data.find("sentiment/vader_lexicon.zip")
except LookupError:
    nltk.download("vader_lexicon")

sia = SentimentIntensityAnalyzer()

def normalize_whitespace(s: str) -> str:
    return " ".join(s.split())

def vader_sentiment_score(text: str) -> float:
    if not text.strip():
        return 0.0
    return float(sia.polarity_scores(text)["compound"])

def sentiment_label(score: float, rating: int) -> str:
    """
    Combine text score + rating:
    - Strongly positive if score > 0.4 or rating >= 4 and score >= 0
    - Strongly negative if score < -0.4 or rating <= 2 and score <= 0
    - Mixed if clues conflict
    - Neutral otherwise
    """
    pos = score > 0.4 or (rating >= 4 and score >= 0)
    neg = score < -0.4 or (rating <= 2 and score <= 0)
    if pos and neg:
        return "mixed"
    if pos:
        return "positive"
    if neg:
        return "negative"
    return "neutral"

def extract_key_terms(corpus: List[str], top_k: int = 8) -> List[str]:
    """
    Simple TF-IDF over single document (works fine for short texts).
    """
    vect = TfidfVectorizer(stop_words="english", ngram_range=(1,2), min_df=1)
    X = vect.fit_transform(corpus)
    scores = X.toarray().sum(axis=0)
    feats = vect.get_feature_names_out()
    ranked = sorted(zip(feats, scores), key=lambda x: x[1], reverse=True)
    return [w for w,_ in ranked[:top_k]]

def extract_topics(text: str) -> List[str]:
    text_l = text.lower()
    topics = []
    for topic, keywords in TOPIC_KEYWORDS.items():
        if any(k in text_l for k in keywords):
            topics.append(topic)
    # Dedup + stable order
    return list(dict.fromkeys(topics))

def split_positive_negative_points(text: str) -> Tuple[List[str], List[str]]:
    sentences = SENTENCE_SPLIT.split(text.strip())
    pos, neg = [], []
    for s in sentences:
        s_norm = s.strip()
        if not s_norm:
            continue
        if any(nltk.re.search(p, s_norm, flags=nltk.re.IGNORECASE) for p in POSITIVE_CLUES):
            pos.append(s_norm)
        if any(nltk.re.search(n, s_norm, flags=nltk.re.IGNORECASE) for n in NEGATIVE_CLUES):
            neg.append(s_norm)
    # Fallbacks: if empty, use polarity of sentence
    if not pos and not neg:
        for s in sentences:
            sc = vader_sentiment_score(s)
            if sc > 0.3:
                pos.append(s.strip())
            elif sc < -0.3:
                neg.append(s.strip())
    return (list(dict.fromkeys(pos)), list(dict.fromkeys(neg)))

def extract_problems(text: str) -> List[str]:
    return find_matches(PROBLEM_PATTERNS, text)

def extract_suggestions(text: str) -> List[str]:
    return find_matches(SUGGESTION_PATTERNS, text)
