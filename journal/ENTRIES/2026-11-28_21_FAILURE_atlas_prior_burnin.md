# 2026-11-28 FAILURE (two plans) and DIAGNOSIS: the atlas cannot stand in for local people

HYPOTHESIS (plan v8, pre-specified). Shrinking a small local sample's score shift toward the shifts the atlas saw in
other populations should let a site reset its cut-off from 20 people as well as the order statistic does from 100.

RESULT. Falsified. Shrinking the median shift was worse than the plain order statistic at N = 20 (error 0.076 vs 0.060;
better for 14/28 classifiers). Even with 100 people the median-shift rule (0.070) was far worse than the order statistic
(0.038).

DIAGNOSIS (post hoc). Populations reshape the upper tail of the healthy score distribution. Moving the cut-off by a
population's exact median shift (all its people) halves the error at best (0.128 -> 0.070).

TURN (plan v8b, pre-specified, last variant). Shrink the 90th-percentile shift instead. Falsified too: 13/28, error
-1% (CI -10% to +10%). Idea abandoned, as both plans required.

WHAT IT GIVES THE PAPER. A mechanism for why every borrowed correction failed (the error is a tail property of the
local population), and a practical number: the plain rule with 20 people already cuts the error by 41%.
