def score_backlog(items):
    """Rank backlog items by round(value / effort, 2), highest first.

    Items with effort <= 0 are skipped. Ties are broken by id ascending.
    """
    scored = []
    for item in items:
        effort = item["effort"]
        if effort <= 0:
            continue
        scored.append((item["id"], round(item["value"] / effort, 2)))
    return sorted(scored, key=lambda pair: (-pair[1], pair[0]))


def validate_user_story(story):
    """True only for 'As a <role>, I want <goal>, so that <benefit>'."""
    if not isinstance(story, str) or not story.strip():
        return False
    if not story.startswith("As a "):
        return False
    rest = story[len("As a "):]
    if ", I want " not in rest:
        return False
    role, rest = rest.split(", I want ", 1)
    if ", so that " not in rest:
        return False
    goal, benefit = rest.split(", so that ", 1)
    return all(part.strip() for part in (role, goal, benefit))
