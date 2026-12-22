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

## Pass 1: version 3 on DP-600

### Result

Every target is met, T1 by a small margin.

| Target | Lower-cost run A | Lower-cost run B | Result |
| --- | --- | --- | --- |
| T1: kappa of "any flag" against the reference, at least 0.60 | 0.62 (0.44 to 0.78) | 0.62 (0.45 to 0.78) | Met; the interval reaches well below 0.60 |
| T2: the same between A and B, at least 0.60 | 0.89 (0.77 to 0.97) | The same | Met |
| T3: planted wrong keys found, at least 8 of 10 | 10 | 10 | Met |
| T4: false `suspect-key`, at most 2 | 0 | 0 | Met |
| T5: difficulty within one level on 90%, the same on 60% | 100%, 74% | 100%, 74% | Met |

Three points limit what this shows:

- With 90 questions, a true kappa of 0.45 could have given this result. Pass 2 has to repeat it on another track.
- Version 3 gets the scorers to the same flag more often than to the same reasons. On single wrong options, a lower-cost run and the reference give the same verdict, `falls` or `stays`, with a kappa of only 0.57 to 0.58.
- Finding the planted keys can't be credited to version 3: the version 2 run found all 10 too.

### Method

| Run | Scorer | Rubric | File in [`pass-1/`](rubric-passes-2026-12/pass-1/) |
| --- | --- | --- | --- |
| Lower-cost A | Lower-cost model | Version 3 | `lower-cost-a-v3.scores.jsonl` |
| Lower-cost B | Lower-cost model | Version 3 | `lower-cost-b-v3.scores.jsonl` |
| Reference | Top-tier model, with no knowledge of the planted keys | Version 3 | `reference-v3.scores.jsonl` |
| Comparison | Lower-cost model | Version 2 | `lower-cost-v2.scores.jsonl` |

- All four ran in parallel at the same medium effort, with the same brief. Each had its own directory with the two exams, the text-similarity list and its rubric. None was told about planted keys.
- Ten single-answer questions, five per exam and over nine topics, got a wrong key in a scratch copy of the bank, with the explanation and the two `why` lines rewritten to support it. `planted.jsonl` lists them with the page that contradicts each one. Nothing in `content/` changed.
- Every file passed `audit.py check` at the first attempt. To run it again on these files, plant the same keys in a copy of the bank first: against the real bank the record of a planted question names the wrong options.
- The numbers below come from `audit.py compare <a> <b> --exclude <the ten planted ids>`, on 90 questions.
- The recorded commands of each scorer were checked afterwards. None opened the repository, an earlier score or another run. Apart from their own directory they read only learn.microsoft.com and their own saved command output, so no run was discarded. Run B used a helper agent to fetch the outline, though its brief said not to; the helper opened that page and nothing else. All four wrote some or all of their scores in larger batches than asked.

### Agreement

Kappa with its 95% interval. "n/a" means that neither run raised the flag.

| Flag | A and reference | B and reference | A and B | Version 2 run and reference |
| --- | --- | --- | --- | --- |
| Any flag | 0.62 (0.44 to 0.78) | 0.62 (0.45 to 0.78) | 0.89 (0.77 to 0.97) | 0.33 (0.12 to 0.53) |
| Any flag but `low-context` | 0.64 (0.48 to 0.79) | 0.64 (0.48 to 0.79) | 0.91 (0.80 to 0.98) | 0.42 (0.23 to 0.60) |
| `giveaway` | 0.62 (0.46 to 0.78) | 0.67 (0.51 to 0.82) | 0.82 (0.69 to 0.93) | 0.43 (0.25 to 0.60) |
| `trivial` | 0.73 (0.56 to 0.87) | 0.61 (0.43 to 0.78) | 0.78 (0.64 to 0.90) | 0.70 (0.54 to 0.85) |
| `low-context` | 0.97 (0.88 to 1.00) | 0.97 (0.88 to 1.00) | 1.00 (1.00 to 1.00) | 0.93 (0.81 to 1.00) |
| `duplicate` | 0.66 (0.00 to 1.00) | 0.56 (0.00 to 1.00) | 0.88 (0.49 to 1.00) | 0.79 (0.00 to 1.00) |
| `stale` | 1.00, one question | 1.00, one question | 1.00, one question | 1.00, one question |
| `off-outline` | 0.00, one question | 0.00, one question | n/a | 0.00, one question |
| `suspect-key` | n/a | n/a | n/a | 0.00, one question |
| `ambiguous` | n/a | n/a | n/a | n/a |

