% Customer facts
:- consult('customer_facts.pl').

% Service facts: name, price, duration
service(deep_conditioning, 65, 60).   
service(protein_treatment, 85, 60).
service(haircut, 40, 45).
service(hair_coloring, 120, 120).
service(braids, 90, 120).

% Stylist qualifications
qualified(maria, deep_conditioning).
qualified(maria, protein_treatment).
qualified(ashley, haircut).
qualified(ashley, hair_coloring).
qualified(jasmine, braids).

% Stylist availability
available(maria, 10). 
available(ashley, 12).
available(jasmine, 14).

% Recommendation rules
recommended(C, deep_conditioning) :-
    customer(C, _, dry, _).
    
recommended(C, protein_treatment) :-
    customer(C, _, damaged, _).
    
recommended(C, braids) :-
    customer(C, coily, healthy, _).
    
% Budget constraint
affordable(C, S) :-
    customer(C, _, _, Budget),
    service(S, Price, _),
    Price =< Budget.
    
% Intelligent appointment recommendation
appointment(C, S, Stylist, Time) :-
    recommended(C, S),
    affordable(C, S), 
    qualified(Stylist, S),
    available(Stylist, Time).
    
% Find lowest-cost eligible recommendation
best_service(C, S, Stylist, Time, Price) :-
    setof(P-Service-Employee-Hour,
        Duration^(
            appointment(C, Service, Employee, Hour),
            service(Service, P, Duration)
        ),
        [Price-S-Stylist-Time | _]).
