import copy

SAMPLE_RUNS = [
    {"run_id": 1, "params": {"C": 0.1}, "metrics": {"f1": 0.71, "loss": 0.44}},
    {"run_id": 2, "params": {"C": 1.0}, "metrics": {"f1": 0.83, "loss": 0.30}},
    {"run_id": 3, "params": {"C": 2.0}, "metrics": {"f1": 0.83, "loss": 0.25}},
    {"run_id": 4, "params": {"C": 5.0}, "metrics": {"loss": 0.22}},
]


def record_run(store, params, metrics):
    """Append a run (run_id = len(store)+1) with copies of params/metrics; return run_id."""
    run_id = len(store) + 1
    store.append({
        "run_id": run_id,
        "params": copy.deepcopy(dict(params or {})),
        "metrics": copy.deepcopy(dict(metrics or {})),
    })
    return run_id


def best_run(store, metric, mode="max"):
    """Return run_id of the run optimizing `metric` (mode 'max' or 'min'),
    breaking ties by smallest run_id. Return -1 if no run has the metric."""
    best_id = -1
    best_value = None
    for run in store:
        metrics = run.get("metrics") or {}
        if metric not in metrics:
            continue
        value = metrics[metric]
        run_id = run["run_id"]
        if best_value is None:
            better = True
        elif mode == "min":
            better = value < best_value or (value == best_value and run_id < best_id)
        else:
            better = value > best_value or (value == best_value and run_id < best_id)
        if better:
            best_value = value
            best_id = run_id
    return best_id


def get_metric(store, run_id, metric):
    """Return round(metric value, 2) for run_id, or None if the run is absent."""
    for run in store:
        if run.get("run_id") == run_id:
            metrics = run.get("metrics") or {}
            if metric not in metrics or metrics[metric] is None:
                return None
            return round(metrics[metric], 2)
    return None
