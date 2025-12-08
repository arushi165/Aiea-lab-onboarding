from dotenv import load_dotenv
load_dotenv()

from graph import build_graph

app = build_graph()

def safe_get(d, key, default="N/A"):
    return d[key] if key in d else default

questions = [
    "Is John an ancestor of Alice?",
    "Is Susan an ancestor of Emma?",
    "Is Mary an ancestor of Emma?"
]

for q in questions:
    print("\n==============================")
    print("QUESTION:", q)

    out = app.invoke({"question": q})

    print("\nProlog Query:", safe_get(out, "query"))
    print("\nRelevance Judgment:", safe_get(out, "relevance"))
    print("\nResult:", safe_get(out, "result"))
    print("\nRaw Trace:\n", safe_get(out, "trace"))
    print("\nRefined Explanation:\n", safe_get(out, "final_trace"))
    print("==============================\n")