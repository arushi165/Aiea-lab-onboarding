# **tutorial.md**

## **Introduction**

Linear Temporal Logic (LTL) is a formal language for describing how the state of a system changes over time. It extends ordinary propositional logic with temporal operators, allowing us to write statements about what must *eventually*, *always*, or *next* be true during the execution of a system.

LTL is widely used in:

- Hardware design and verification
- Concurrent and distributed systems
- Robotics and planning
- Safety-critical software

---

## **1. Core Idea**

A system is modeled as an infinite sequence of states:

s0 → s1 → s2 → s3 → ...

yaml
Copy code

LTL formulas describe constraints that must hold along this path.

Two major types of properties:

### **Safety**

"Something bad never happens."  
Example:  
`G ¬error` — error is never reached.

### **Liveness**

"Something good eventually happens."  
Example:  
`G (req → F ack)` — every request is eventually acknowledged.

---

## **2. Syntax of LTL**

LTL adds four fundamental temporal operators:

| Operator  | Meaning              | Example Meaning                  |
|----------|----------------------|----------------------------------|
| **G p**  | Globally (always)    | p must always hold               |
| **F p**  | Finally (eventually) | p must become true at some point |
| **X p**  | Next                 | p holds in the next state        |
| **p U q**| Until                | p must hold until q becomes true |

These can be combined with logical operators:

- `¬ p` (not)
- `p ∧ q` (and)
- `p → q` (implies)

---

## **3. Example LTL Formulas**

### **Mutual Exclusion**

G ¬(crit1 ∧ crit2)

css
Copy code

Processes 1 and 2 can never be in the critical section at the same time.

### **Eventual Response**

G (req → F grant)

sql
Copy code

Whenever a request happens, a grant eventually follows.

### **Hold-Until Rule**

G (req → (req U ack))

bash
Copy code

A request signal must stay high until it is acknowledged.

### **Invariant**

G safe

markdown
Copy code

The system is always in a safe state.

## **5. How to Use LTL in Practice**

Although LTL itself is just a logic, it is typically used with tools such as:

- **Model checkers** (NuSMV, SPIN, UPPAAL)
- **Runtime monitors**
- **Formal verification frameworks**
- **Synthesis tools**

A basic workflow:

1. **Model** the system as states and transitions  
2. **Write LTL formulas** describing desired properties  
3. **Run a model checker**  
4. **Interpret counterexamples** 

Example model-checker command (NuSMV):

LTLSPEC G (req -> F ack)

yaml
Copy code


---
