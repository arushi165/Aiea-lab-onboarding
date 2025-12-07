from pyDatalog import pyDatalog

pyDatalog.create_terms('parent, grandparent, male, female, X, Y, Z')

+parent('john', 'mary')
+parent('mary', 'alice')
+male('john')
+female('mary')
+female('alice')

grandparent(X, Y) <= parent(X, Z) & parent(Z, Y)

print("Query: parent(john, mary)")
print(parent('john', 'mary'))

print("\nQuery: grandparent(john, alice)")
print(grandparent('john', 'alice'))

print("\nQuery: male(X)")
print(male(X))

print("\nQuery: grandparent(X, bob)")
print(grandparent(X, 'bob'))
