

import math


def cosine_similarity(a, b):
    # Calculate the dot product
    dot_product = sum(x * y for x, y in zip(a, b))

    # Calculate vector magnitudes
    magnitude_a = math.sqrt(sum(x ** 2 for x in a))
    magnitude_b = math.sqrt(sum(y ** 2 for y in b))

    # Handle zero vectors
    if magnitude_a == 0 or magnitude_b == 0:
        return 0.0

    # Calculate cosine similarity
    similarity = dot_product / (magnitude_a * magnitude_b)

    return round(similarity, 2)


def top_k_docs(query_vec, docs, k):
    scores = []

    # Calculate similarity for each document
    for doc_id, vector in docs.items():
        similarity = cosine_similarity(query_vec, vector)
        scores.append((doc_id, similarity))

    # Sort by similarity descending,
    # then document ID ascending
    scores.sort(key=lambda x: (-x[1], x[0]))

    # Return the top k document IDs
    return [doc_id for doc_id, score in scores[:k]]
