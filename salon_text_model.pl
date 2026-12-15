:- dynamic contains/2.

% Background knowledge
related_to(dry, conditioning).
related_to(dehydrated, dry).  
related_to(parched, dehydrated).
related_to(moistureless, parched).
related_to(brittle, moistureless).
related_to(trim, haircut).
related_to(cut, trim).
related_to(coloring, hair_coloring).

% Metagol learned rules
category(A, B) :-
    contains(A, C),
    category_1(C, B).
    
category_1(A, conditioning) :-
    related_to(A, conditioning).
    
category_1(A, B) :-
    related_to(A, C),
    category_1(C, B).
    
% Text classification
classify(Words, Result) :-
    retractall(contains(current_customer, _)),
    forall(member(W, Words),
        assertz(contains(current_customer, W))),
    (
        category(current_customer, conditioning)
        -> Result = conditioning
        ; Result = no_recommendation
    ),
    retractall(contains(current_customer, _)).
