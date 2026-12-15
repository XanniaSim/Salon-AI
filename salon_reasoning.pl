:- consult('customer_facts.pl').

% Service recommendation rules
recommended(Customer, deep_conditioning) :-
    customer(Customer, _, dry, _).
    
recommended(Customer, protein_treatment) :-
    customer(Customer, _, damaged, _).
    
recommended(Customer, braids) :-
    customer(Customer, coily, healthy, _).
    
recommended(Customer, haircut) :-
    customer(Customer, _, _, _). 
    
% Budget constraint
affordable(Customer, Service) :-
    customer(Customer, _, _, Budget),
    service(Service, Price, _),
    Price =< Budget.
    
% Valid recommendations
valid_recommendation(Customer, Service) :-
    recommended(Customer, Service),
    affordable(Customer, Service). 
    
% Stylist qualifications
suitable_stylist(Customer, Service, Stylist) :-
    valid_recommendation(Customer, Service),   
    qualified(Stylist, Service).
    
% Final recommendation
recommendation(Customer, Service, Stylist, Price, Duration) :-
    suitable_stylist(Customer, Service, Stylist),
    service(Service, Price, Duration).
    
% Cost optimization
best_service(Customer, Service, Price) :-
    setof(Cost-S,
        Duration^(valid_recommendation(Customer, S),
        service(S, Cost, Duration)),
        [Price-Service | _]).
