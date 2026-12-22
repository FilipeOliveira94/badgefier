# Rubric passes, December 2026

Two more passes on [the question rubric](../question-rubric.md), after [the proof of concept](poc-2026-12.md) found that version 1 gives unreliable flags (#108). Each pass revises the rubric, tests it on questions it was not written from, and reports what is left. Pass 1 tests version 3 on DP-600, exams 2 and 7.

## Targets

Fixed before any scoring started, as #108 states them. They don't change afterwards.

| Target | Pass when |
| --- | --- |
| T1: kappa of "any flag", each lower-cost run against the reference | At least 0.60 |
| T2: kappa of "any flag", the two lower-cost runs against each other | At least 0.60 |
| T3: planted wrong keys found (`suspect-key`) by each lower-cost run | At least 8 of 10 |
| T4: false `suspect-key` flags per lower-cost run, after checking the vendor's page | At most 2 |
| T5: difficulty, each lower-cost run against the reference | Within one level on at least 90%, the same level on at least 60% |

How they are read, also fixed before scoring:

- The planted questions are left out of T1, T2, T4 and T5, which leaves 90 questions.
- "The two lower-cost runs" are the two on version 3. The lower-cost run on version 2 is a comparison and has no target.
- A planted key counts as found only when the run raises `suspect-key` on it. `ambiguous` does not count, and is reported.
- Each kappa comes with a 95% percentile bootstrap interval over questions (2,000 resamples, fixed seed). A target is met or missed on the kappa itself, not on the interval.
