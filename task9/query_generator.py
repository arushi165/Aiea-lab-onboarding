from langchain_openai import ChatOpenAI

llm_q = ChatOpenAI(model="gpt-4o-mini", temperature=0)

def clean_query(text: str) -> str:
    text = text.strip()
    if "```" in text:
        text = text.replace("```prolog", "").replace("```", "").strip()
    return text.splitlines()[0].strip()

def generate_query(state: dict) -> dict:
    question = state["question"]
    prompt = f"""
You convert natural language questions about a family tree
into a single Prolog-style query using ONLY the predicate ancestor/2.

Rules:
- Output exactly one query ending with a period.
- Use lowercase constants, e.g., john, mary, susan, emma.
- Do NOT include explanations or code fences.
- Examples:
  Q: Is John an ancestor of Alice?
  A: ancestor(john, alice).
  Q: Is Susan an ancestor of Emma?
  A: ancestor(susan, emma).

Question:
{question}
"""
    res = llm_q.invoke(prompt)
    query = clean_query(res.content)
    state["query"] = query
    return state