import sqlite3


def category_counts(tickets):
    conn = sqlite3.connect(":memory:")
    try:
        conn.execute("CREATE TABLE tickets (id TEXT, category TEXT)")
        conn.executemany(
            "INSERT INTO tickets (id, category) VALUES (?, ?)",
            [(t.get("id"), t.get("category")) for t in tickets],
        )
        rows = conn.execute(
            "SELECT category, COUNT(*) AS n FROM tickets "
            "GROUP BY category ORDER BY n DESC, category ASC"
        ).fetchall()
    finally:
        conn.close()
    return [(category, count) for category, count in rows]


def top_category(tickets):
    counts = category_counts(tickets)
    if not counts:
        return None
    return counts[0][0]
