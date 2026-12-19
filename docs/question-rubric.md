# Question audit rubric

How to score Badgefier's practice-exam questions so that two reviewers, or one reviewer a year apart, give the same question the same scores. A reviewer is a person or an agent. Scores go to `docs/audits/<track>.scores.jsonl`, and `tools/audit.py` turns them into `docs/audits/<track>.md`.

Rubric version 1, written 2026-12 from a sample of about 150 questions of `dp700` and `dea-c01`. Anchor questions are cited as `<track> E<exam> #<display number> (<id>)`. The id is permanent; the display numbers are those of the 2026-12 build. Scores made under different rubric versions don't mix: when a scale or a flag changes, score the track again.

## 1. Purpose and ground rules

The audit answers four things about a track's bank: whether each key is right, how hard each question is and how much of a situation it gives, whether it tests what the official outline weighs most, and which questions repeat each other. Its findings are leads for the bank's owner to check. The audit changes no question.

1. **Public sources only.** Judge a question against public vendor documentation and the official exam outline, and nothing else.
2. **No real exam content.** Never use, recall or compare with questions from a real exam, "dumps" or paid practice tests. Never write in a note that a question resembles one or differs from one. Memory of a real exam is not evidence here, for or against.
3. **Check before doubting a key.** When a key looks wrong, open the question's own `source` page. When the source is only the outline (older exams cite the study guide as a fallback), open the product's documentation page for that feature. Cite the page and what it says. Without a public page that contradicts the key there is no `suspect-key`.
4. **Score the question as written** in the dump: stem, options, key, `why` lines and explanation. Don't score the question it could have been.
5. **Judge at the certification's level.** The outline's audience profile says who the candidate is.
6. **Write only the scores file.** Don't edit content, the dump or the report.

## 2. What gets scored

Every question gets three scores, zero or more flags and, when flagged, a note.

| Score | Range | What it measures |
| --- | --- | --- |
| `difficulty` | 1–4 | What the candidate has to do to get it right |
| `context` | 1–3 | How much of a situation the stem and the case study give |
| `significance` | 1–3 | How central the tested skill is to the official outline |

