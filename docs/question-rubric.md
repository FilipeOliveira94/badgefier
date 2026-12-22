# Question audit rubric

How to score Badgefier's practice-exam questions so that two reviewers, or one reviewer a year apart, give the same question the same scores. A reviewer is a person or an agent. Scores go to `docs/audits/<track>.scores.jsonl`, and `tools/audit.py` turns them into `docs/audits/<track>.md`.

Rubric version 5, 2026-12. Version 1 was written from a sample of about 150 questions of `dp700` and `dea-c01`; version 2 settles the places where independent scorers read it differently ([section 9](#9-changes), measured in [the proof of concept](audits/poc-2026-12.md)). Version 3 turns the `giveaway` test into a written record and asks for an answer before the key is read. Version 4 settles what pass 1 of [the rubric passes](audits/rubric-passes-2026-12.md) left open: which skills are `trivial`, what the reader of the `giveaway` test knows, and how far a cue or a duplicate reaches. Version 5 drops the `trivial` clause that pass 2 found unclear, and gives every `giveaway` a level, `rewrite` or `minor`. Anchor questions are cited as `<track> E<exam> #<display number> (<id>)`. The id is permanent; the display numbers and the quoted text are those of the 2026-12 build. Scores made under different rubric versions don't mix: when a scale or a flag changes, score the track again. The reports of every track but `dp700` and `dea-c01` were made under version 1. Those two are the one mixed case: the questions the scorers disagreed on were settled under version 2, and the others (217 of `dp700`, 136 of `dea-c01`) keep their version 1 scores until the next full pass.

**Anchors show a threshold with the text they quote.** Score every question as it reads in the current dump. Never copy an anchor's scores or note onto its id: the question may have been rewritten since.

## 1. Purpose and ground rules

The audit answers four things about a track's bank: whether each key is right, how hard each question is and how much of a situation it gives, whether it tests what the official outline weighs most, and which questions repeat each other. Its findings are leads for the bank's owner to check. The audit changes no question.

1. **Public sources only.** Judge a question against public vendor documentation and the official exam outline, and nothing else.
2. **No real exam content.** Never use, recall or compare with questions from a real exam, "dumps" or paid practice tests. Never write in a note that a question resembles one or differs from one. Memory of a real exam is not evidence here, for or against.
3. **Answer first, then read the key.** Settle each answer from the stem, the case and the options before you look at `ANSWER`. The explanation and the `why` lines are written to fit the key, so they are not evidence for it. When your answer differs from the key, when you are not sure, or when an explanation claims something about the product that you don't recognise, check the page as rule 4 says.
4. **Check before doubting a key.** When a key looks wrong, open the question's own `source` page. When the source is only the outline (older exams cite the study guide as a fallback), open the product's documentation page for that feature. Cite the page and what it says. Without a public page that contradicts the key there is no `suspect-key`.
5. **Score the question as written** in the dump: stem, options, key, `why` lines and explanation. Don't score the question it could have been.
6. **Judge at the certification's level.** The outline's audience profile says who the candidate is.
7. **Write only the scores file.** Don't edit content, the dump or the report.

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
| `yn` | `1=Yes 2=No …` | Score the set as one question, at the level most statements sit at. A flag applies when any statement earns it, and the note names the statement number. Context is 1 when every statement is a general fact about the product whose truth would not change with the scenario, even if a scenario makes the statements relevant. It is 2 or 3 only when a statement's truth depends on a fact the scenario gives. |
| `order` | `order C > A > …` | 2 when the order follows the plain logic of the task, 3 when a product rule fixes a step. Context is 2, because the task whose steps are ordered selects the answer; 3 only when stated facts change the order. `ambiguous` if two steps can swap and the result still works. |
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

Go up the ladder and stop at the first level that describes the stem and the reasoning the key needs, as written. The table lists what usually makes a level higher or lower; its rows are not deductions to add up.

| Moves a question up | Moves a question down |
| --- | --- |
| Constraints that compete, so the best option on one is not the best on another | Throwaway distractors: options from another product area, or ones nobody would choose |
| Distractors that are each the right answer in another situation | A stem that names the cause or repeats the defining property of the answer |
| Reasoning in more than one step: symptom, then cause, then fix | Only one option in the category the stem asks for |
| A trade-off the stem does not resolve in one phrase | A criterion such as "least effort" that one option wins outright |

A troubleshooting stem that names the cause is a 2; one that gives only the symptom is a 3. Then, if and only if the question earns `giveaway`, score one level lower, never below 1. Never lower without the flag, and never by two levels. When torn between two levels, take the lower one.

| Score | Question | Stem (shortened) | Why this score |
| --- | --- | --- | --- |
| 1 | dp700 E3 #44 (`e3q11`) | "Which function definition is valid for a warehouse row-level security predicate?" | One fact about the required form. |
| 1 | dea-c01 E8 #7 (`e8q1`) | "You are sizing a Kinesis data stream in provisioned mode. For each statement about one shard, select Yes if it is true." | Three limits to recall. |
| 2 | dp700 E1 #42 (`e1q24`) | "Sales facts sometimes arrive with a CustomerID that doesn't exist yet in DimCustomer. … You must not lose fact rows." | One need, one technique (an inferred member). |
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

**Thin scenarios.** A stem is still context 1 when it names a feature or term and asks what it is, does, needs, supports or defaults to, where it is found or what happens, even when it is phrased "You need to…" or wrapped in a scene that decides nothing (a console prompt, a review comment). It is also context 1 when it lists properties and asks which product, feature or approach has them. Context 2 needs an actor or a system with a need, a symptom or a task, and an answer that chooses a feature or an action for it.

**Case-study questions.** The case text counts as part of the stem. Count the case facts the answer depends on, together with the stem's own: one requirement gives 2; a requirement plus an environment fact, or two requirements, gives 3. A case question whose answer would be the same without the case is scored as if it stood alone, and the note says "case not used". Tracks without case studies (dea-c01 has none) are scored on the stem alone.

| Score | Question | Stem (shortened) | Why this score |
| --- | --- | --- | --- |
| 1 | dea-c01 E3 #7 (`e3q29`) | "Which describes schema-on-read in an S3 data lake?" | Asks what a term means. |
| 1 | dp700 E2 #27 (`e2q7`) | "In the Ops workspace, a Member wants to add a new engineer as a Contributor… For each statement, select Yes if true." | The statements are general facts about roles. They stay true or false without the scene. |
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
| `dp700` | Skills measured as of 2026-10-19 | 1, 2 and 3: 30–35% each | All three (the outline gives ranges, and each range includes an equal share), so the score turns on skill against side detail |
| `dea-c01` | Exam guide as published in 2026-12 | 1: 34%, 2: 26%, 3: 22%, 4: 18% | 1 and 2 |

| Score | Question | Stem (shortened) | Why this score |
| --- | --- | --- | --- |
| 3 | dp700 E1 #1 (`e1q1`, case) | "You need to bring the Azure SQL Database sales data into Fabric." | Mirroring is a named skill, asked as a decision. |
| 3 | dea-c01 E1 #31 (`e1q2`) | "A Kinesis data stream returns ProvisionedThroughputExceededException for one partition key…" | Throttling and rate limits are a named skill in domain 1 (34%). |
| 2 | dea-c01 E1 #1 (`e1q43`) | "A Lambda function must write to a DynamoDB table in the same account. … How should the function get its AWS credentials?" | IAM roles for services are a named skill, in domain 4 (18%). |
| 2 | dp700 E5 #18 (`e5q14`) | "A pipeline must log the unique run identifier to an audit table. Which expression should you use?" | Dynamic expressions are on the outline; the name of one system variable is a side detail. |
| 1 | dp700 E5 #19 (`e5q8`) | "A workspace must run Spark, pipelines and warehouses. What must the workspace be assigned to?" | No outline line covers capacity or licences. |
| 1 | dea-c01 E3 #39 (`e3q34`) | "SPICE datasets in QuickSight take hours to refresh fully, though only recent rows change." | A side detail of visualising data, in domain 3 (22%). |

## 4. Flags

Use only these eight names. A flag needs its threshold met and a note that someone else can check. Several flags can apply to one question.

| Flag | Definition | Raise it when |
| --- | --- | --- |
| `suspect-key` | The keyed answer looks wrong, or another option is the documented answer. | You opened the source page or the product's public documentation and found a statement that contradicts the key or supports another option. The note names the page and says what it states. If you cannot open pages, use `ambiguous` and say the key is unchecked. |
| `ambiguous` | More than one option is defensible as written, or the stem leaves out the fact that would decide. | You can write one sentence for a second option that a knowledgeable candidate would accept, using only the stem and the case, with no exotic edge case. A distractor whose own `why` line admits it works, with no stated criterion that rules it out, is strong evidence. |
| `low-context` | The stem gives no scenario or constraint. | `context` is 1. Always then, and never otherwise. |
| `trivial` | Recall with nothing to know at this certification's level. | `difficulty` is 1 and one of these holds: the fact is a name, version, screen location or limit that drives no decision; a candidate one level below this certification would answer without study; or the fact needs no knowledge of the platform even against the strongest real alternatives, because the answer is what any practitioner does on any platform (bind parameters against SQL injection). An option's name that gives the answer away is `giveaway` and never a reason for `trivial`. "Skills: trivial or not" below draws the line for SQL, code, modelling, networking and access control, and the record says which side the question is on. A question that is easy only because its distractors are weak or its stem restates the key is `giveaway`, not `trivial`. Both apply when both hold. |
| `off-outline` | The product, feature or task tested cannot be traced to the official outline, or the outline lists it as out of scope. | `significance` is 1, and you looked for a matching line in the skills, task statements and in-scope lists and found none. A side detail of an in-scope product is significance 1 without this flag. A service's own API or helper for an in-scope task (reading a Glue job's arguments) is not out-of-scope language syntax. When torn over whether a line covers it, score significance 2 with no flag. |
| `stale` | A renamed product, a changed default or limit, a retired or superseded feature, a version or preview status that has moved on. | The vendor's current page or the current outline shows another name, value or status than the stem, the key or the key's explanation uses as current. This includes a key that is a service the vendor has closed to new customers. The note says where, gives the current one and names the page. An outdated name or a closed feature that appears only in a distractor is not flagged per question: tell the bank's owner once for the whole bank. A caveat the question merely leaves out (preview, limited to an older runtime) is not `stale`. |
| `giveaway` | The wording, the length or the option pattern gives the answer away. | The record of "The `giveaway` test" below says so: every wrong option falls, or a cue points at the key alone. Never decide it any other way. Every `giveaway` also has a level, `rewrite` or `minor` (step 5 of the test). |
| `duplicate` | Tests the same fact or decision as another question in the same track, paraphrases included. | A learner who got the other question right would get this one right for the same reason, with the same answer. The keyed feature or value is the same and the requirement that makes it win is the same, even when the scenario, source system or object differs. The flag goes on the later question (higher exam, then higher display number), and the note names the earlier one as `E<exam> #<n> (<id>)`. |

| Flag | Example | Note it would carry |
| --- | --- | --- |
| `suspect-key` | A dp700 question, since rewritten: "How should Spark notebooks reach the firewall-enabled storage account?" | "Key is trusted workspace access. learn.microsoft.com/fabric/security/security-trusted-workspace-access limits it to shortcuts, pipelines, semantic models, COPY and AzCopy, and sends Spark to managed private endpoints, which is not an option." |
| `ambiguous` | A dea-c01 question, since rewritten: "A quick quality check on a 10 TB Athena table should read a random ~1% of rows. Which clause should you use?" | "D (WHERE rand() > 0.99) also returns a random 1% and its why line says it works. The stem gives no criterion that separates it from the key." |
| `low-context` | dp700 E3 #44 (`e3q11`): "Which function definition is valid for a warehouse row-level security predicate?" | "No scenario: asks for the required form of a predicate function. Acceptable recall." |
| `trivial` | dp700 E6 #7 (`e6q31`): complete a T-SQL query with `WHERE` and `HAVING`. | "Foundational T-SQL; a candidate one level below answers it without Fabric knowledge." |
| `off-outline` | dp700 E5 #19 (`e5q8`): "A workspace must run Spark, pipelines and warehouses. What must the workspace be assigned to?" | "No line of the skills measured covers capacity or licence requirements." |
| `stale` | dea-c01 E2 #39 (`e2q5`): the key is "AWS Snowball Edge devices" for a 500 TB offline move. | "docs.aws.amazon.com/snowball/latest/developer-guide/whatisedge.html says Snowball Edge is no longer available to new customers." |
| `giveaway` | dea-c01 E1 #40 (`e1q31`): a Glue job must run after two others succeed, "with no extra services". Options: Amazon Macie; a Lambda function that sleeps; a Glue workflow; two schedules five minutes apart. | "A is an unrelated security service, B and D fail on plain logic, and C is the only Glue option." |
| `duplicate` | dea-c01 E7 #7 (`e7q29`): "A DynamoDB table holds millions of orders; queries need only the few thousand with status OPEN." | "Same decision and answer as E5 #35 (e5q30): a sparse GSI on an attribute only open orders carry." |

### The `giveaway` test

Do this for every question, before reading the `why` lines, and write it down in the `test` field of the score line (section 5). The flag follows from the record; it is not a separate judgement. The reader to keep in mind knows the subject area but has never used this product:

| The reader knows | The reader does not know |
| --- | --- |
| Standard SQL: joins, grouping, window functions, `NULL` handling, `GRANT` | Which functions a product's dialect has, how many arguments they take, and which syntax it accepts |
| Programming in general: conditions, loops, types, that a time can't be compared with a duration | The functions and operators of DAX, KQL, Spark or a vendor's command line and SDK |
| Star schemas: grain, facts and dimensions, keys, bridge tables, history kept in new rows | Which of two working designs the product's guidance prefers |
| Networks, access control, backup, and cloud services as kinds of thing (a virtual machine, object storage, a queue) | What a named service, role, tier or setting does, supports, costs or is limited to |

**Step 1: one line per wrong option.** Each line starts with a verdict and gives its reason in a few words.

| Verdict | Write it when | The reason names |
| --- | --- | --- |
| `falls:` | The reader rules the option out from its own words. It contradicts something the stem says; its generic wording shows that it does another job (a log, a backup, a storage class, a chart setting); or no practitioner would do it on any platform. | The words of the option, and what they clash with |
| `stays:` | Ruling the option out takes a fact about the product: what a named feature does, supports, costs or is limited to. | That fact |

**Look in the option's own words first.** Often an option can be ruled out both by its words and by a product fact. Write `falls:` as soon as its words are enough, and `stays:` only when you looked and found nothing in them. dp600 E2 #31 (`e2q20`) asks for a role for a colleague who "must not give it to anyone else": Owner, Admin and "User with resharing" fall by their names, whatever the product's roles really are. An option doesn't fall because it sounds unlikely or because the key sounds better: the reason has to hold for a reader who can't see the key.

The reason decides the verdict. If you can't name the product fact that a `stays:` needs, the option falls. If the reason you wrote for a `falls:` is a product fact ("this feature reads only files"), the option stays. A `why` line is often a product fact even when the option looks weak to someone who knows the product.

**Step 2: the cue.** Write `none`, or the words of the stem and the words of the key that match, as `<stem words> = <key words>`. A cue counts only when the key alone restates the stem's need in plain words or names the mechanism the stem already used, and no wrong option addresses that need. The reach of a cue:

- **Names count when they contain the stem's own word** for the need. dp600 E2 #46 (`e2q19`): "50,000 events per second" = "eventhouse", among a lakehouse, a warehouse and a SQL database. dp600 E7 #14 (`e7q44`): "only to the measures" = "ISSELECTEDMEASURE".
- **A name the reader must already know does not count** (MSK for Kafka), nor does a shared generic noun (capacity, pipeline, run) or the word for the kind of thing the stem asks for ("which store", "which policy").
- **One wrong option is enough to break it.** There is no cue when a wrong option repeats the same words or also meets the need as the stem states it, even if a product fact excludes that option. dp600 E2 #47 (`e2q24`) wants data "kept current … without building pipelines": Mirroring says so, but a shortcut would give that too. dp600 E7 #25 (`e7q35`) wants values "from 10 to 20", and a wrong option reads `from 10 to 20`.

**Step 3: the flag.** Raise `giveaway` when every wrong option falls, or when there is a cue. Otherwise don't, even if all but one fall: that leaves a guess, not a giveaway.

**Step 4: the `trivial` line.** Once the difficulty is scored, and only when it is 1, add `trivial` to the record: `yes: <the clause of the flag table that holds>` or `no: <what the candidate has to know>`. The flag follows from it.

**Step 5: the level.** Only when the flag is raised, add `level` to the record: `rewrite: <what gives it away>` or `minor: <the named thing the reader must know, and what about it>`. It says how badly the question needs work. The next part has the rule.

| Kind | Lines in the record | `giveaway` when |
| --- | --- | --- |
| `s`, `m2`, `m3` | One per option that is not keyed, by letter | Every one falls, or a cue |
| `yn` | One per statement, by number. `falls:` when the stem or another statement answers it, or it contradicts itself; otherwise `stays:` | Any statement falls. The note names it |
| `dd` | One per blank, by number. `falls:` when every wrong choice of the blank falls | Every blank falls, or a cue |
| `order` | None, only the cue | The stem states the sequence |

**Code and modelling.** The skill tested is often one this reader has, so ask where the option fails:

| The option fails on | Verdict | Example |
| --- | --- | --- |
| Logic that is the same in every language, or standard SQL: it filters nothing, compares a time with a duration, partitions by the wrong column, uses the wrong aggregate | `falls:` | dp600 E7 #38 (`e7q38`): `where Ts > 7d`; dp600 E7 #6 (`e7q6`): a share of the year divided by `COUNT(*)` |
| The dialect: a function or syntax that doesn't exist there, an argument count, how a function treats several values | `stays:` | dp600 E7 #13 (`e7q30`): `ISNULL` with three arguments, a limit of T-SQL; dp600 E7 #48 (`e7q47`): `VALUES` fails when there are several |
| The grain or the keys of a star schema | `falls:` | dp600 E2 #42 (`e2q33`): an order number as an attribute of the customer |
| The product's preference between designs that both work | `stays:` | dp600 E7 #47 (`e7q28`): keep a snowflaked geography table |

### The level of a `giveaway`

Now take away one more piece of what the reader knows: the last row of the table that opens "The `giveaway` test", networks, access control, backup and cloud services as kinds of thing. This reader still knows SQL, programming and star schemas, and reads everyday words. Can they still find the key?

| Level | Write it when |
| --- | --- |
| `rewrite` | Yes, in one of two ways. **By the options:** every wrong option falls on everyday words, on plain logic between the stem and the option, or on standard SQL, programming or star-schema knowledge. **By the cue:** the key repeats an everyday word or a number from the need in the stem, and that is enough to pick it. |
| `minor` | No. At least one step takes knowing what a named or technical thing is, if only in general: that a CDN caches responses, that flow logs record network traffic, that IAM controls access. |

Look for a `rewrite` reason first, and write `minor` only when you can name the thing the reader must know. How the words count:

- **A name made of everyday words counts for what it says** (Owner, Govern, Keep duplicates, Remove other columns). A name that needs a technical word to be understood (firewall, VPC, CDN, egress, IAM) does not.
- **One wrong option that takes such knowledge is enough for `minor`**, unless the cue alone gives `rewrite`.
- **The cue has to repeat the word or the number**, in any form of the word (governance = Govern). A synonym (read = access) or a repeated product or technical name (VPC = VPC) makes the flag but not `rewrite`.
- For `yn`, judge the statement that falls; one that reaches `rewrite` is enough. For `dd`, every blank has to reach it, or the cue.

The bank's owner labelled these ten questions, and the rule was written to fit the labels:

| Level | Question | What decides it |
| --- | --- | --- |
| `rewrite` | dp600 E2 #14 (`e2q21`) | Cue in an everyday word: "governance insights" = "Govern" |
| `rewrite` | dp600 E2 #11 (`e2q23`) | Cue in a number: "within about 10 minutes" = "Lower TargetLatencyInMinutes to 10", although two options need product facts |
| `rewrite` | dp600 E2 #45 (`e2q25`) | Standard SQL: a saved `SELECT`, a view and a table-valued function change no table |
| `rewrite` | dp600 E7 #40 (`e7q26`) | Everyday words: to inspect duplicates you keep them; top rows and errors are something else |
| `rewrite` | dp600 E7 #32 (`e7q31`) | Logic: hiding or filtering rows removes no column, and removing 52 one by one is not easy to maintain |
| `rewrite` | gcp-ace E3 #38 (`e3q26`) | Logic: one role for both groups can't separate them, and D has them the wrong way round |
| `rewrite`, only just | gcp-ace E6 #40 (`e6q44`) | Logic: Owner is not "only", people are not added to a tag on a machine, and one role per VM is unworkable. It is close because the reader has to guess what a network tag is |
| `minor` | gcp-ace E3 #10 (`e3q23`) | The cue is "controlled with IAM": the reader must know that IAM decides who may do what |
| `minor` | gcp-ace E3 #26 (`e3q39`) | The reader must know that firewall and flow logs record network traffic. "Data Access" for "who read objects" is a synonym |
| `minor` | gcp-ace E6 #6 (`e6q16`) | The reader must know what a CDN and a domain mapping do. "VPC" is repeated, but it is a technical name |

Two records, the first at difficulty 1 and the second at 2:

- dea-c01 E1 #40 (`e1q31`), key C, `giveaway`: `{"A": "falls: Macie is a security service, the stem asks for job order", "B": "falls: a function that sleeps is no way to wait for jobs", "D": "falls: five minutes apart does not wait for success", "cue": "none", "trivial": "no: which Glue feature chains jobs is a design decision", "level": "rewrite: 'no extra services' rules out A and B, and a fixed five minutes does not wait for success"}`
- dea-c01 E6 #7 (`e6q20`), key A, no flag: `{"B": "falls: replicating DynamoDB tables is another job", "C": "falls: a nightly copy is not live and loads the data first", "D": "stays: Spectrum reads files in S3, not databases", "cue": "none"}`

### Telling flags apart

- **`suspect-key` or `ambiguous`.** `suspect-key` when a public page contradicts the key. `ambiguous` when the key holds but another option holds too. Never both.
- **Not ambiguous.** A second option works, but the stem states the criterion that rules it out ("least effort", "lowest cost", "without a pipeline").
- **Check the outline before `off-outline`.** A topic can look foreign and still be listed. dea-c01 E8 #31 (`e8q29`) asks about lineage for a machine learning model, and E7 #3 (`e7q42`) compares managed and unmanaged services under an authentication topic. The exam guide names both skills.
- **`giveaway` and difficulty.** Score difficulty as the question stands, after the one-level drop of section 3, so a giveaway usually scores 1 or 2. dp700 E4 #48 (`e4q46`) asks for a way to return repeated query results faster, and only one option is a performance feature.
- **`duplicate` is narrower than "same topic".** A bank of eight exams should come back to core skills. dp700 E1 #19 (`e1q32`) and E2 #12 (`e2q29`) share one list of window types, but one asks for a hopping window and the other for a session window: not duplicates. Not duplicates either: the same feature chosen for another reason (persistence against sharing, cost against latency). For kinds with several parts, all keyed picks of an `m2` or `m3`, all blanks of a `dd` or most statements of a `yn` must repeat. One matching statement in a `yn` set does not make a duplicate, in either direction: dp600 E7 #19 (`e7q12`) keys certification per domain, which is only statement 3 of E7 #17 (`e7q11`). The keyed answer must be the same too, so one fact asked from its two sides (which file type fits, what that file does when opened) is not a duplicate. An `order` question with the same sequence plus one obvious step is a duplicate. Open the earlier question before flagging; a remembered description of it is not enough. Duplicates are judged inside one track only.

### Recall: fine, low-context or trivial

| Case | Scores and flags | Example |
| --- | --- | --- |
| The outline line is itself recall ("describe", "define"), or the fact drives a design or troubleshooting decision | Difficulty 1. If context is 1, `low-context` with a note that ends "acceptable recall" and gives the reason. Not `trivial`. | dea-c01 E8 #7 (`e8q1`): the write and read limits of one Kinesis shard. They decide the shard count. |
| A decision skill asked with no situation | Difficulty 1, context 1, `low-context`. Not `trivial`. | dp700 E3 #44 (`e3q11`): which function definition a row-level security predicate needs. |
| Nothing to know at this level | Difficulty 1 and `trivial`, plus `low-context` only if context is 1. | dp700 E6 #7 (`e6q31`): context 2, `trivial`. |

**Skills: trivial or not.** A question on SQL, DAX, KQL, Python, modelling, networking or access control is not trivial because "any practitioner knows SQL". It is trivial when the skill sits below this certification's level, which the outline's audience profile and skill lines decide.

| Trivial at an associate level | Not trivial at an associate level |
| --- | --- |
| Filter, group, sort, `WHERE` against `HAVING`: dea-c01 E2 #8 (`e2q17`) | Window functions, running totals, ranking inside a group: dp700 E4 #21 (`e4q25`) |
| Replace a null with `COALESCE`: dea-c01 E8 #8 (`e8q35`), dp600 E7 #13 (`e7q30`) | A function particular to the platform's language: `TOPN` in dp600 E2 #8 (`e2q38`), `ago` in dp600 E7 #38 (`e7q38`) |
| Drop a column nobody uses, or keep only the ones needed: dp600 E7 #3 (`e7q3`), E7 #32 (`e7q31`) | A modelling pattern with a name of its own: a degenerate dimension in dp700 E6 #17 (`e6q22`) |
| Read an error text that states its own fix: dp700 E7 #22 (`e7q42`) | A fact about how the product stores, deploys or limits something, even a small one that drives a decision: dp600 E7 #20 (`e7q13`) |
| Networking that is the same everywhere, such as a routing protocol for routes that change: gcp-ace E6 #35 (`e6q24`) | How a platform's own service joins a network: gcp-ace E6 #6 (`e6q16`) |
| Add the one narrow role a new task needs to the identity already in use: gcp-ace E6 #19 (`e6q50`) | How the platform's grants combine or pass down its hierarchy: gcp-ace E3 #46 (`e3q42`) |

The right-hand column says only that `trivial` is off. Such a question may still be difficulty 1 and `giveaway`.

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
| AWS | Amazon QuickSight | AWS Quick Sight, a feature of AWS Quick (the exam guide's skill lines still say Amazon QuickSight) |
| AWS | CloudTrail Lake, Snowball Edge, S3 Select, S3 Object Lambda, Glue for Ray | Closed to new customers |
| Microsoft | Fabric "Data workflow" | Apache Airflow job |

Also check runtime and version numbers named in a stem (dp700 E3 #22, `e3q9`, names Spark runtimes), features described as preview, defaults and limits quoted as numbers, and services the vendor has stopped offering to new customers.

### Findings that have no flag

A wrong or misleading `why` line or explanation under a correct key, and a wrong topic or domain tag, have no flag. Write them in `note` with `flags` empty, starting with `rationale:` or `tagging:`. For example, a key can be right while its `why` line says that turning a setting on does what the documentation says turning it off does. The report lists these under "Other notes".

## 5. Score format

One JSON object per line in `docs/audits/<track>.scores.jsonl`:

```json
{"exam": 1, "id": "e1q5", "n": 4, "difficulty": 2, "context": 1, "significance": 3, "flags": ["low-context"], "note": "…", "rubric": 5, "test": {"A": "falls: …", "B": "stays: …", "D": "falls: …", "cue": "none"}}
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
| `rubric` | Integer | The version of this rubric, `5`. The same on every line of a file. |
| `level` | String | `rewrite` or `minor`, exactly when `flags` has `giveaway`. Leave the key out otherwise. |
| `test` | Object | The `giveaway` record of section 4: one entry per wrong option (statement for `yn`, blank for `dd`), `falls: <why>` or `stays: <why>`, plus `cue`, `trivial` when `difficulty` is 1, and `level` when the flag is `giveaway`. No entry for the key. |

Rules for the file:

- Every question of the track appears exactly once. Scores are whole numbers, not strings or decimals.
- One object per line, valid JSON, no code fences, no comments, no trailing commas, no line breaks inside a note.
- Notes name no AI tool or model, and never mention real exam content.
- `python3 tools/audit.py report <track>` validates the file. It fails on a line that is not JSON, an unknown or repeated question, a missing question, a score out of range or not an integer, an unknown flag, and a flag without a note. It prints up to 40 problems per run.
- It also enforces the flag rules of section 4: `low-context` exactly when `context` is 1; `trivial` only at `difficulty` 1; `off-outline` only at `significance` 1; never `suspect-key` together with `ambiguous`. Check them yourself before writing a line.
- From version 3 on it also fails when `test` is missing or incomplete, and when the record and the `giveaway` flag disagree. From version 4 on the same holds for the `trivial` line, and from version 5 on for the `level` line and the `level` key. Files scored under older versions have no `rubric` or `test` and stay valid; one file never mixes versions.

## 6. Process

1. Build the site data, which the audit reads: `pip install -r requirements.txt` once, then `python3 build.py`.
2. Dump the bank into a scratch directory outside the repository: `python3 tools/audit.py dump <track> <dir>`. It writes `exam1.txt` to `examN.txt` (every question with its id, kind, topic, domain, stem, options, key, `why` lines, explanation and source) and `similar.txt`.
3. Read the official outline, whose URL is the second line of every dump file. Note the domain weights, the skill lines and any out-of-scope list.
4. Read `similar.txt`, using the table below.
5. Score exam by exam, in order. Before each exam, re-read the anchors in section 3 and the flag table in section 4. After each exam, append its lines to `docs/audits/<track>.scores.jsonl` (create `docs/audits/` if needed), so a stopped run can resume where it left off.
6. While scoring, keep a working list with one line per question: the decision or fact it tests and its reference, for example `inferred member for an early fact row: E1 #42 (e1q24)`. Check each new question against the list.
7. Run `python3 tools/audit.py report <track>`. (`python3 tools/audit.py check <track> <file>` validates a scores file kept elsewhere and writes nothing; add `--exams 2,7` when it covers only those exams.) Fix what it reports until it passes. It writes `docs/audits/<track>.md`; never edit that file by hand.
8. Hand over the scores file and the report. Changing questions is separate work for the bank's owner.

`similar.txt` comes from `python3 tools/check_questions.py --similar`. It compares stems by shared three-word sequences and option lists by shared options, and lists a pair when either score reaches 0.6. It catches literal repeats and reused option lists only.

| What `similar.txt` shows | Usually means | What to do |
| --- | --- | --- |
| Stem score of 0.6 or more | A literal or near-literal repeat | Read both. `duplicate`, unless the changed words change the answer. |
| Option score of 0.6 or more with a low stem score | One option list used for different questions: the four workspace roles, the window types, the workflow states | Read both. Often fine. `duplicate` only when they ask for the same decision with the same answer. |
| A pair that is not listed | Nothing | Paraphrases are never listed. Finding them is the reviewer's job, with the working list of step 6. |

Three dp700 pairs show the range. `E1 #19 (e1q32) ~ E2 #12 (e2q29)` has an option score of 1.00 and is fine: two window types, two answers. `E2 #5 (e2q5) ~ E8 #13 (e8q17)` has the same option score and is fine too: one keys Contributor, the other Admin. E2 #50 (`e2q14`) and E6 #30 (`e6q15`) test one decision, a table-level `DENY` over a schema-wide `GRANT`, and `similar.txt` does not list them. For a wider net, run `python3 tools/check_questions.py --similar --threshold 0.4 <track>`.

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
- In a sound bank, most questions carry no flag apart from `low-context`. If more than a third of an exam has other flags, re-read the thresholds once, then keep what they give. There is no quota in either direction: a bank with weak distractors can earn `giveaway` on more than half its questions, as `dea-c01` does.

## 8. Running it with any tool

| Role | Who | How many | Does |
| --- | --- | --- | --- |
| Rubric author | A top-tier model | One | Samples the banks and writes or revises this file. Runs again only when a scale, a flag or an anchor changes. |
| Scorer | A lower-cost model | One per track | Scores every question of its track and writes that track's scores file. Tracks are independent, so scorers run in parallel. |
| Second scorer | A top-tier model | One per track | Scores two exams of the track without seeing the first scores. `python3 tools/audit.py compare <a> <b>` measures the agreement, with a 95% interval for each kappa. Below a kappa of 0.6 on "any flag", the track's scores are not ready to act on. |
| Checker | A person | One | Opens the cited page for every `suspect-key` and `stale`, and settles what the two scorers disagree on. |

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
3. For each exam, in order: re-read the anchor tables in sections 3 and 4 of the rubric, then for
   every question settle your own answer, write the giveaway record, score it, and append one JSON line per question to docs/audits/<track>.scores.jsonl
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

## 9. Changes

Version 5 (2026-12) comes from pass 2 of [the rubric passes](audits/rubric-passes-2026-12.md), on `gcp-ace` exams 3 and 6, and from ten questions the bank's owner labelled (#111).

| Change | Why | Questions behind it |
| --- | --- | --- |
| `trivial`: the clause "the plain meaning of an option's name among its real siblings" is dropped | "Real sibling" had two readings, which caused 23 of the 25 `trivial` disagreements that came from the rubric. All 23 questions are `giveaway` as well, so no finding is lost | gcp-ace e3q5, e3q11, e3q17, e3q26, e3q33, e3q34, e3q39, e3q41, e6q1, e6q5, e6q6, e6q12, e6q16, e6q27, e6q29, e6q31, e6q33, e6q36, e6q38, e6q40, e6q42, e6q45, e6q49 |
| `trivial`: lines for networking and access control in the table of skills | The table had neither, which caused the other two | gcp-ace e6q24, e6q50 |
| `giveaway` has two levels, `rewrite` and `minor`, with their own line in the record and a `level` key, both checked by `tools/audit.py` | The flag stood on 104 of the 180 questions settled in the two passes, too many to rewrite and not equally bad | Labelled `rewrite`: dp600 e2q21, e2q23, e2q25, e7q26, e7q31; gcp-ace e3q26, e6q44 (only just). Labelled `minor`: gcp-ace e3q23, e3q39, e6q16 |

Version 4 (2026-12) comes from the 35 disagreements that pass 1 traced to the rubric, on `dp600` exams 2 and 7. The decisions are in `docs/audits/rubric-passes-2026-12/pass-1/adjudication.jsonl`. No flag or scale changes its meaning.

| Change | Two readings in version 3 | Disagreements behind it (dp600) |
| --- | --- | --- |
| `trivial`: a table of skills on both sides of the line | "What any practitioner does on any platform" covers all SQL, DAX and modelling, against only what sits below the certification | e2q33, e2q34, e2q38, e7q3, e7q6, e7q13, e7q28, e7q30, e7q31, e7q35, e7q38, e7q49 |
| `trivial` has its own line in the record at difficulty 1, checked by `tools/audit.py` | As above. The written `giveaway` record cut that flag's errors in pass 1, so the same is tried here | As above |
| `giveaway`: look in the option's own words first, `stays` only when they are not enough | An option excluded both by its words and by a product fact got whichever reason the scorer thought of | e2q20, e2q41, e2q46, e7q3, e7q16, e7q24, e7q31 |
| `giveaway`: a table of what the reader knows | "SQL, modelling" with no limit, so every wrong option of a SQL or modelling question falls, against none | e2q33, e2q34, e7q6, e7q28, e7q30, e7q38, e7q47 |
| `giveaway`: code and modelling options are judged by where they fail | "Any reader of that language family" with no example, and no rule for modelling | As above |
| Cue: a name that contains the stem's word counts; one wrong option that repeats or meets the need breaks it | "Product name the reader must know" against the word in plain sight; "no wrong option addresses that need" read loosely | e2q19, e2q24, e7q12, e7q35, e7q39, e7q44 |
| `duplicate`: one statement of a `yn` is not enough, and the keyed answer must be the same | The same fact against the same question | e7q12, e7q16, e7q47 |

Version 3 (2026-12) comes from the same runs as version 2. It changes how two flags are found, not what any flag or scale means.

| Change | Evidence in the proof of concept | Disagreements behind it |
| --- | --- | --- |
| `giveaway` is a written record, one line per wrong option plus the cue, and the flag follows from it | `giveaway` was disputed in 380 of 447 questions. The lower-cost runs were nearly always right when they raised it, but found only 26 and 16 where 129 and 238 stood: the test was probably skipped rather than misread | dp700 e5q12, e3q33, e4q46; dea-c01 e1q31, e3q15, e6q26 |
| `falls` and `stays` each need a named reason, which decides the verdict | 42 disputed `giveaway` flags were dropped, 41 of them under the threshold ruling: a real alternative survived | dea-c01 e6q20, e7q4, e7q18; dp700 e1q43 |
| What the record holds for `yn`, `dd` and `order`; a `dd` counts when every blank falls | Version 2 gave a rule for `yn` only | dp700 e7q10, e8q50 |
| Answer before reading the key; explanations are not evidence | No run raised `suspect-key` on 800 questions, and the lower-cost scorers opened few source pages | None: nothing was raised to disagree on |
| `rubric` and `test` in the score line, checked by `tools/audit.py` | A skipped step has to be visible | As the first row |

Version 2 (2026-12) comes from the disagreements between independent runs over `dp700` and `dea-c01`: 447 of 800 questions had a disputed flag or difficulty. Each change names disagreements that motivated it. The runs and every decision are in `docs/audits/poc-2026-12/`.

| Change | Two readings in version 1 | Disagreements that motivated it |
| --- | --- | --- |
| `giveaway`: all distractors fall, or a cue points at the key alone; a test to run on every question | "Two of three distractors fall" against "the key can really be picked" | dp700 e1q43, e2q44, e4q5; dea-c01 e6q20, e7q18, e7q4 |
| Difficulty drops one level exactly when `giveaway` stands | Stacked deductions against none | dp700 e3q1, e8q46, e8q49; dea-c01 e2q41, e5q23, e6q4 |
| `trivial` is about the fact, `giveaway` about the wording and options | Every easy question is trivial against only an easy fact | dp700 e4q22, e5q6, e4q49; dea-c01 e3q27, e4q47, e7q32 |
| Context 1 for a thin scenario | Any actor makes it 2 against what decides the answer | dp700 e2q15, e1q23, e3q15; dea-c01 e3q6, e5q2, e6q30 |
| Context of Yes/No questions follows the statements | A scene makes it 2 against general facts are 1 | dp700 e1q36, e2q7, e4q41 |
| Context of `order` questions is 2 | A one-line task is 1 against the task is the deciding element | dp700 f4, f5, f7, e6q24, e8q13 |
| `stale` covers the stem, the key and the explanation, not distractors | "Anywhere in it" read literally against only what misleads a learner | dp700 e4q43; dea-c01 e1q5, e1q21, e2q19, e4q8 |
| `duplicate`: same answer for the same reason, with rules for multi-part kinds; open the earlier question | Same feature against same decision | dp700 e2q49, e7q19, e7q12, e4q2, e8q41; dea-c01 e7q24, e5q29, e8q28 |
| Anchors are illustrations, and those whose question was rewritten are replaced | The anchor's old scores against the question as it now reads | dea-c01 e1q43, where one run repeated the anchor's note about distractors that are no longer there; dp700 e8q17 |
| `off-outline` needs a failed search of the outline; a service's own helper is in scope | Any minor fact against no outline line | dp700 e5q8, e7q49; dea-c01 e8q33 |
| No implied cap on flags; a second scorer on two exams | The "more than a third" line can read as a limit | The lower-cost runs raised 26 and 16 `giveaway` flags where 129 and 238 stood |
