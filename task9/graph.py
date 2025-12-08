from typing import TypedDict, Optional
from langgraph.graph import StateGraph, END

from query_generator import generate_query
from retriever import retrieve_kb
from relevance_judge import judge_relevance
from inference import run_inference
from refine_trace import refine

class GraphState(TypedDict, total=False):
    question: str
    query: Optional[str]
    kb: Optional[str]
    relevance: Optional[str]
    result: Optional[bool]
    trace: Optional[str]
    final_trace: Optional[str]

def build_graph():
    g = StateGraph(GraphState)

    g.add_node("generate_query", generate_query)
    g.add_node("retrieve_kb", retrieve_kb)
    g.add_node("judge_relevance", judge_relevance)
    g.add_node("run_inference", run_inference)
    g.add_node("refine_trace", refine)

    g.set_entry_point("generate_query")

    g.add_edge("generate_query", "retrieve_kb")
    g.add_edge("retrieve_kb", "judge_relevance")
    g.add_edge("judge_relevance", "run_inference")
    g.add_edge("run_inference", "refine_trace")
    g.add_edge("refine_trace", END)

    app = g.compile()
    return app