import json

SCHEMA = {"category": "str", "priority": "int", "escalate": "bool"}

GOOD = '{"category": "billing", "priority": 4, "escalate": true}'
BAD_TYPE = '{"category": "billing", "priority": "high", "escalate": true}'
MISSING = '{"category": "billing", "escalate": true}'
MALFORMED = '{"category": "billing", "priority": 4,'


def parse_json(text):
    """Return the parsed dict, or None if text is not valid JSON or not an object."""
    try:
        value = json.loads(text)
    except (TypeError, ValueError):
        return None
    return value if isinstance(value, dict) else None


def _type_ok(value, expected):
    if expected == "str":
        return isinstance(value, str)
    if expected == "bool":
        return isinstance(value, bool)
    if expected == "int":
        return isinstance(value, int) and not isinstance(value, bool)
    if expected == "float":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if expected == "list":
        return isinstance(value, list)
    return False


def validate_output(text, schema):
    """Parse text; if invalid JSON/object return ['invalid_json']. Otherwise return a
    sorted list with 'missing:<field>' for absent fields and 'type:<field>' for wrong
    types. schema maps field -> one of 'str','int','float','bool','list'
    (bool is NOT a valid int/float)."""
    data = parse_json(text)
    if data is None:
        return ["invalid_json"]
    errors = []
    for field, expected in schema.items():
        if field not in data:
            errors.append(f"missing:{field}")
        elif not _type_ok(data[field], expected):
            errors.append(f"type:{field}")
    return sorted(errors)


def backoff_schedule(base, factor, retries, cap):
    """Return [round(min(cap, base*factor**i), 2) for i in range(retries)]."""
    return [round(min(cap, base * factor ** i), 2) for i in range(retries)]
