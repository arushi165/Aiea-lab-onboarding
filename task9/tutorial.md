# Task 9 Tutorial — LangGraph Logical Inference Engine

---

## 1. Installation

Install required libraries:

```bash
pip3 install langchain langchain-openai langgraph pydantic
Set your OpenAI key:

bash
Copy code
export OPENAI_API_KEY="your_key_here"
2. Project Structure
Your folder should contain:

css
Copy code
task9/
│── main.py
│── graph.py
│── kb.txt
│── query_gen.py
│── retriever.py
│── relevance_judge.py
│── inference_engine.py
│── refine_trace.py
│── state_schema.py
│── task9_tutorial.md
3. Running the System
Run:

bash
Copy code
python3 main.py
This will output for each question:

The LLM-generated Prolog query

Retrieved KB content

Relevance judgment (RELEVANT / NOT RELEVANT)

Symbolic inference result (True / False)

A raw logical trace showing deduction steps

A refined explanation

4. How the System Works
Step 1 — Query Generation
The LLM converts natural English into a Prolog query using only ancestor/2.

Example:

scss
Copy code
"Is John an ancestor of Alice?" → ancestor(john,alice).
Step 2 — RAG Retrieval
The retriever loads the Prolog KB containing:

10–20 family facts

5–10 rules (parent, mother, ancestor, sibling, etc.)

Step 3 — Relevance Judge
LangGraph calls an LLM to verify whether the retrieved KB is relevant.

The node returns:

nginx
Copy code
RELEVANT
(Always true for this assignment.)

Step 4 — Symbolic Inference Engine
A DFS-based logic engine searches for ancestor chains:

Example trace:

css
Copy code
Goal: ancestor(john,alice).
parent(john,mary).
parent(mary,alice).
Result: True

Step 5 — Trace Refinement
The refinement node uses an LLM to convert the raw trace into natural language:

vbnet
Copy code
John is an ancestor of Alice because he is Mary's parent, and Mary is Alice's parent.
5. Sample Output
yaml
Copy code
==============================
QUESTION: Is John an ancestor of Alice?

Prolog Query: ancestor(john, alice).

Relevance Judgment: RELEVANT

Result: True

Raw Trace:
 Goal: ancestor(john,alice).
 parent(john,mary).
 parent(mary,alice).

Refined Explanation:
 John is an ancestor of Alice because John is the parent of Mary, and Mary is the parent of Alice.
==============================