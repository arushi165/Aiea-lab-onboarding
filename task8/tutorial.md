# Tutorial: LangChain + Logical Inference (LINC-Style) Pipeline

---

## 1. Project Structure

task8/
│── main.py
│── langchain_chain.py
│── retriever.py
│── inference.py
│── knowledge_base.txt

yaml
Copy code

- **main.py** — Runs the pipeline end-to-end
- **langchain_chain.py** — Converts natural language → Prolog query using LangChain
- **retriever.py** — Loads the KB and exposes it as a retriever (RAG)
- **inference.py** — Performs symbolic ancestor reasoning and returns a trace
- **knowledge_base.txt** — Contains facts + rules used for inference

---

## 2. Running the System

Install dependencies:

```bash
pip3 install langchain langchain-openai langchain-community
Set your OpenAI API key:

bash
Copy code
OPENAI_API_KEY="YOUR_KEY"
Run the system:

bash
Copy code
python3 main.py
Example output:

vbnet
Copy code
Question: Is John an ancestor of Alice?
Query: ancestor(john, alice).

Result: True
Trace:
Goal: ancestor(john,alice).
Fact: parent(john,mary).
Fact: parent(mary,alice).
Therefore ancestor(john,alice).
This demonstrates the full NL → Query → Retrieval → Logical Inference → Trace pipeline.

3. How the Pipeline Works
Step 1 — Natural Language → Prolog Query
langchain_chain.py prompts the LLM to convert arbitrary questions into a structured Prolog-style query such as:

scss
Copy code
ancestor(john, alice).
Rules enforced by the prompt:

Only use the predicate ancestor/2.

No code blocks.

Variable queries produce something like ancestor(X, mary).

Step 2 — Retrieval (RAG)
retriever.py loads knowledge_base.txt and returns the facts/rules that should condition inference.
This simulates grounding the LLM in external information instead of memorized knowledge.

Step 3 — Symbolic Logical Inference
inference.py implements a recursive ancestor evaluator:

scss
Copy code
ancestor(X,Y) :- parent(X,Y).
ancestor(X,Y) :- parent(X,Z), ancestor(Z,Y).
Given a query like ancestor(susan, emma)., the engine:

Parses the query

Walks the parent graph

Generates a human-readable trace

Returns TRUE or FALSE

Example trace:

css
Copy code
Goal: ancestor(susan,emma).
Fact: parent(susan,anna).
Fact: parent(anna,david).
Fact: parent(david,emma).
Therefore ancestor(susan,emma) holds.

4. Knowledge Base Format
Example contents of knowledge_base.txt:

scss
Copy code
parent(susan, john).
parent(john, mary).
parent(mary, alice).

ancestor(X,Y) :- parent(X,Y).
ancestor(X,Y) :- parent(X,Z), ancestor(Z,Y).
You can expand this with:

More relations (grandparent, sibling)

