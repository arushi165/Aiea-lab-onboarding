from openai import OpenAI
from pyDatalog import pyDatalog
import os

# Load API key
from dotenv import load_dotenv
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# ---------------------------------------------
# Step 1: Convert natural language -> pyDatalog query
# ---------------------------------------------

def nl_to_pydatalog(nl_query):
    prompt = f"""
    Convert the following natural language question into a pyDatalog query.

    Only output the query itself. No explanation.

    Example:
    grandparent('john', X)

    Natural language question:
    "{nl_query}"
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content.strip()


# ---------------------------------------------
# Step 2: Load the Knowledge Base from Task 4
# ---------------------------------------------

pyDatalog.clear()

pyDatalog.create_terms('parent, grandparent, male, female, X, Y, Z, ancestor')

# Facts
+parent('john', 'mary')
+parent('mary', 'alice')
+parent('john', 'bob')

+male('john')
+female('mary')
+female('alice')

# Rules
grandparent(X, Y) <= parent(X, Z) & parent(Z, Y)
ancestor(X, Y) <= parent(X, Y)
ancestor(X, Y) <= parent(X, Z) & ancestor(Z, Y)

print("Knowledge Base Loaded.\n")

# ---------------------------------------------
# Step 3: Natural language question
# ---------------------------------------------

user_question = "Who are Mary's ancestors?"
print("Natural language question:", user_question)

prolog_query = nl_to_pydatalog(user_question)
print("\nLLM converted query:")
print(prolog_query)

# ---------------------------------------------
# Step 4: Run the query in pyDatalog
# ---------------------------------------------

print("\nRunning the query...\n")

try:
    result = eval(prolog_query)
    print("Result:")
    print(result)

except Exception as e:
    print("Error running query:", e)