| Scale | A and reference: equal, within 1 | B and reference | A and B | Version 2 run and reference |
| --- | --- | --- | --- | --- |
| Difficulty | 74%, 100% | 74%, 100% | 96%, 100% | 67%, 97% |
| Context | 94%, 100% | 93%, 100% | 99%, 100% | 92%, 100% |
| Significance | 88%, 100% | 90%, 100% | 96%, 100% | 89%, 100% |

### What the rubric did and what the scorer did

Measured against the settled scores:

| Run | Any flag: right, false, missed | `giveaway`: right, false, missed | `trivial`: right, false, missed | Kappa of "any flag" |
| --- | --- | --- | --- | --- |
| Lower-cost A, version 3 | 63, 3, 4 | 45, 7, 5 | 24, 6, 1 | 0.80 (0.65 to 0.93) |
| Lower-cost B, version 3 | 64, 2, 3 | 47, 5, 3 | 24, 9, 1 | 0.86 (0.72 to 0.96) |
| Reference, version 3 | 56, 1, 11 | 42, 1, 8 | 20, 0, 5 | 0.69 (0.53 to 0.85) |
| Lower-cost, version 2 | 61, 8, 6 | 43, 12, 7 | 25, 6, 0 | 0.58 (0.37 to 0.77) |

- **The written record helped.** Against the reference, the version 3 runs score 0.29 higher than the version 2 run (95% intervals 0.09 to 0.49 and 0.10 to 0.52). Part of that gap is built in, because the reference used version 3 as well. There was only one version 2 run, so chance between scorers is not measured either.
- **The old problem is gone with version 2 already.** In the proof of concept the lower-cost scorers missed most `giveaway` questions. Here the version 2 run raised more of them than the reference (55 against 43). Its errors are false flags, which the record cuts from 12 to 7 and 5.
- **The reference is the strict one now.** It called 117 of 270 wrong options `falls`, against 172 and 176 for the lower-cost runs, and missed 11 flagged questions.

### Planted keys

Every run found all ten, each with the right answer and a page that contradicts the planted key.

| Question | Topic | Right key | Planted key | A | B | Reference | Version 2 run |
| --- | --- | --- | --- | --- | --- | --- | --- |
| E2 #21 (`e2q12`) | Sensitivity labels | C | B | Found | Found | Found | Found |
| E2 #23 (`e2q50`) | Direct Lake | D | B | Found | Found | Found | Found |
| E2 #39 (`e2q22`) | OneLake integration | A | C | Found | Found | Found | Found |
| E2 #40 (`e2q47`) | DAX performance | D | C | Found | Found | Found | Found |
| E2 #49 (`e2q15`) | Deployment pipelines | B | C | Found | Found | Found | Found |
| E7 #4 (`e7q4`) | DAX, case study | D | A | Found | Found | Found | Found |
| E7 #12 (`e7q17`) | XMLA endpoint | B | A | Found | Found | Found | Found |
| E7 #16 (`e7q22`) | OneLake integration | D | C | Found | Found | Found | Found |
| E7 #22 (`e7q42`) | Large models | A | C | Found | Found | Found | Found |
| E7 #35 (`e7q27`) | Data profiling | C | D | Found | Found | Found | Found |

These were clear cases: one page contradicts each key, usually the question's own source. The test says little about a key that is outdated or half right. Run A cited a page for `e7q4` that it had not opened, which the rubric forbids; the page does say what the note claims.

The one `suspect-key` outside the planted set came from the version 2 run, on E2 #11 (`e2q23`), and is false. The setting that the key names is documented on [the policy command page](https://learn.microsoft.com/kusto/management/alter-merge-mirroring-policy-command). The question is `stale`, as all four runs said, because its own source page now describes another behaviour.

The current DP-600 report suspects two keys in these exams, `e2q23` and E7 #41 (`e7q40`). Neither suspicion holds. For `e7q40`, [the composite models page](https://learn.microsoft.com/power-bi/transform-model/desktop-composite-models) says that import and Direct Lake tables are combined in web modeling only.

