from langchain_openai import ChatOpenAI

llm_judge = ChatOpenAI(model="gpt-4o-mini", temperature=0)

def judge_relevance(state: dict) -> dict:
    question = state.get("question", "")
    kb = state.get("kb", "")

    prompt = f"""
You are a relevance judge.

QUESTION:
{question}

KNOWLEDGE BASE:
{kb}

Is this knowledge base relevant to answering the question?
Answer with exactly one word: RELEVANT or IRRELEVANT.
"""
    res = llm_judge.invoke(prompt)
    decision = res.content.strip().upper()
    if "IRRELEVANT" in decision:
        state["relevance"] = "IRRELEVANT"
    else:
        state["relevance"] = "RELEVANT"
    return state