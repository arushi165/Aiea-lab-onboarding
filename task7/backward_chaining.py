import re
from collections import deque
import itertools

TOKEN_RE = re.compile(r"\s*([A-Za-z_][A-Za-z0-9_]*|'[^']*'|\(|\)|,|:-|\.)")

def tokenize(s):
    return [t for t in TOKEN_RE.findall(s) if t.strip()]

def is_var_name(tok):
    return tok[0].isupper()

def make_var(name):
    return ('var', name)

def make_const(name):
    return ('const', name)

def make_pred(name, args):
    return ('pred', name, args)

def parse_pred_from_tokens(tokens):
    name = tokens.popleft()
    tok = tokens.popleft()
    if tok != '(':
        raise ValueError("expected ( after predicate name")
    args = []
    while True:
        tok = tokens.popleft()
        if tok == ')':
            break
        if tok == ',':
            continue
        if is_var_name(tok):
            args.append(make_var(tok))
        else:
            args.append(make_const(tok))
    return make_pred(name, args)

def parse_rule_head(s):
    toks = deque(tokenize(s))
    return parse_pred_from_tokens(toks)

def parse_body(s):
    toks = deque(tokenize(s))
    preds = []
    while toks:
        tok = toks[0]
        if tok == ',':
            toks.popleft()
            continue
        preds.append(parse_pred_from_tokens(toks))
    return preds

def parse_kb_text(text):
    facts = []
    rules = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith('%') or line.startswith('#'):
            continue
        if not line.endswith('.'):
            raise ValueError("line missing period: " + line)
        line = line[:-1].strip()
        if ':-' in line:
            h, b = line.split(':-', 1)
            head = parse_rule_head(h.strip())
            body = parse_body(b.strip())
            rules.append((head, body))
        else:
            facts.append(parse_rule_head(line))
    return facts, rules

def load_kb(path="kb.txt"):
    with open(path, "r") as f:
        text = f.read()
    return parse_kb_text(text)

def term_to_str(t):
    k = t[0]
    if k == 'var':
        return t[1]
    if k == 'const':
        return t[1]
    if k == 'pred':
        return t[1] + "(" + ", ".join(term_to_str(a) for a in t[2]) + ")"

def apply_subst(term, subst):
    k = term[0]
    if k == 'var':
        name = term[1]
        if name in subst:
            return apply_subst(subst[name], subst)
        return term
    if k == 'const':
        return term
    return ('pred', term[1], [apply_subst(a, subst) for a in term[2]])

def unify_var(v, x, subst):
    name = v[1]
    if name in subst:
        return unify(apply_subst(subst[name], subst), x, subst)
    if x[0] == 'var' and x[1] in subst:
        return unify(v, apply_subst(subst[x[1]], subst), subst)
    new_subst = dict(subst)
    new_subst[name] = x
    return new_subst

def unify(x, y, subst):
    if subst is None:
        return None
    x = apply_subst(x, subst)
    y = apply_subst(y, subst)
    if x == y:
        return subst
    if x[0] == 'var':
        return unify_var(x, y, subst)
    if y[0] == 'var':
        return unify_var(y, x, subst)
    if x[0] == 'const' and y[0] == 'const':
        if x[1] == y[1]:
            return subst
        return None
    if x[0] == 'pred' and y[0] == 'pred':
        if x[1] != y[1] or len(x[2]) != len(y[2]):
            return None
        for a, b in zip(x[2], y[2]):
            subst = unify(a, b, subst)
            if subst is None:
                return None
        return subst
    return None

_counter = itertools.count()

def standardize_rule(rule):
    head, body = rule
    mapping = {}
    def std(t):
        k = t[0]
        if k == 'var':
            name = t[1]
            if name not in mapping:
                mapping[name] = f"{name}_{next(_counter)}"
            return ('var', mapping[name])
        if k == 'const':
            return t
        return ('pred', t[1], [std(a) for a in t[2]])
    return std(head), [std(b) for b in body]

def bc_or(kb, goal, subst):
    facts, rules = kb
    goal = apply_subst(goal, subst)
    for f in facts:
        if f[0] == 'pred' and goal[0] == 'pred' and f[1] == goal[1]:
            s2 = unify(goal, f, subst)
            if s2 is not None:
                yield s2
    for r in rules:
        head_std, body_std = standardize_rule(r)
        if head_std[0] == 'pred' and goal[0] == 'pred' and head_std[1] == goal[1]:
            s2 = unify(goal, head_std, subst)
            if s2 is not None:
                yield from bc_and(kb, body_std, s2)

def bc_and(kb, goals, subst):
    if subst is None:
        return
    if not goals:
        yield subst
        return
    first, rest = goals[0], goals[1:]
    for s2 in bc_or(kb, first, subst):
        yield from bc_and(kb, rest, s2)

def solve(kb, query):
    out = []
    for s in bc_or(kb, query, {}):
        out.append(s)
    return out

if __name__ == "__main__":
    facts, rules = load_kb("kb.txt")
    kb = (facts, rules)
    queries = [
        "parent(john, mary)",
        "ancestor(john, alice)",
        "ancestor(mary, X)",
        "ancestor(X, alice)"
    ]
    for q in queries:
        qt = parse_rule_head(q)
        print(f"\nQuery: {q}")
        sols = solve(kb, qt)
        if not sols:
            print("  No solutions.")
        else:
            for s in sols:
                nice = {k: term_to_str(v) for k, v in s.items()}
                print("  Solution:", nice)
