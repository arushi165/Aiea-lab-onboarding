from langchain_openai import ChatOpenAI

llm_refine = ChatOpenAI(model="gpt-4o-mini", temperature=0)

def refine(state: dict) -> dict:
    question = state.get("question", "")
    query = state.get("query", "")
    raw_trace = state.get("trace", "")
    result = state.get("result", False)

    prompt = f"""
You are an explanation generator.

QUESTION:
{question}

LOGIC QUERY:
{query}

RAW TRACE:
{raw_trace}

The result of the query is: {result}.

Rewrite the reasoning in a clear, short paragraph that explains
why the answer is True or False, referencing the ancestor chain if it exists.
"""
    res = llm_refine.invoke(prompt)
    final_trace = res.content.strip()
    state["final_trace"] = final_trace
    return state