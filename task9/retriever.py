def retrieve_kb(state: dict) -> dict:
    with open("knowledge_base.txt", "r") as f:
        kb = f.read()
    state["kb"] = kb
    return state