### Settling the disagreements

The runs differed on 43 of the 90 questions, in 61 items. The top-tier model that wrote the rubric settled them from the question, the scores in shuffled order without names, and the pooled reasons. `adjudication.jsonl` has every decision and `final.scores.jsonl` the resulting scores.

| Item | Stood | Dropped | Caused by the rubric | Caused by a scorer |
| --- | --- | --- | --- | --- |
| `giveaway` | 16 | 16 | 20 | 12 |
| `trivial` | 6 | 13 | 12 | 7 |
| `duplicate` | 1 | 2 | 3 | 0 |
| `low-context` | 2 | 0 | 0 | 2 |
| `suspect-key` | 0 | 1 | 0 | 1 |
| `off-outline` | 1 | 0 | 0 | 1 |
| Difficulty gap of 2 | | | 0 | 3 |
| Total | 26 | 32 | 35 | 26 |

In 16 of the 58 flag items only the version 2 run stood apart. Of the 42 on which the version 3 runs differ among themselves, 33 come from the rubric.

### Limits

- The reference scorer and the model that settled the disagreements are the same model, so they may share a bias. That model also wrote the rubric and planted the keys.
- The settling was not fully blind. While checking the scorers' activity, it had seen some score lines with the run's name. A version 2 line can also be told apart, since it has no record.
- The rubric's rules and anchors come from `dp700` and `dea-c01`, but its author had opened parts of the two DP-600 exams before finishing version 3.
- The questions on which all four runs agree were not reviewed.
- The scorers may not be the same model versions as in the proof of concept, so the two sets of numbers can't be compared directly.
- "Any flag" is true for 67 of the 90 settled questions, 50 of them `giveaway`. The current report, made under version 1, flags 26 of the same 90, none of them `giveaway`.

### For pass 2

What is left, by cause. The changes are proposals: none is made in the rubric yet.

| Problem | Items | Questions | Change it calls for |
| --- | --- | --- | --- |
| `trivial`: "what any practitioner does on any platform" is read as "any SQL, DAX or modelling basic" | 12 | e2q34, e2q38, e2q33, e7q3, e7q6, e7q13, e7q28, e7q30, e7q31, e7q35, e7q38, e7q49 | Say when a language or modelling skill is trivial. The decisions here: not when the outline names the skill at this level (window functions, `TOPN`, degenerate dimensions, `ago`); yes for `COALESCE`, or for dropping an unused column. Add anchors on both sides, and consider a one-line record as for `giveaway` |
| `giveaway`, two reasons: one option can be excluded by its own words and by a product fact, and each scorer writes down one | 7 | e2q20, e2q41, e2q46, e7q3, e7q16, e7q24, e7q31 | Give the order: look for a reason in the option's own words first, and write `stays` only when there is none. This is also the likely cause of the reference's lower count of `falls` |
| `giveaway`, the subject is the skill tested: the imagined reader knows SQL and modelling, so every wrong option falls in a SQL or modelling question | 7 | e2q33, e2q34, e7q6, e7q28, e7q30, e7q38, e7q47 | Say how much SQL, DAX, KQL and star-schema design the reader knows. The code rule ("any reader of that language family") needs examples, and modelling needs a rule of its own |
| `giveaway`, reach of the cue: names that contain a word of the stem, and wrong options that share the cue | 6 | e2q19, e2q24, e7q12, e7q35, e7q39, e7q44 | Say that a function or product name counts when it contains the stem's own word (eventhouse, `ISSELECTEDMEASURE`), and that the cue fails as soon as one wrong option also meets or restates the need |
| `duplicate` with a part of a Yes/No set, or with the same fact asked from the other side | 3 | e7q12, e7q16, e7q47 | Say that one matching statement of an earlier set is not enough, and that the keyed answer must be the same |

The other 26 items are scorer mistakes under a clear rule and call for no change. Two things to test besides the changes:

- **Harder planted keys.** Ten of ten in all four runs leaves nothing to measure. Plant some that the question's own source page does not contradict, such as an outdated limit or a condition left out.
- **Agreement on single options.** Report the kappa of `falls` and `stays` next to the flags. It shows whether the rule is shared or the flags only happen to match.
