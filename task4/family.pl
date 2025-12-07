parent(john, mary).
parent(john, kevin).
parent(susan, mary).
parent(susan, kevin).

parent(mary, alice).
parent(mary, bob).
parent(paul, alice).
parent(paul, bob).

male(john).
male(kevin).
male(bob).
male(paul).

female(susan).
female(mary).
female(alice).

grandparent(X, Y) :- parent(X, Z), parent(Z, Y).
