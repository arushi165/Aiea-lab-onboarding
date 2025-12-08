from langchain_openai import ChatOpenAI
from retriever import load_kb_text

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)


def _normalize_query(text: str) -> str:
    q = text.strip()
    if "```" in q:
        parts = q.split("```")
        q = parts[-1].strip()
    lines = [l.strip() for l in q.splitlines() if l.strip()]
    if not lines:
        return ""
    q = lines[-1]
    if q.lower().startswith("prolog:"):
        q = q.split(":", 1)[1].strip()
    if q.lower().startswith("answer:"):
        q = q.split(":", 1)[1].strip()
    if q.endswith(";"):
        q = q[:-1].strip()
    if not q.endswith("."):
        q = q + "."
    return q


def run_chain(question: str):
    kb_text = load_kb_text()
    prompt = f"""
You are the semantic parser module of a neurosymbolic reasoning system similar to LINC.
Your only job is to convert a natural-language yes/no question about family relations into a SINGLE Prolog-style query.

Rules:
- Always output exactly one query using predicate ancestor/2.
- Both arguments must be concrete person names in lowercase (e.g., john, mary, alice, susan, anna, bob, carol, david, emma).
- The question will always be yes/no, so do NOT introduce variables like X or Y.
- Do not include any explanations, code fences, or extra text.
- End the query with a period.

Examples:
Question: Is John an ancestor of Alice?
Prolog: ancestor(john, alice).

Question: Is Susan an ancestor of Emma?
Prolog: ancestor(susan, emma).

Now convert this question into exactly one Prolog query:

Question: {question}

Return only the Prolog query.
"""
    result = llm.invoke(prompt)
    query = _normalize_query(result.content)
    return query, kb_text
