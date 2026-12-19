
def _ranked(chunks, threshold):
    qualifying = [c for c in chunks if c["score"] >= threshold]
    return sorted(qualifying, key=lambda c: (-c["score"], c["doc"]))


def select_chunks(chunks, threshold):
    """Return the doc ids of chunks whose score >= threshold, ranked by score
    descending then doc id ascending. Empty list if none qualify."""
    return [c["doc"] for c in _ranked(chunks, threshold)]


def build_answer(chunks, threshold):
    """Assemble a grounded answer with [n] citations, or abstain when the best
    chunk scores below threshold."""
    if not chunks or max(c["score"] for c in chunks) < threshold:
        return "ABSTAIN: insufficient evidence"
    parts = [f"{c['text']} [{i}]" for i, c in enumerate(_ranked(chunks, threshold), start=1)]
    return " ".join(parts)
