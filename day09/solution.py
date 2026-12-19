import math
import re
from collections import Counter

CORPUS = [
    ("refund my payment please charge", "billing"),
    ("payment failed card charge declined", "billing"),
    ("where is my package shipping delay", "shipping"),
    ("package not delivered shipping late", "shipping"),
]


def tokenize(text):
    """Lowercase, split on non-alphanumeric characters; return list of tokens."""
    return [tok for tok in re.split(r"[^a-z0-9]+", text.lower()) if tok]


def tfidf(doc, corpus_texts):
    """Return {term: round(tf*idf, 4)} for terms in doc, terms sorted.
    tf = count/total_tokens; idf = log((1+N)/(1+df)) + 1 over corpus_texts."""
    tokens = tokenize(doc)
    if not tokens:
        return {}
    counts = Counter(tokens)
    total = len(tokens)
    n_docs = len(corpus_texts)
    corpus_sets = [set(tokenize(text)) for text in corpus_texts]
    result = {}
    for term in sorted(counts):
        df = sum(1 for s in corpus_sets if term in s)
        idf = math.log((1 + n_docs) / (1 + df)) + 1
        tf = counts[term] / total
        result[term] = round(tf * idf, 4)
    return result


def cosine(a, b):
    """Cosine similarity of two tf-idf dict vectors, round(.,4); 0.0 if either is empty."""
    if not a or not b:
        return 0.0
    dot = sum(a[t] * b[t] for t in a if t in b)
    norm_a = math.sqrt(sum(v * v for v in a.values()))
    norm_b = math.sqrt(sum(v * v for v in b.values()))
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return round(dot / (norm_a * norm_b), 4)


def classify(doc, labeled_corpus):
    """Nearest-centroid-style: return the label of the corpus text with the highest
    cosine similarity to doc; break ties by the alphabetically smallest label."""
    if not labeled_corpus:
        return None
    texts = [text for text, _ in labeled_corpus]
    doc_vec = tfidf(doc, texts)
    best_label = None
    best_score = None
    for text, label in labeled_corpus:
        score = cosine(doc_vec, tfidf(text, texts))
        if (
            best_score is None
            or score > best_score
            or (score == best_score and label < best_label)
        ):
            best_score = score
            best_label = label
    return best_label