The three are independent. A question with three constraints can still be easy (dea-c01 E1 #32, below), and a core skill can be asked as bare recall.

| Kind | Key in the dump | How to score it |
| --- | --- | --- |
| `s` | One letter | As the scales describe. |
| `m2`, `m3` | Two or three letters | Difficulty follows the hardest correct pick. `ambiguous` if one more option is defensible. |
| `yn` | `1=Yes 2=No …` | Score the set as one question, at the level most statements sit at. A flag applies when any statement earns it, and the note names the statement number. Context is 1 unless the stem or the case sets a situation the statements depend on. |
| `order` | `order C > A > …` | 2 when the order follows the plain logic of the task, 3 when a product rule fixes a step. `ambiguous` if two steps can swap and the result still works. |
| `dd` | One letter per blank | Score by the hardest blank. A stem that states the result the code must produce is context 2. |

## 3. Scales

Re-read the anchor tables in this section before each exam.

### Difficulty

| Score | Label | Definition |
| --- | --- | --- |
| 1 | recall | One fact answers it: a name, a definition, a default, a limit, a piece of syntax. The stem asks about the product, not about a situation. |
| 2 | apply | One stated need maps to one feature, in one step. The other options fail on that need. |
| 3 | analyse | The candidate holds two or more facts at once, rules out an option that would be right if one fact changed, infers a cause from symptoms, or takes two steps. |
| 4 | evaluate | At least two options meet every hard requirement. They differ on criteria that pull apart (cost against latency, effort against control), and the stem's priorities decide. The candidate has to judge; eliminating is not enough. |

Go up the ladder and stop at the first level that describes the question. Then apply the adjustments.

| Moves a question up | Moves a question down |
| --- | --- |
| Constraints that compete, so the best option on one is not the best on another | Throwaway distractors: options from another product area, or ones nobody would choose |
| Distractors that are each the right answer in another situation | A stem that names the cause or repeats the defining property of the answer |
| Reasoning in more than one step: symptom, then cause, then fix | Only one option in the category the stem asks for |
| A trade-off the stem does not resolve in one phrase | A criterion such as "least effort" that one option wins outright |

When distractors are throwaways, score one level lower than the ladder gave, never below 1. When the stem names the cause, a troubleshooting question is a 2: dp700 E8 #14 (`e8q43`) says "One key holds most rows", so the candidate only maps skew to its fix. When torn between two levels, take the lower one.

| Score | Question | Stem (shortened) | Why this score |
| --- | --- | --- | --- |
| 1 | dp700 E8 #13 (`e8q17`) | "Which workspace role is required to delete the workspace?" | One fact from the role matrix. |
| 1 | dea-c01 E5 #47 (`e5q19`) | "After a PUT of a new object, an application immediately lists and reads it. What consistency does S3 provide?" | A property of the product; nothing to decide. |
| 2 | dp700 E6 #21 (`e6q40`) | "When a nightly pipeline fails, the data team must get an email with the error message." | One need, one feature. The other options notify nobody. |
| 2 | dea-c01 E1 #9 (`e1q28`) | "Two large Redshift tables are frequently joined on customer_id. How should you distribute them?" | One rule applied to one situation. |
| 3 | dp700 E2 #18 (`f2`) | "…change data capture enabled; rows are inserted, updated and deleted. A lakehouse copy must stay correct, including deleted rows, with the least development effort." | The watermark-based copy is the right answer when nothing is deleted. The candidate has to see why it fails here. |
| 3 | dea-c01 E6 #24 (`e6q1`) | "One malformed record makes the whole batch fail, so the shard stops progressing. Which two event source mapping settings help?" | Two picks, and every wrong option is a real setting that fixes a different problem. |

No sampled question reached 4. Score 4 only when the definition holds in full. Two near misses:

- dp700 E1 #1 (`e1q1`, case): "You need to bring the Azure SQL Database sales data into Fabric. The solution must meet the sales data requirement." An eventstream with a CDC source also gives near-real-time data, but "minimal development effort" settles it with no trade-off. Score 3.
- dea-c01 E1 #32 (`e1q25`): "Logs are read often for 30 days, rarely for a year, and must then be kept 7 years for compliance with retrieval within 12 hours. What is the most cost-effective setup?" Three constraints, but only one option survives a first read. Score 2. It would be a 4 if every option kept the logs seven years and met the 12-hour retrieval, and they differed only in how storage price trades against retrieval charges and minimum storage periods.

### Context

| Score | Definition | Test |
| --- | --- | --- |
| 1 | No scenario. The stem names a product, feature or term and asks what it is, does, needs, supports or defaults to. | The stem could be an index entry in the documentation. |
| 2 | A situation with one need, symptom or task, and that one element selects the answer. | Remove it and the question cannot be answered. |
| 3 | A situation with two or more stated facts that each decide the answer. | Remove any one of them and another option becomes right, or as good. |

Details that decorate a stem without deciding the answer (a company name, a row count nobody needs) do not raise the score. A code question ("which query returns…") is context 2 when the stem gives a concrete result to produce.

**Case-study questions.** The case text counts as part of the stem. Count the case facts the answer depends on, together with the stem's own: one requirement gives 2; a requirement plus an environment fact, or two requirements, gives 3. A case question whose answer would be the same without the case is scored as if it stood alone, and the note says "case not used". Tracks without case studies (dea-c01 has none) are scored on the stem alone.

| Score | Question | Stem (shortened) | Why this score |
| --- | --- | --- | --- |
| 1 | dea-c01 E3 #7 (`e3q29`) | "Which describes schema-on-read in an S3 data lake?" | Asks what a term means. |
| 1 | dp700 E2 #27 (`e2q7`) | "For each statement about Fabric workspace roles, select Yes if true." | Statements about the product; no situation. |
| 2 | dea-c01 E1 #3 (`e1q5`) | "Salesforce opportunity data must be loaded into S3 every hour with no code." | One situation; a SaaS source with no code is the single deciding element. |
| 2 | dp700 E2 #5 (`e2q5`, case) | "Which workspace role should you assign to the operations team?" | The case supplies the one requirement: create and edit items, but no permission changes. |
| 3 | dea-c01 E6 #44 (`e6q36`) | "A finance reporting workgroup in Athena must not be slowed by other teams' ad hoc queries, and its cost should be predictable." | Two constraints. A per-query data limit would be right if only cost mattered. |
| 3 | dp700 E1 #1 (`e1q1`, case) | "…The solution must meet the sales data requirement." | The case gives near-real-time latency, minimal development effort and tables with primary keys. All three bear on the choice. |

### Significance

Significance is weight in the official outline, not how interesting the topic is. Read the outline first (its URL heads every dump file) and note each domain's weight and its skill lines. Then ask two things: which outline line does the question exercise, and does it exercise the skill itself (the decision or action the line names) or a side detail of the product (a parameter name, a screen location, a limit, an admin prerequisite)?

| What the question exercises | Heavy domain | Light domain |
| --- | --- | --- |
| The skill itself | 3 | 2 |
| A side detail of the skill | 2 | 1 |
| No outline line | 1 | 1 |

A domain is heavy when its weight is at least an equal share (100% divided by the number of domains). A skill the outline lists under more than one domain counts as heavy. Weigh a question by the domain where the outline puts the skill, even when the dump's `domain=` says otherwise. When torn, score 2.

| Track | Outline read | Domain weights | Heavy domains |
| --- | --- | --- | --- |
| `dp700` | Skills measured as of 2026-10-19 | 1, 2 and 3: 30–35% each | All three, so the score turns on skill against side detail |
| `dea-c01` | Exam guide as published in 2026-12 | 1: 34%, 2: 26%, 3: 22%, 4: 18% | 1 and 2 |

| Score | Question | Stem (shortened) | Why this score |
| --- | --- | --- | --- |
| 3 | dp700 E1 #1 (`e1q1`, case) | "You need to bring the Azure SQL Database sales data into Fabric." | Mirroring is a named skill, asked as a decision. |
| 3 | dea-c01 E1 #31 (`e1q2`) | "A Kinesis data stream returns ProvisionedThroughputExceededException for one partition key…" | Throttling and rate limits are a named skill in domain 1 (34%). |
| 2 | dea-c01 E1 #1 (`e1q43`) | "A Lambda function must write to a DynamoDB table. How should it get credentials?" | IAM roles for services are a named skill, in domain 4 (18%). |
| 2 | dp700 E5 #18 (`e5q14`) | "A pipeline must log the unique run identifier to an audit table. Which expression should you use?" | Dynamic expressions are on the outline; the name of one system variable is a side detail. |
| 1 | dea-c01 E5 #47 (`e5q19`) | "…What consistency does S3 provide?" | No skill line asks for it. |
| 1 | dea-c01 E3 #39 (`e3q34`) | "SPICE datasets in QuickSight take hours to refresh fully, though only recent rows change." | A side detail of visualising data, in domain 3 (22%). |

## 4. Flags

Use only these eight names. A flag needs its threshold met and a note that someone else can check. Several flags can apply to one question.

| Flag | Definition | Raise it when |
| --- | --- | --- |
| `suspect-key` | The keyed answer looks wrong, or another option is the documented answer. | You opened the source page or the product's public documentation and found a statement that contradicts the key or supports another option. The note names the page and says what it states. If you cannot open pages, use `ambiguous` and say the key is unchecked. |
| `ambiguous` | More than one option is defensible as written, or the stem leaves out the fact that would decide. | You can write one sentence for a second option that a knowledgeable candidate would accept, using only the stem and the case, with no exotic edge case. A distractor whose own `why` line admits it works, with no stated criterion that rules it out, is strong evidence. |
| `low-context` | The stem gives no scenario or constraint. | `context` is 1. Always then, and never otherwise. |
| `trivial` | Recall with nothing to know at this certification's level. | `difficulty` is 1 and one of these holds: the fact is a name, version, screen location or limit that drives no decision; a candidate one level below this certification would answer without study; or common sense answers it without knowing the platform. |
| `off-outline` | The product, feature or task tested cannot be traced to the official outline, or the outline lists it as out of scope. | `significance` is 1, and you looked for a matching line in the skills, task statements and in-scope lists and found none. A side detail of an in-scope product is significance 1 without this flag. |
| `stale` | A renamed product, a changed default or limit, a retired or superseded feature, a version or preview status that has moved on. | The vendor's current page or the current outline shows another name, value or status than the question uses as current, anywhere in it. The note says where and gives the current one. |
| `giveaway` | The wording, the length or the option pattern gives the answer away. | A reader who knows the subject area but not the product could pick the key: at least two of three distractors fall without product knowledge, or a cue points at the key (it repeats a distinctive word of the stem, is far longer or more specific than the rest, is the only option in the category asked for, or a Yes/No statement contradicts itself). |
| `duplicate` | Tests the same fact or decision as another question in the same track, paraphrases included. | A learner who got the other question right would get this one right for the same reason, with the same answer. The flag goes on the later question (higher exam, then higher display number), and the note names the earlier one as `E<exam> #<n> (<id>)`. |

| Flag | Example | Note it would carry |
| --- | --- | --- |
| `suspect-key` | dp700 E7 #2 (`e7q2`, case): "How should Spark notebooks reach the firewall-enabled storage account?" | "Key is trusted workspace access. learn.microsoft.com/fabric/security/security-trusted-workspace-access limits it to shortcuts, pipelines, semantic models, COPY and AzCopy, and sends Spark to managed private endpoints, which is not an option." |
| `ambiguous` | dea-c01 E6 #50 (`e6q40`): "A quick quality check on a 10 TB Athena table should read a random ~1% of rows. Which clause should you use?" | "D (WHERE rand() > 0.99) also returns a random 1% and its why line says it works. The stem gives no criterion that separates it from the key." |
| `low-context` | dp700 E8 #13 (`e8q17`): "Which workspace role is required to delete the workspace?" | "No scenario: asks which role can delete a workspace." |
| `trivial` | dea-c01 E1 #1 (`e1q43`): "A Lambda function must write to a DynamoDB table. How should it get credentials?" | "Foundational fact (a function uses its execution role). The distractors are practices nobody would pick." It also earns `giveaway`. |
| `off-outline` | No sampled question met the threshold. Illustration: a dea-c01 question that turns on Python-only syntax, which the exam guide lists as out of scope. | "Tests language-specific syntax; the exam guide lists it as out of scope for the candidate." |
| `stale` | dea-c01 E3 #42 (`e3q22`): the key is "Amazon DataZone" for a business data catalog. | "The exam guide names Amazon SageMaker Catalog for business catalogs, and E8 #23 (e8q22) already uses it. Recheck the product name." |
| `giveaway` | dea-c01 E4 #24 (`e4q15`): the options include "Run Airflow on a laptop" and "Use only S3 events". | "Three distractors are not serious options, and the key echoes the stem's 'existing' DAGs and 'new' team." |
| `duplicate` | dp700 E6 #17 (`e6q22`): "A sales row arrives for customer C-981 before the customer exists in DimCustomer." | "Same decision as E1 #42 (e1q24): an inferred member for a fact that arrives before its customer." |

### Telling flags apart

- **`suspect-key` or `ambiguous`.** `suspect-key` when a public page contradicts the key. `ambiguous` when the key holds but another option holds too. Never both.
- **Not ambiguous.** A second option works, but the stem states the criterion that rules it out ("least effort", "lowest cost", "without a pipeline").
- **Check the outline before `off-outline`.** A topic can look foreign and still be listed. dea-c01 E8 #31 (`e8q29`) asks about lineage for a machine learning model, and E7 #3 (`e7q42`) compares managed and unmanaged services under an authentication topic. The exam guide names both skills.
- **`giveaway` and difficulty.** Score difficulty as the question stands, so a giveaway usually scores 1 or 2. dp700 E4 #48 (`e4q46`) asks for a way to return repeated query results faster, and only one option is a performance feature.
- **`duplicate` is narrower than "same topic".** A bank of eight exams should come back to core skills. dp700 E1 #19 (`e1q32`) and E2 #12 (`e2q29`) share one list of window types, but one asks for a hopping window and the other for a session window: not duplicates. In a Yes/No question, flag only when most statements repeat facts tested elsewhere. Duplicates are judged inside one track only.

### Recall: fine, low-context or trivial

| Case | Scores and flags | Example |
| --- | --- | --- |
| The outline line is itself recall ("describe", "define"), or the fact drives a design or troubleshooting decision | Difficulty 1. If context is 1, `low-context` with a note that ends "acceptable recall" and gives the reason. Not `trivial`. | dea-c01 E8 #7 (`e8q1`): the write and read limits of one Kinesis shard. They decide the shard count. |
| A decision skill asked with no situation | Difficulty 1, context 1, `low-context`. Not `trivial`. | dp700 E8 #13 (`e8q17`): which role can delete a workspace. |
| Nothing to know at this level | Difficulty 1 and `trivial`, plus `low-context` only if context is 1. | dea-c01 E1 #1 (`e1q43`): context 2, `trivial`. |

`low-context` describes the stem; it is not a defect by itself. `trivial` says the question tests too little. Never raise `trivial` at difficulty 2 or above.

### Renames and changes to check for `stale`

The list is a prompt to look, not proof. Confirm on the vendor's page before flagging, and add to the list when you find a new one.

| Vendor | Older name | Current name (2026-12) |
| --- | --- | --- |
| Databricks | Delta Live Tables | Lakeflow Spark Declarative Pipelines |
| Databricks | Databricks Asset Bundles | Declarative Automation Bundles |
| Databricks | Delta Sharing | OpenSharing |
| Google Cloud | Dataproc | Managed Service for Apache Spark |
| Google Cloud | Cloud Composer | Managed Service for Apache Airflow |
| Google Cloud | Dataplex Universal Catalog | Knowledge Catalog |
| Google Cloud | Vertex AI | Gemini Enterprise Agent Platform |
| Microsoft | Azure Active Directory | Microsoft Entra ID |
| Microsoft | Data Activator | Activator |
| AWS | Kinesis Data Firehose | Amazon Data Firehose |
| AWS | Kinesis Data Analytics | Amazon Managed Service for Apache Flink |
| AWS | Amazon DataZone, as the business catalog | Amazon SageMaker Catalog, in the exam guide's wording |

Also check runtime and version numbers named in a stem (dp700 E3 #22, `e3q9`, names Spark runtimes 1.2 and 1.3), features described as preview, defaults and limits quoted as numbers, and services the vendor has stopped offering to new customers.

### Findings that have no flag

A wrong or misleading `why` line or explanation under a correct key, and a wrong topic or domain tag, have no flag. Write them in `note` with `flags` empty, starting with `rationale:` or `tagging:`. In dp700 E5 #49 (`e5q7`) the key is right, but its `why` line reads as if turning the setting on gives minimum-core admission, and the documentation says turning it on reserves maximum cores. The report lists these under "Other notes".

## 5. Score format

One JSON object per line in `docs/audits/<track>.scores.jsonl`:

```json
{"exam": 1, "id": "e1q5", "n": 4, "difficulty": 2, "context": 1, "significance": 3, "flags": ["low-context"], "note": "…"}
```

| Key | Type | Value |
| --- | --- | --- |
| `exam` | Integer | The exam number, from the dump file's name and its question headers. |
| `id` | String | The question id, copied from `id=` in the dump header. Never build it from the display number: `exam 1 #4` has `id=e1q5`, and shared format questions have ids such as `f5`. |
| `n` | Integer | The display number, the `#<n>` in the dump header. |
| `difficulty` | Integer 1–4 | Section 3. |
| `context` | Integer 1–3 | Section 3. |
| `significance` | Integer 1–3 | Section 3. |
| `flags` | Array of strings | Zero or more of the eight flag names. Write `[]` when there is none. |
| `note` | String | Required whenever `flags` is not empty. One or two sentences on what you found and where, not a rewrite. For `suspect-key` it names the public page that contradicts the key; for `duplicate`, the other question. Refer to options by their letter in the dump. |

Rules for the file:

- Every question of the track appears exactly once. Scores are whole numbers, not strings or decimals.
- One object per line, valid JSON, no code fences, no comments, no trailing commas, no line breaks inside a note.
- Notes name no AI tool or model, and never mention real exam content.
- `python3 tools/audit.py report <track>` validates the file. It fails on a line that is not JSON, an unknown or repeated question, a missing question, a score out of range or not an integer, an unknown flag, and a flag without a note. It prints up to 40 problems per run.
- It also enforces the flag rules of section 4: `low-context` exactly when `context` is 1; `trivial` only at `difficulty` 1; `off-outline` only at `significance` 1; never `suspect-key` together with `ambiguous`. Check them yourself before writing a line.

## 6. Process

1. Build the site data, which the audit reads: `pip install -r requirements.txt` once, then `python3 build.py`.
2. Dump the bank into a scratch directory outside the repository: `python3 tools/audit.py dump <track> <dir>`. It writes `exam1.txt` to `examN.txt` (every question with its id, kind, topic, domain, stem, options, key, `why` lines, explanation and source) and `similar.txt`.
3. Read the official outline, whose URL is the second line of every dump file. Note the domain weights, the skill lines and any out-of-scope list.
4. Read `similar.txt`, using the table below.
5. Score exam by exam, in order. Before each exam, re-read the anchors in section 3 and the flag table in section 4. After each exam, append its lines to `docs/audits/<track>.scores.jsonl` (create `docs/audits/` if needed), so a stopped run can resume where it left off.
6. While scoring, keep a working list with one line per question: the decision or fact it tests and its reference, for example `inferred member for an early fact row: E1 #42 (e1q24)`. Check each new question against the list.
7. Run `python3 tools/audit.py report <track>`. Fix what it reports until it passes. It writes `docs/audits/<track>.md`; never edit that file by hand.
8. Hand over the scores file and the report. Changing questions is separate work for the bank's owner.

`similar.txt` comes from `python3 tools/check_questions.py --similar`. It compares stems by shared three-word sequences and option lists by shared options, and lists a pair when either score reaches 0.6. It catches literal repeats and reused option lists only.

| What `similar.txt` shows | Usually means | What to do |
| --- | --- | --- |
| Stem score of 0.6 or more | A literal or near-literal repeat | Read both. `duplicate`, unless the changed words change the answer. |
| Option score of 0.6 or more with a low stem score | One option list used for different questions: the four workspace roles, the window types, the workflow states | Read both. Often fine. `duplicate` only when they ask for the same decision with the same answer. |
| A pair that is not listed | Nothing | Paraphrases are never listed. Finding them is the reviewer's job, with the working list of step 6. |

Three dp700 pairs show the range. `E1 #19 (e1q32) ~ E2 #12 (e2q29)` has an option score of 1.00 and is fine: two window types, two answers. `E2 #5 (e2q5) ~ E6 #44 (e6q14)` has the same option score and is a duplicate: both want the role that edits content without managing access. E1 #42 (`e1q24`) and E6 #17 (`e6q22`) are paraphrases of one question and `similar.txt` does not list them. For a wider net, run `python3 tools/check_questions.py --similar --threshold 0.4 <track>`.

To audit again after questions change, score the new and changed questions (a changed `rev`, a new id), replace their lines and run the report. It names ids that no longer exist and questions with no score.

## 7. Calibration

These are targets this rubric sets for the bank, for its owner to compare the report against. They are not facts about any real exam. The reviewer never moves a score to reach them.

| Measure | Target for an associate-level bank |
| --- | --- |
| Difficulty 1 (recall) | At most 20% of questions |
| Difficulty 2 (apply) | 40–50% |
| Difficulty 3 (analyse) | 25–35% |
| Difficulty 4 (evaluate) | 5–10% |
| Mean difficulty | 2.2 to 2.5 |
| Context | Mean of 2.0 or more; context 1 in at most 15% of questions; context 3 in at least 25% |
| Significance | Mean of 2.3 or more; significance 1 in at most 10% |
| Domains | Each domain's share of difficulty 3 and 4 within 10 points of the bank's |

A foundational bank sits one step lower (recall up to about 40%), a professional or expert bank one step higher (difficulty 3 and 4 in at least half the questions).

Staying consistent across 400 questions:

- Re-read the anchors before every exam. Drift comes from scoring each question against the previous one, not against the anchors.
- Score in order, one pass per exam. Go back only to fix an error or to add a `duplicate` you have just found.
- After each exam, count your scores per level. If one exam is far from the one before, re-check five of its questions against the anchors. Don't shift the whole exam.
- When torn, take the lower level for difficulty and context, and 2 for significance. Then move on.
- Score the question, not the topic. A hard topic asked as recall is a 1.

Don't flag on taste:

- Not flags: wording you would have chosen differently, a topic you find dull, spelling variants, fictional company names, a short explanation, a question you find easy because you know the product well.
- Every flag needs its threshold met and a note that another reviewer can check in a minute.
- Apart from `low-context`, most questions carry no flag. If more than a third of an exam has other flags, re-read the thresholds. There is no quota in either direction.

## 8. Running it with any tool

| Role | Who | How many | Does |
| --- | --- | --- | --- |
| Rubric author | A top-tier model | One | Samples the banks and writes or revises this file. Runs again only when a scale, a flag or an anchor changes. |
| Scorer | A lower-cost model | One per track | Scores every question of its track and writes that track's scores file. Tracks are independent, so scorers run in parallel. |
| Checker | A person | One | Opens the cited page for every `suspect-key`, and re-scores about 20 random questions per track to see whether they land within one level. |

The first audit, of `dp700` and `dea-c01`, takes one top-tier model and two lower-cost models.

Steps for the person running it:

1. Do steps 1 and 2 of the process.
2. Paste the prompt below into the assistant, once per track, with the placeholders filled in.
3. If the assistant can read files and run commands, it does the rest. If it cannot, paste this rubric, then `similar.txt`, then one exam file per message; save each reply's lines to `docs/audits/<track>.scores.jsonl` and run the report yourself.

| Track | Exam name | Outline URL | Exams | Questions |
| --- | --- | --- | --- | --- |
| `dp700` | Microsoft Fabric Data Engineer Associate (DP-700) | https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/dp-700 | 8 | 400 |
| `dea-c01` | AWS Certified Data Engineer – Associate (DEA-C01) | https://docs.aws.amazon.com/aws-certification/latest/data-engineer-associate-01/data-engineer-associate-01.html | 8 | 400 |

```text
You are auditing the practice-question bank of the track <track> (<exam name>) on Badgefier,
an open study site. Its questions are original, written from public documentation.

Read docs/question-rubric.md in full and follow it exactly. It defines the scales, the flags,
the anchors and the output format.

Inputs:
- <dump dir>/exam1.txt to exam<N>.txt: every question with its id, kind, topic, domain, stem,
  options, key, why lines, explanation and source URL.
- <dump dir>/similar.txt: the text-similarity pairs.
- The official outline: <outline URL>

Do this:
1. Read the outline. Note the domain weights, the skill lines and anything listed as out of scope.
2. Read similar.txt.
3. For each exam, in order: re-read the anchor tables in sections 3 and 4 of the rubric, score
   every question, and append one JSON line per question to docs/audits/<track>.scores.jsonl
   in the exact format of section 5. Keep a working list of the decision each question tests,
   so that you catch paraphrased duplicates.
4. Run `python3 tools/audit.py report <track>` and fix what it reports until it passes.

Rules:
- Judge only against public vendor documentation and the official outline. Never use, recall
  or compare with real exam questions, dumps or paid practice tests.
- Raise suspect-key only after opening the question's source page or the product's public
  documentation, and cite the page in the note. If you cannot open pages, use ambiguous and say
  the key is unchecked.
- Write only docs/audits/<track>.scores.jsonl. Change no question and no other file.
- Do not move scores toward the targets in section 7.

When you finish, reply with the number of questions scored per exam, the count per difficulty
level, the count per flag, and the list of suspect-key questions with their notes.
```
