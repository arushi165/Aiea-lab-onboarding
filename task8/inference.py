def _parse_parent_facts(kb_text: str):
    parents = set()
    for line in kb_text.splitlines():
        line = line.strip()
        if not line or line.startswith("%"):
            continue
        if not line.startswith("parent("):
            continue
        inside = line[line.index("(") + 1 : line.index(")")]
        args = [a.strip() for a in inside.split(",")]
        if len(args) == 2:
            parents.add((args[0], args[1]))
    return parents


def _dfs_ancestor(current, target, parents, path, visited_edges):
    if current == target:
        return True, path
    for p, c in parents:
        if p == current and (p, c) not in visited_edges:
            visited_edges.add((p, c))
            ok, new_path = _dfs_ancestor(c, target, parents, path + [c], visited_edges)
            if ok:
                return True, new_path
    return False, None


def _prove_ancestor(x, y, parents):
    visited_edges = set()
    return _dfs_ancestor(x, y, parents, [x], visited_edges)


def run_inference(prolog_query: str, kb_text: str):
    q = prolog_query.strip()
    if q.endswith("."):
        q = q[:-1].strip()
    if not q.startswith("ancestor(") or not q.endswith(")"):
        return False, "Query is not of the expected form ancestor(a,b)."
    inside = q[q.index("(") + 1 : q.rindex(")")]
    parts = [p.strip() for p in inside.split(",")]
    if len(parts) != 2:
        return False, "Could not parse arguments to ancestor/2."
    x, y = parts
    parents = _parse_parent_facts(kb_text)
    ok, path = _prove_ancestor(x, y, parents)
    if not ok or path is None or len(path) < 2:
        trace_lines = []
        trace_lines.append(f"Goal: ancestor({x},{y}).")
        trace_lines.append("Search:")
        for p, c in sorted(parents):
            trace_lines.append(f"  Fact: parent({p},{c}).")
        trace_lines.append(f"No chain of parent/2 facts connects {x} to {y}.")
        trace_lines.append(f"Therefore ancestor({x},{y}) cannot be proven from this KB.")
        return False, "\n".join(trace_lines)
    trace_lines = []
    trace_lines.append(f"Goal: ancestor({x},{y}).")
    trace_lines.append("We use the following parent/2 facts:")
    for u, v in zip(path, path[1:]):
        trace_lines.append(f"  Fact: parent({u},{v}).")
    if len(path) == 2:
        trace_lines.append("By rule ancestor(X,Y) :- parent(X,Y).")
    else:
        trace_lines.append("First, from the last edge we get the base ancestor fact using ancestor(X,Y) :- parent(X,Y).")
        trace_lines.append("Then we repeatedly apply ancestor(X,Y) :- parent(X,Z), ancestor(Z,Y) backwards along the path.")
    trace_lines.append(f"Therefore ancestor({x},{y}) holds.")
    return True, "\n".join(trace_lines)
