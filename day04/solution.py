OPERATORS = ("==", ">=", "<=")


def parse_requirement(line):
    line = line.strip()
    if not line or line.startswith("#"):
        return None
    # Find the earliest recognised operator in the line.
    best = None
    for op in OPERATORS:
        idx = line.find(op)
        if idx != -1 and (best is None or idx < best[0]):
            best = (idx, op)
    if best is None:
        return (line, "", "")
    idx, op = best
    name = line[:idx].strip()
    version = line[idx + len(op):].strip()
    return (name, op, version)


def find_unpinned(lines):
    names = []
    for line in lines:
        parsed = parse_requirement(line)
        if parsed is None:
            continue
        name, op, _ = parsed
        if op != "==":
            names.append(name)
    return sorted(names)


def resolve_versions(lines):
    pinned = []
    for line in lines:
        parsed = parse_requirement(line)
        if parsed is None:
            continue
        name, op, version = parsed
        if op == "==":
            pinned.append((name, version))
    return sorted(pinned)
