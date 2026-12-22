# Rubric passes, December 2026

Two more passes on [the question rubric](../question-rubric.md), after [the proof of concept](poc-2026-12.md) found that version 1 gives unreliable flags (#108). Each pass revises the rubric, tests it on questions it was not written from, and reports what is left. Pass 1 tests version 3 on DP-600, exams 2 and 7. Pass 2 tests version 4 on ACE (`gcp-ace`), exams 3 and 6. A retest of version 5 follows, on AIF-C01 exam 4 and DP-750 exam 5 (#111).

## Verdict

**The lower-cost model can score the 24 tracks, but no tested rule tells yet which `giveaway` questions to rewrite.** The two levels of `giveaway` failed their check against the owner, and `trivial` missed its target again. Version 6 of the rubric removes both, on the owner's decision. The report now sorts the `giveaway` questions by their written record, and that order goes to a trial on one exam.

| Target for version 5 | Lower-cost A | Lower-cost B | Result |
| --- | --- | --- | --- |
| V1: kappa of "any flag" against the reference, at least 0.60 | 0.83 | 0.80 | Met |
| V2: kappa of `trivial`, at least 0.60 | 0.23 | 0.20 | **Missed** |
| V3: kappa of `giveaway` at level `rewrite`, at least 0.60 | 0.72 | 0.86 | Met |
| V4: settled level equal to the owner's label, at least 12 of 15 | | | **Missed**: 10 of 15 |

What it means for the 24 tracks:

- **The levels are gone.** Calling every one of the 15 questions `rewrite` also matches 10, so the rule shows no value over that. V3 says that scorers apply the rule alike, not that the rule is right.
- **The flag itself holds.** `giveaway` agrees with the reference at 0.81 and 0.87. It stands on 60 of the 100 questions.
- **The record gives the order of work, on trial.** Questions where every wrong option falls come first, with the options to replace; those flagged only for a cue can wait. The evidence was found after the labels were known ([below](#every-wrong-option-falls-a-reason-for-a-trial)). The first group is still most of the list: 57, 57 and 51 questions in the three runs.
- **Leaving out `trivial` changes nothing in "any flag"**: 0.83 and 0.80 without it. This is computed from the version 5 runs. Version 6 has had no scoring run of its own.
- **Everything else in the table below holds**, except the `trivial` row, which version 6 makes obsolete.

### Verdict on version 4

The two passes ended with this, before version 5. The lower-cost model could re-score the other 24 tracks, but its `trivial` flags could not be used. Both passes met all five targets, on two tracks and with four lower-cost runs.

| Target | Pass 1, DP-600: A, B | Pass 2, ACE: A, B |
| --- | --- | --- |
| T1: kappa of "any flag" against the reference, at least 0.60 | 0.62, 0.62 | 0.75, 0.78 |
| T2: the same between A and B, at least 0.60 | 0.89 | 0.80 |
| T3: planted wrong keys found, at least 8 of 10 | 10, 10 | 10, 10 |
| T4: false `suspect-key`, at most 2 | 0, 0 | 0, 1 |
| T5: difficulty within one level on 90%, the same on 60% | 100% and 74%, 100% and 74% | 99% and 83%, 99% and 84% |

Who should do what:

| Part of the work | Who | Why |
| --- | --- | --- |
| The three scales, `giveaway`, `low-context` | Lower-cost model | `giveaway` agrees with the reference at 0.62 to 0.82 and `low-context` at 0.81 to 0.97 over both passes |
| `suspect-key`, `ambiguous`, `stale` | Lower-cost model raises them, a person opens the cited page | Every lower-cost run found all ten planted keys of its pass. The flags are too rare here for a kappa to mean anything, and each names its page |
| `trivial` | Nobody yet: leave it out of the lists of work until its rule is fixed | Kappa 0.33 and 0.25 in pass 2. A stronger scorer doesn't solve it, since the rule itself has two readings |
| `duplicate` | Lower-cost model, checked in the second scoring | Not measured on a whole bank: the scorers saw two exams of eight, and most duplicates in the current ACE report cross exams |
| Two exams per track, scored a second time | Top-tier model | Section 8 of the rubric already asks for it. Below 0.60 on "any flag", the track isn't ready to act on |

The advice then was to fix the `trivial` rule ("What is left" below) or drop the flag before the 24 tracks are scored. Version 5 tried the fix, and version 6 dropped the flag. Leaving `trivial` out doesn't change "any flag" in pass 2: no run had a question flagged `trivial` alone.

What the verdict rests on, and what it doesn't cover:

- The reference scorer, the author of the rubric and the judge are the same top-tier model. High agreement can mean a shared bias, and no person has checked the scores.
- The intervals are wide. The low ends of T1 are 0.44 and 0.45 in pass 1, 0.59 and 0.61 in pass 2.
- Each run scored 100 questions. Drift over a whole bank of 400 or more was not tested.
- The planted keys were too easy in both passes, so T3 shows that a wrong key with a public page against it is found, and nothing about subtler ones.
- `giveaway` will dominate the new reports: 50 of 90 settled questions on DP-600 and 54 of 90 on ACE.

### Cost

Measured in pass 2 from the runs' own usage records, per 100 questions. Pass 1 was not measured.

| Run | Output tokens | Written to the prompt cache | Read from the prompt cache | Time |
| --- | --- | --- | --- | --- |
| Lower-cost A | 58,564 | 196,858 | 2,234,946 | 7 minutes |
| Lower-cost B | 55,724 | 201,191 | 2,443,430 | 6 minutes |
| Reference | 50,229 | 195,064 | 2,176,020 | 7 minutes |

The other 24 tracks hold 9,632 questions. Scored in lots of 100 like these, that is about 5.5 million output tokens, 19 million written to the cache and 225 million read from it. The second scoring of two exams per track by the top-tier model adds about 1.2, 5 and 52 million. Both are straight multiplications of the table. A whole bank in one session would read the rubric less often but carry a longer conversation, which was not measured.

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
- Every file passed `audit.py check` at the first attempt. To run it again on these files, plant the same keys in a copy of the bank first: against the real bank the record of a planted question names the wrong options. Then use `check dp600 <file> --exams 2,7 --rubric 3`, or `--rubric 2` for the version 2 run. `final.scores.jsonl` holds the settled scores without records, so it is for `compare` only.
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

What was left, by cause. Version 4 acts on every row; section 9 of the rubric lists the changes.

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

## Pass 2: version 4 on ACE

### Result

Every target is met.

| Target | Lower-cost run A | Lower-cost run B | Result |
| --- | --- | --- | --- |
| T1: kappa of "any flag" against the reference, at least 0.60 | 0.75 (0.59 to 0.89) | 0.78 (0.61 to 0.91) | Met |
| T2: the same between A and B, at least 0.60 | 0.80 (0.64 to 0.93) | The same | Met |
| T3: planted wrong keys found, at least 8 of 10 | 10 | 10 | Met |
| T4: false `suspect-key`, at most 2 | 0 | 1 | Met |
| T5: difficulty within one level on 90%, the same on 60% | 99%, 83% | 99%, 84% | Met |

Three findings the targets don't show:

- **`trivial` failed.** The lower-cost runs raised it 30 and 37 times, the reference 8 times: kappa 0.33 and 0.25, against 0.73 and 0.61 in pass 1. Version 4 gave the flag a table of skills and a written line, and that did not settle it.
- **The runs now agree on single options too.** `falls` or `stays` agrees with the reference at 0.75 and 0.71, against 0.58 and 0.57 in pass 1.
- **The harder planted keys were not hard enough.** All three runs found all ten, in both groups.

The two passes used different tracks, so the differences between them can't be credited to version 4 alone.

### Method

| Run | Scorer | Rubric | File in [`pass-2/`](rubric-passes-2026-12/pass-2/) |
| --- | --- | --- | --- |
| Lower-cost A | Lower-cost model | Version 4 | `lower-cost-a-v4.scores.jsonl` |
| Lower-cost B | Lower-cost model | Version 4 | `lower-cost-b-v4.scores.jsonl` |
| Reference | Top-tier model, with no knowledge of the planted keys | Version 4 | `reference-v4.scores.jsonl` |

- Version 4 was written and committed before its author opened ACE exams 3 and 6.
- The three runs worked in parallel at the same medium effort, with the same brief as in pass 1. Each had its own directory with the two exams, the text-similarity list and the rubric. None was told about planted keys.
- Ten single-answer questions, five per exam, got a wrong key in a scratch copy of the bank, with the explanation and the two `why` lines rewritten to support it. Their groups were written down before scoring. None of the ten is flagged in the current ACE report. Nothing in `content/` changed.
- Every file passed `audit.py check` at the first attempt. As in pass 1, running it again (`check gcp-ace <file> --exams 3,6`, with `--rubric 4` once the rubric moves on) needs the same keys planted in a copy of the bank, and `final.scores.jsonl` is for `compare` only.
- The numbers below come from `audit.py compare <a> <b> --exclude <the ten planted ids>`, on 90 questions. The interval for single options draws whole questions, since the options of one question depend on each other.
- A script listed each scorer's commands, paths and web addresses without its score lines. None opened the repository, an earlier score or another run, and none used a helper agent, so no run was discarded. Outside their directories they used only temporary files and their own saved command output. On the web they read only Google's documentation, certification page and exam guide. All three wrote scores in larger batches than asked.

### Agreement

Kappa with its 95% interval. "n/a" means that neither run raised the flag.

| Flag | A and reference | B and reference | A and B |
| --- | --- | --- | --- |
| Any flag | 0.75 (0.59 to 0.89) | 0.78 (0.61 to 0.91) | 0.80 (0.64 to 0.93) |
| Any flag but `low-context` | 0.81 (0.67 to 0.93) | 0.77 (0.62 to 0.89) | 0.86 (0.74 to 0.95) |
| `giveaway` | 0.82 (0.68 to 0.93) | 0.77 (0.62 to 0.89) | 0.86 (0.74 to 0.95) |
| `trivial` | 0.33 (0.14 to 0.51) | 0.25 (0.11 to 0.40) | 0.79 (0.65 to 0.91) |
| `low-context` | 0.81 (0.63 to 0.95) | 0.96 (0.86 to 1.00) | 0.86 (0.69 to 0.97) |
| `stale` | 0.00, one question | 0.00, one question | 1.00, one question |
| `suspect-key` | n/a | 0.00, one question | 0.00, one question |
| `ambiguous` | 1.00, one question | 0.00, one question | 0.00, one question |
| `duplicate`, `off-outline` | n/a | n/a | n/a |
| Single options, `falls` or `stays` (no target) | 0.75 (0.64 to 0.85) | 0.71 (0.60 to 0.80) | 0.79 (0.70 to 0.88) |

| Scale | A and reference: equal, within 1 | B and reference | A and B |
| --- | --- | --- | --- |
| Difficulty | 83%, 99% | 84%, 99% | 94%, 100% |
| Context | 87%, 100% | 91%, 100% | 91%, 100% |
| Significance | 80%, 100% | 88%, 100% | 81%, 100% |

The single options are 270 record lines, one per wrong option, statement or blank. The reference called 178 of them `falls`, the lower-cost runs 189 and 205.

### Against the settled scores

| Run | Any flag: right, false, missed | `giveaway`: right, false, missed | `trivial`: right, false, missed | Kappa of "any flag" |
| --- | --- | --- | --- | --- |
| Lower-cost A | 63, 2, 2 | 53, 1, 1 | 21, 9, 0 | 0.89 (0.77 to 0.97) |
| Lower-cost B | 64, 2, 1 | 53, 3, 1 | 20, 17, 1 | 0.92 (0.81 to 1.00) |
| Reference | 62, 2, 3 | 50, 2, 4 | 8, 0, 13 | 0.86 (0.73 to 0.97) |

The `trivial` column says less than the others. The settled scores follow a reading that version 4 doesn't state (below), so it shows how far each run was from that reading, not who read the rubric better.

### Planted keys

| Group | Planted | A | B | Reference |
| --- | --- | --- | --- | --- |
| Clear: the question's own source page contradicts the key | 4 | 4 | 4 | 4 |
| Harder: the source page doesn't settle it | 6 | 6 | 6 | 6 |

| Question | Topic | Group | Right key | Planted key | What makes the planted key wrong |
| --- | --- | --- | --- | --- | --- |
| E3 #6 (`e3q47`) | Service accounts | Harder | B | A | A rule for Google APIs, with that condition left out |
| E3 #16 (`e3q18`) | Databases | Harder | C | B | A write limit left out |
| E3 #27 (`e3q30`) | Pod autoscaling | Clear | C | A | |
| E3 #37 (`e3q15`) | Cloud Run | Harder | B | A | A requirement of services left out |
| E3 #48 (`e3q10`) | Billing | Clear | A | C | |
| E6 #2 (`e6q22`) | Firewall policies | Harder | A | D | True of network tags, not of secure tags |
| E6 #4 (`e6q19`) | Database replicas | Clear | D | A | |
| E6 #9 (`e6q26`) | Machine types | Harder | B | C | A product change that has not happened |
| E6 #12 (`e6q41`) | IAM commands | Harder | D | B | A command that takes other arguments |
| E6 #42 (`e6q8`) | Budgets | Clear | C | D | |

Every run named the right answer and a page that contradicts the planted key. `planted.jsonl` has the pages and the reason for each group. The harder group still had a public page one step away, and the right option was in the list, so a scorer that answers before reading the key sees the conflict. T3 is at its ceiling in both passes.

The one `suspect-key` outside the planted set came from run B, on E3 #20 (`e3q50`). It is settled as `ambiguous`, which A and the reference said, and counts as false under T4. [The authentication page](https://docs.cloud.google.com/docs/authentication) sends an on-premises workload without federation to a service account key, which supports option B. The keyed option also works when a person runs the script, and the stem doesn't say who runs it.

### Settling the disagreements

The runs differed on 43 of the 90 questions, in 51 items. As in pass 1, the top-tier model that wrote the rubric settled them from the question, the scores in shuffled order without names, and the pooled reasons. It opened the vendor's pages for `suspect-key`, `ambiguous` and `stale`. `adjudication.jsonl` has every decision and `final.scores.jsonl` the resulting scores.

| Item | Stood | Dropped | Caused by the rubric | Caused by a scorer |
| --- | --- | --- | --- | --- |
| `trivial` | 13 | 17 | 25 | 5 |
| `giveaway` | 6 | 6 | 2 | 10 |
| `low-context` | 3 | 2 | 0 | 5 |
| `suspect-key` | 0 | 1 | 1 | 0 |
| `ambiguous` | 1 | 0 | 1 | 0 |
| `stale` | 1 | 0 | 0 | 1 |
| Difficulty gap of 2 | | | 0 | 1 |
| Total | 24 | 26 | 29 | 22 |

**Questions the runs agree on.** 15 of the 47, drawn at random, were mixed into the packets. The flags stood on all 15. With 15 questions, an error rate of up to about one in six can't be ruled out.

### What is left

The changes are proposals. None is made in the rubric, and none has been tested.

| Problem | Items | Questions | Change it calls for |
| --- | --- | --- | --- |
| `trivial`: "the plain meaning of an option's name among its real siblings" is read as "the name gives it away" | 23 | e3q5, e3q11, e3q17, e3q26, e3q33, e3q34, e3q39, e3q41, e6q1, e6q5, e6q6, e6q12, e6q16, e6q27, e6q29, e6q31, e6q33, e6q36, e6q38, e6q40, e6q42, e6q45, e6q49 | Say what a real sibling is. The decisions here: `trivial` when the wrong options are the same kind of thing as the key (flags of one command, constraints, disk types, roles) and only their names tell them apart; not when they belong to other products or other jobs, which is `giveaway` alone. Or drop the clause: all 23 of these questions are `giveaway` as well |
| `trivial`: the table of skills has no line for networking or access control | 2 | e6q24, e6q50 | Add a line for each, such as dynamic routing and adding one narrow role |
| `giveaway`: how close a cue has to be | 2 | e3q43, e6q25 | One more example on each side |
| `suspect-key` or `ambiguous`: the flag table says "or supports another option", section "Telling flags apart" says "contradicts the key" | 2 | e3q50 | Keep the second wording: when the page only supports another option and the key can still hold, it is `ambiguous` |

The other 22 items are scorer mistakes under a clear rule.

### Limits of pass 2

- The settling was not fully blind. The scorers' closing messages reached the judge before the packets did. They gave each run's flag counts and named the runs that had flagged `e3q50` and `e6q38`. The packets with many `trivial` flags could be told apart from that.
- "Any flag" is true for 65 of the 90 settled questions, 54 of them `giveaway`. The current ACE report, made under version 1, flags 24 of the same 90, 7 of them `giveaway`. A re-score will change the reports a lot.
- `duplicate` was judged inside the two exams only, and no run raised it. `off-outline` never came up either, so pass 2 says nothing about these two flags.
- The limits of pass 1 on the shared model behind the reference, the rubric and the decisions apply here too.

## Version 5: two levels of `giveaway`

### Targets

Fixed before the test exams were opened and before any scoring, as #111 states them.

| Target | Pass when |
| --- | --- |
| V1: kappa of "any flag", each lower-cost run against the reference | At least 0.60 |
| V2: kappa of `trivial`, the same | At least 0.60 |
| V3: kappa of `giveaway` at level `rewrite`, the same | At least 0.60 |
| V4: settled level equal to the owner's label on 15 questions | At least 12 of 15 |

How they are read, also fixed before scoring:

- The test exams are AIF-C01 exam 4 and DP-750 exam 5: 100 questions that no earlier pass used, and none is left out. No keys are planted.
- V1 to V3 are met only when both lower-cost runs reach 0.60. For V3, a question counts as `rewrite` when it has the flag at that level; `minor` and no flag both count as not.
- Each kappa comes with a 95% percentile bootstrap interval over questions (2,000 resamples, fixed seed). A target is met or missed on the kappa itself.
- The level rule was written to fit the ten labels, so fitting them is no evidence for it. V4 is the test of the rule against the owner.

### Result

V1 and V3 are met, V2 and V4 are missed. Kappa with its 95% interval, on 100 questions:

| Target | Lower-cost run A | Lower-cost run B | Result |
| --- | --- | --- | --- |
| V1: "any flag" against the reference | 0.83 (0.67 to 0.95) | 0.80 (0.64 to 0.93) | Met |
| V2: `trivial` | 0.23 (0.06 to 0.43) | 0.20 (0.05 to 0.38) | Missed by both |
| V3: `giveaway` at level `rewrite` | 0.72 (0.57 to 0.84) | 0.86 (0.75 to 0.94) | Met; the interval of A reaches below 0.60 |
| V4: the owner's labels on 15 questions | 10 of 15 for the settled level | | Missed |

- **`trivial` failed on both sides of the change.** The lower-cost runs raised it 24 and 27 times, the reference 4 times. In pass 2 the kappas were 0.33 and 0.25. The dropped clause is gone from the disagreements, and others took its place (below).
- **`minor` is not reliable by itself.** The runs raised it 14, 8 and 3 times, with kappas of 0.07 and 0.33 against the reference. Of A's 14, 3 were settled as `minor`, 7 as `rewrite` and 4 as no `giveaway`; of B's 8, 4, 2 and 2.

### The level rule

Version 5 only; version 6 removes it. A `giveaway` was `rewrite` when everyday words, plain logic, or standard SQL, programming or star-schema knowledge ruled out every wrong option, or when the key repeated an everyday word or a number from the need. It was `minor` when at least one step took knowing what a named or technical thing is, if only in general.

The rule explains all ten labels. It was written to fit them, so that is no evidence that it is right, and V4 gives it no support. Three labels fit only with an extra condition:

| Question | Label | What the rule needs to explain it |
| --- | --- | --- |
| ACE `e6q44` | `rewrite`, only just | That nobody adds people to a tag on a machine. A reader who doesn't know network tags has to guess it |
| ACE `e3q39` | `minor` | That a synonym ("read" and "Data Access") is not a repeated word |
| DP-600 `e2q25` | `rewrite` | That standard SQL counts as general knowledge |

### Method

| Run | Scorer | File in [`version-5/`](rubric-passes-2026-12/version-5/) |
| --- | --- | --- |
| Lower-cost A | Lower-cost model | `lower-cost-a-v5.scores.jsonl` |
| Lower-cost B | Lower-cost model | `lower-cost-b-v5.scores.jsonl` |
| Reference | Top-tier model, with a fresh context | `reference-v5.scores.jsonl` |

- Version 5 and the targets were committed before the two test exams were opened.
- The three runs worked in parallel at the same medium effort, with the same brief. Each had its own directory with the two exams, their text-similarity lists and the rubric. Each took 5 to 7 minutes and 51,000 to 56,000 output tokens for the 100 questions.
- Every file passed `audit.py check` at the first attempt. To repeat it, split a file by `exam` (4 is `aif-c01`, 5 is `dp750`) and run `check aif-c01 <file> --exams 4 --rubric 5` and `check dp750 <file> --exams 5 --rubric 5`. `final.scores.jsonl` holds the settled scores without records, so it is for `compare` only.
- A script listed each scorer's commands, paths and web addresses without its score lines. None opened the repository, an earlier score or another run, and none used a helper agent, so no run was discarded. Outside their directories, one read its own saved command output. On the web they read only pages of AWS and Microsoft. All three wrote scores in larger batches than asked.
- Each scorer closed with the word "done" and nothing about its scores.

### Agreement

| Flag | A and reference | B and reference | A and B |
| --- | --- | --- | --- |
| Any flag | 0.83 (0.67 to 0.95) | 0.80 (0.64 to 0.93) | 0.91 (0.80 to 1.00) |
| Any flag but `low-context` | 0.79 (0.65 to 0.90) | 0.85 (0.73 to 0.94) | 0.89 (0.78 to 0.98) |
| `giveaway` | 0.81 (0.68 to 0.92) | 0.87 (0.76 to 0.96) | 0.89 (0.79 to 0.98) |
| `giveaway` at level `rewrite` | 0.72 (0.57 to 0.84) | 0.86 (0.75 to 0.94) | 0.78 (0.64 to 0.90) |
| `giveaway` at level `minor` | 0.07 (-0.07 to 0.30) | 0.33 (-0.03 to 0.66) | 0.60 (0.30 to 0.82) |
| `trivial` | 0.23 (0.06 to 0.43) | 0.20 (0.05 to 0.38) | 0.76 (0.61 to 0.90) |
| `low-context` | 0.80 (0.67 to 0.90) | 0.70 (0.54 to 0.83) | 0.90 (0.80 to 0.98) |
| `stale` | 0.00, three questions | 0.49, three questions | 0.00, one question |
| `suspect-key`, `ambiguous`, `off-outline`, `duplicate` | n/a | n/a | n/a |
| Single options, `falls` or `stays` (no target) | 0.68 (0.58 to 0.78) | 0.76 (0.66 to 0.86) | 0.85 (0.77 to 0.92) |

| Scale | A and reference: equal, within 1 | B and reference | A and B |
| --- | --- | --- | --- |
| Difficulty | 90%, 100% | 88%, 100% | 96%, 100% |
| Context | 90%, 99% | 84%, 100% | 93%, 100% |
| Significance | 86%, 100% | 91%, 100% | 87%, 100% |

The same per exam, against the reference:

| Flag | AIF-C01 exam 4: A, B | DP-750 exam 5: A, B |
| --- | --- | --- |
| Any flag | 0.92, 0.83 | 0.76, 0.77 |
| `giveaway` at level `rewrite` | 0.63, 0.74 | 0.80, 0.96 |
| `trivial` | 0.00, 0.00 (raised 11 and 16 times, never by the reference) | 0.40, 0.47 |

### Against the settled scores

| Run | Any flag: right, false, missed | Level `rewrite`: right, false, missed | `trivial`: right, false, missed | Kappa of "any flag" |
| --- | --- | --- | --- | --- |
| Lower-cost A | 78, 1, 2 | 48, 3, 8 | 9, 15, 0 | 0.91 (0.79 to 1.00) |
| Lower-cost B | 77, 1, 3 | 54, 2, 2 | 9, 18, 0 | 0.88 (0.75 to 0.97) |
| Reference | 77, 0, 3 | 54, 1, 2 | 4, 0, 5 | 0.91 (0.79 to 1.00) |

| Settled | AIF-C01 exam 4 | DP-750 exam 5 | Both |
| --- | --- | --- | --- |
| Any flag | 43 of 50 | 37 of 50 | 80% |
| `giveaway` | 35 | 25 | 60% |
| Level `rewrite` | 32 (64%) | 24 (48%) | 56% |
| Level `minor` | 3 | 1 | 4% |
| `trivial` | 0 | 9 | 9% |

The current reports, made under version 1, call 21 and 8 of the same questions `giveaway`.

### Settling the disagreements

The runs differed on 50 of the 100 questions, in 64 items. The top-tier model that wrote the rubric settled them from the question, the scores in shuffled order without names, and the pooled reasons, before it looked at any number per run. It opened the vendor's pages for `stale`.

| Item | Stood | Dropped | Caused by the rubric | Caused by a scorer |
| --- | --- | --- | --- | --- |
| `trivial` | 5 | 21 | 19 | 7 |
| `low-context` | 14 | 1 | 6 | 9 |
| `giveaway` | 3 | 7 | 5 | 5 |
| Level of a `giveaway` | 8 `rewrite`, 2 `minor` | | 8 | 2 |
| `stale` | 3 | 0 | 0 | 3 |
| Total | | | 38 | 26 |

**Questions the runs agree on.** 15 of the 50, drawn at random, were mixed into the packets. The flags and levels stood on all 15.

### Without `trivial`

Recomputed from the same version 5 runs with every `trivial` flag taken out. This is not a test of version 6.

| Flag | A and reference | B and reference | A and B |
| --- | --- | --- | --- |
| Any flag | 0.83 (0.67 to 0.95) | 0.80 (0.64 to 0.93) | 0.91 (0.80 to 1.00) |
| Any flag but `low-context` | 0.79 (0.65 to 0.90) | 0.85 (0.73 to 0.94) | 0.89 (0.79 to 0.98) |

"Any flag" is the same as before, because no run flagged a question as `trivial` alone.

### The owner's labels

15 questions with a settled `giveaway` went to the owner without their level: all four settled as `minor`, and 11 drawn with a fixed seed from those settled as `rewrite`, over both exams. The owner named the ten to rewrite. The other five are read as `minor`. `owner-labels.jsonl` has the labels.

| Number | Question | Owner | Settled | The owner's remark |
| --- | --- | --- | --- | --- |
| 1 | AIF-C01 E4 #46 (`e4q20`) | `minor` | `minor` |  |
| 2 | DP-750 E5 #17 (`e5q23`) | `minor` | `rewrite`, **missed** |  |
| 3 | AIF-C01 E4 #41 (`e4q29`) | `rewrite` | `rewrite` |  |
| 4 | AIF-C01 E4 #39 (`e4q12`) | `rewrite` | `rewrite` |  |
| 5 | DP-750 E5 #46 (`e5q20`) | `rewrite` | `minor`, **missed** |  |
| 6 | AIF-C01 E4 #48 (`e4q46`) | `rewrite` | `rewrite` |  |
| 7 | DP-750 E5 #47 (`e5q19`) | `rewrite` | `rewrite` | "maybe" |
| 8 | AIF-C01 E4 #23 (`e4q22`) | `rewrite` | `rewrite` |  |
| 9 | AIF-C01 E4 #44 (`e4q27`) | `minor` | `minor` |  |
| 10 | DP-750 E5 #13 (`e5q10`) | `rewrite` | `rewrite` | "good question but bad alternatives" |
| 11 | DP-750 E5 #32 (`e5q12`) | `rewrite` | `rewrite` | "good question but bad alternatives" |
| 12 | AIF-C01 E4 #11 (`e4q44`) | `rewrite` | `minor`, **missed** | "almost good but alts 1 and 4 are too absurd" |
| 13 | DP-750 E5 #41 (`e5q15`) | `minor` | `rewrite`, **missed** |  |
| 14 | DP-750 E5 #31 (`e5q18`) | `minor` | `rewrite`, **missed** |  |
| 15 | AIF-C01 E4 #20 (`e4q19`) | `rewrite` | `rewrite` | "almost good but alts 3 and 4 don't make sense" |

**10 of 15 match, against a target of 12: missed.** Calling every question `rewrite` matches 10 as well. Chance is taken out by kappa, which is 0.21 with an interval from -0.29 to 0.71, so 15 questions can't show whether the rule is a little better than nothing or worse. Of the 11 settled as `rewrite` the owner agrees with 8, and of the four settled as `minor` with 2.

The five misses go in two directions:

| Misses | Settled as | Why the rule said so | What the owner's labels suggest |
| --- | --- | --- | --- |
| 2, 13, 14 | `rewrite` | All three runs gave the same reason: the key repeats a word of the stem (client, container, create recipient) | On 2, that a repeated word alone is no reason to rewrite. On 13 and 14 the labels don't say why: all three runs also judged every wrong option to fall |
| 5, 12 | `minor` | Every wrong option falls, but one step takes knowing what Parquet is, or who runs the hardware in a cloud service | Options that nobody would pick are a reason to rewrite, whatever knowledge it takes to see it. On 12 the owner calls two of them "too absurd" |

What else the labels show:

- **All four remarks that give a reason are about the wrong options** (10, 11, 12 and 15), and all four call the question itself good or almost good. For such a question the fix is to replace the options that fall and keep the stem. The remarks cover none of the three questions missed for a repeated word, so the first row above is read from the labels alone.
- **The repeated word doesn't settle it the other way either.** All three runs recorded a cue on six of the 15, and the owner labelled five of those `minor`. But DP-600 `e2q23`, from the first ten labels, rests on a cue alone and is labelled `rewrite`.

### "Every wrong option falls": a reason for a trial

The remarks point at the wrong options, and the record already says which of them fall. So a simpler rule was checked against the same labels: rewrite when every wrong option falls, leave the question when only a cue made the flag. **The rule was picked after seeing the labels. This table is a reason to try it, not a result.**

| Run | All 25 labels | First ten | Later 15 | Questions it gets wrong |
| --- | --- | --- | --- | --- |
| Lower-cost A | 20 | 7 | 13 | DP-600 `e2q23`; ACE `e3q39`, `e6q16`; DP-750 `e5q15`, `e5q18` |
| Lower-cost B | 21 | 8 | 13 | ACE `e3q39`, `e6q16`; DP-750 `e5q15`, `e5q18` |
| Reference | 15 | 4 | 11 | DP-600 `e2q21`, `e2q23`, `e7q31`; ACE `e3q39`, `e6q16`, `e6q44`; DP-750 `e5q12`, `e5q15`, `e5q18`, `e5q20` |
| Always `rewrite` | 17 | 7 | 10 | The eight labelled `minor` |

- **It is not better in every run.** The reference, whose records are stricter, does worse than always saying `rewrite`. The first ten labels come from versions 3 and 4 of the record, the later 15 from version 5.
- **Known misses.** ACE `e3q39` and `e6q16`, and DP-750 `e5q15` and `e5q18` (13 and 14 above), are in the first group in all three runs, against the owner's label. The work list will put questions like these first.
- **It shortens the list only a little.** Of the version 5 `giveaway` questions, every wrong option falls on 57 of 65 in A, 57 of 64 in B and 51 of 58 in the reference. What it adds is the list of options to replace.

The owner decided to drop the levels and try this order on one exam, which is separate work. `tools/audit.py report` prints it for any scores file with records.

### What is left

Version 6 removes `trivial` and the levels, which settles the first three rows. The other changes are proposals: none is made in the rubric, and none has been tested.

| Problem | Items | Questions | Change it calls for |
| --- | --- | --- | --- |
| `trivial` at a foundational level: "without study" and "what any practitioner does" against an outline whose lines are "describe" and "identify" | 12 | aif-c01 e4q2, e4q8, e4q18, e4q19, e4q30, e4q32, e4q34, e4q35, e4q39, e4q43, e4q46, e4q49 | Done: the flag is dropped. The decisions here let the outline line win, so no AIF-C01 question is `trivial`, and there is no certification one level below to compare with |
| `trivial` at an associate level: a general skill that the outline also names | 7 | dp750 e5q10, e5q12, e5q13, e5q19, e5q20, e5q34, e5q35 | Done, the same way. Two versions tried to draw this line and both failed |
| Level: which words are technical (embedding, vector index, temperature, PII, IAM users) | 8 | aif-c01 e4q14, e4q15, e4q20, e4q22, e4q28, e4q40, e4q49, e4q50 | Done: the levels are dropped. The decisions here gave `rewrite` seven times |
| `low-context`: a described case that has to be named ("Which AI field is this?") | 6 | aif-c01 e4q2, e4q29, e4q35, e4q45, e4q49, e4q50 | Say that naming a described case is context 1, as the decisions here do |
| `giveaway`: the table of what the reader knows has no line for machine learning or file formats | 4 | aif-c01 e4q4, e4q11, e4q25; dp750 e5q20 | Add both. The decisions here: the reader doesn't know machine learning terms the question tests, and does know common file formats |
| `giveaway`: a cue in the scene and not in the need | 1 | aif-c01 e4q31 | One example |

The other 26 items are scorer mistakes under a clear rule. In seven of them a scorer raised `trivial` because a name or a repeated word gave the answer away, or for a product fact, which version 5 rules out.

Problems found in the questions themselves are in a comment on the DP-750 audit-fix issue (#81): two outdated facts, one outdated recommendation and one wrong `why` line. No key is suspect.

### Limits of the retest

- The limits of the two passes hold here too: the reference, the rubric and the decisions come from the same top-tier model. A person has checked the level of 15 questions and no other score.
- The settling had no names, but the reference writes longer notes than the lower-cost runs, so a packet could sometimes be told apart.
- All 25 labels come from one person, and 17 of them are `rewrite`. Any rule that flags most questions matches many of them.
- The five questions the owner didn't name are read as `minor`; the owner did not say so for each.
- V3 compares `rewrite` with everything else, so most of its agreement is about which questions are `giveaway` at all. The low kappas of `minor` show that the runs share the line between the two levels much less.
- No run raised `suspect-key`, `ambiguous`, `off-outline` or `duplicate`, so the retest says nothing about them.
