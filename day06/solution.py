import heapq


def _all_nodes(deps):
    nodes = set(deps)
    for prereqs in deps.values():
        nodes.update(prereqs)
    return nodes


def _kahn(deps):
    nodes = _all_nodes(deps)
    indegree = {node: 0 for node in nodes}
    dependents = {node: [] for node in nodes}
    for task, prereqs in deps.items():
        for pre in set(prereqs):
            indegree[task] += 1
            dependents[pre].append(task)
    ready = [node for node in nodes if indegree[node] == 0]
    heapq.heapify(ready)
    order = []
    while ready:
        node = heapq.heappop(ready)
        order.append(node)
        for nxt in dependents[node]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                heapq.heappush(ready, nxt)
    return order, len(order) == len(nodes)


def has_cycle(deps):
    _, complete = _kahn(deps)
    return not complete


def topological_order(deps):
    order, complete = _kahn(deps)
    return order if complete else []


def count_retries(runs):
    return int(sum(max(0, run.get("attempts", 0) - 1) for run in runs))
