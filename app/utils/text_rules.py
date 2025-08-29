import re
from typing import Dict, List

TOPIC_KEYWORDS: Dict[str, List[str]] = {
    "delivery": ["delivery", "late", "on time", "rider", "courier", "arrived", "delay"],
    "discounts": ["discount", "coupon", "promo", "offer", "cashback", "saved"],
    "search":   ["search", "results", "relevant", "filter", "algorithm"],
    "support":  ["support", "help", "response", "ticket", "customer care"],
    "app_ui":   ["ui", "user interface", "design", "navigation", "screen", "layout"],
    "checkout": ["checkout", "payment", "cart", "upi", "netbanking"],
    "quality":  ["quality", "fresh", "hot", "cold", "damaged", "broken"],
    "performance": ["crash", "slow", "bug", "lag", "freeze", "loading"]
}

PROBLEM_PATTERNS = [
    r"\b(late|delayed|delay)\b",
    r"\b(missing|lost)\b",
    r"\b(crash|crashed|freez(e|ing)|lag|bug)\b",
    r"\b(confusing|hard to (use|navigate)|difficult)\b",
    r"\birrelevant (results|search)\b",
    r"\b(no|not getting)\s*response\b",
    r"\b(payment|checkout)\s*(failed|error|issue|problem)\b",
]

SUGGESTION_PATTERNS = [
    r"\b(should|please|kindly)\b.*",
    r"\b(add|include|provide|enable)\b.*",
    r"\b(improve|make|fix|enhance|optimi[sz]e)\b.*",
    r"\b(consider|it would be better|would be great)\b.*",
]

POSITIVE_CLUES = [
    r"\b(love|like|great|excellent|awesome|best|polite|fast|fresh|hot|easy)\b"
]

NEGATIVE_CLUES = [
    r"\b(bad|poor|terrible|worst|annoying|frustrating|slow|late|missing)\b"
]

SENTENCE_SPLIT = re.compile(r"(?<=[.!?])\s+")
WORD_TOKEN = re.compile(r"[a-zA-Z][a-zA-Z\-']+")

def find_matches(patterns, text: str) -> List[str]:
    out = []
    for p in patterns:
        for m in re.finditer(p, text, flags=re.IGNORECASE):
            span = m.group(0)
            # Expand to sentence for readability
            sentence = SENTENCE_SPLIT.split(text)
            chosen = ""
            for s in sentence:
                if m.group(0).lower() in s.lower():
                    chosen = s.strip()
                    break
            out.append(chosen or span)
    # Deduplicate while preserving order
    seen = set()
    dedup = []
    for x in out:
        if x.lower() not in seen:
            dedup.append(x)
            seen.add(x.lower())
    return dedup
