# Lane A. Frozen prediction 1

For any two finite nonempty equal-cardinality sets A,B in the integers, write n for their size. Put d = n minus the largest overlap of A and a translate of B. For any set C define its ordered three-deck T_C(u,v) = # {x in C with x+u and x+v in C}, including coincident points. Then

    sum_{u,v in Z} (T_A(u,v) - T_B(u,v))^2 >= 12 d^2.

For reflection B=-A this reads sum_s [r_{A-A}(s)^3 - r_{A+A}(s)^3] >= 6 d^2, using ordered multiplicities. Equality is possible. We do not predict equality classification.

Exploratory data: normalized sets in [0,16] for reflection (explore.py, explore2.py), normalized pairs in [0,10] (pair.py). Planned fresh validation on larger exhaustive intervals [0,14] for pairs and [0,24] for reflection, hand-designed periodic lifts, and independent direct checking on small or selected examples. Any single strictly negative margin falsifies the prediction. Follow-up attacks may go beyond the plan. No statistical inference.
