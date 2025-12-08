def parse_fact(line: str):
    name = line[:line.index("(")]
    args = line[line.index("(")+1:line.index(")")].split(",")
    return name.strip(), [a.strip() for a in args]

def load_kb_from_string(kb: str):
    facts = []
    for line in kb.split("\n"):
        line = line.strip().rstrip(".")
        if not line:
            continue
        if ":-" in line:
            continue
        facts.append(line)
    return facts

def build_graph_from_facts(facts):
    graph = {}
    for f in facts:
        name, args = parse_fact(f)
        if name == "parent":
            x, y = args
            graph.setdefault(x, []).append(y)
    return graph

def dfs_path(graph, current, target, path):
    if current == target:
        return path
    for child in graph.get(current, []):
        if child in path:
            continue
        new_path = dfs_path(graph, child, target, path + [child])
        if new_path is not None:
            return new_path
    return None

def run_inference(state: dict) -> dict:
    kb = state.get("kb", "")
    query = state.get("query", "")

    facts = load_kb_from_string(kb)
    graph = build_graph_from_facts(facts)

    inside = query[query.index("(")+1:query.index(")")]
    args = [x.strip() for x in inside.split(",")]
    if len(args) != 2:
        state["result"] = False
        state["trace"] = f"Unsupported query format: {query}"
        return state

    x, y = args
    path = dfs_path(graph, x, y, [x])

    if path is None or len(path) == 1:
        state["result"] = False
        state["trace"] = f"No ancestor path found from {x} to {y}."
        return state

    edges = list(zip(path[:-1], path[1:]))

    lines = [f"Goal: ancestor({x},{y}).", "Found path using parent/2 facts:"]
    for a, b in edges:
        lines.append(f"  parent({a},{b}).")
    lines.append(f"Therefore, ancestor({x},{y}) holds by recursive application of ancestor/2.")
    trace = "\n".join(lines)

    state["result"] = True
    state["trace"] = trace
    return state
