from dotenv import load_dotenv
load_dotenv()

from langchain_chain import run_chain
from inference import run_inference

questions = [
    "Is John an ancestor of Alice?",
    "Is Susan an ancestor of Emma?",
    "Is Mary an ancestor of Emma?"
]


def run_demo():
    for q in questions:
        print()
        print(f"Question: {q}")
        prolog_query, kb_text = run_chain(q)
        print(f"Query: {prolog_query}")
        print("\nRetrieved KB:\n")
        print(kb_text)
        result, trace = run_inference(prolog_query, kb_text)
        print("\nTrace:\n")
        print(trace)
        print("\nResult:", result)


if __name__ == "__main__":
    run_demo()
