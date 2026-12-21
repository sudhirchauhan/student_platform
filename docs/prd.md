# Deutsch Lernatelier
## Product requirements • Paper-first German learning with mandatory spoken interaction

**Version 2.0 • 21 December 2026 • Build specification for a private family pilot**

| Decision | Product commitment |
|---|---|
| Launch audience | First year of Orientierungsschule, Niveau I, German-speaking Valais. Swiss Standard German, de-CH |
| Learner promise | Read and annotate printed texts, think and write by hand, scan work, receive feedback, rewrite on paper and demonstrate skills in new written and spoken contexts |
| Parent promise | Assign school or original material, inspect the evidence for every mark, resolve uncertain readings and see what to practise next |
| Hosted inference | OpenRouter-compatible Python adapter. Select models per task by evaluation. No Swiss hosting requirement for the private pilot |
| Delivery priority | Ship one complete print–scan–assess–rewrite lesson first. Expand through reusable content and rubrics |
| Technology | Django, DRF, Datastar PWA, PostgreSQL. Existing open-source components and hosted open models only. No training or GPU operations |
| Release boundary | Written paper workflow first; conversation, listening, dictation and speaking are mandatory V2 capabilities, not optional product enhancements |

**Contents** — 1 Scope · 2 Curriculum · 3 Lesson design · 4 Learner and parent journeys · 5 Paper and offline · 6 Grading · 7 Privacy · 8 Build contracts · 9 Quality · 10 Delivery · 11 V2 · 12 Sources

## 1. Scope and release decisions

The first release must make the feedback useful even when a child understands a story but struggles to express the answer grammatically. The core measure is whether the child can apply a correction independently in a new sentence several days later.

**First usable pilot (P0)** includes practice and revision, one complete lesson, A4 worksheets, offline drafts, photo/PDF submission, literal transcription with human confirmation, automated text assessment where validated, manual review and a parent summary. Handwriting is the default; optional typed answers support accessibility or lack of a printer. A mixed submission is supported.

**Complete V1 (P1)** adds the full starter collection below, parent-created school work, personalised vocabulary review, optional timed assessments, annotated page feedback, school preparation and progress exports. P1 is part of V1. Release it incrementally after the pilot.

**Deferred to mandatory V2** are conversation, listening, dictation, pronunciation and audio submission. **Excluded from V1** are avatars, camera monitoring, social features, school administration, commercial tenancy, a general visual course builder and unrestricted generation of graded exercises. The camera is available only for a learner-initiated page capture. A parent can author an assignment in a form. Curriculum maintainers can publish versioned Markdown and YAML.

### Paper-first product contract (supersedes earlier equal-medium UX)

- Four home actions only: **Lernblätter / Worksheets**, **Arbeit abgeben / Submit work**, **Rückmeldungen / Feedback**, **Sprachstudio / Language studio**. The studio is marked planned during written V1 and enabled in mandatory V2. Guardian and settings are secondary, behind a menu.
- The ordinary written session is Prepare → Print → Read → Think → Handwrite → Scan → Assess → Print corrections → Rewrite → Scan again → Transfer. No device is needed during reading or handwriting. No unsolicited assistance or continuous digital feedback. Optional digital alternatives remain accessible without becoming the default.
- Use a white, black-ink A4 reading booklet with 18–22 mm proposed margins, readable 12–13 pt body text, single column, paragraph numbering, no decorative art, ample blank margins for annotation, clearly numbered tasks and generous ruled or blank answer space. Provide separate source, task, notebook continuation and correction pages. Never print private marking guides or solutions in learner packs. Print preview reports page count and supports daily or weekly packs.
- All learner screens are quiet: one task or primary action, no fixed sidebars in activity views, no badges, animations, illustrations unrelated to the task, charts or promotional widgets. Use warm ivory, dark text, restrained sage accents and text status labels. German-only by default; bilingual labels in specifications, English instruction help on request.
- Paper feedback is the normal output: downloadable annotated copy plus a separate improvement sheet with one actionable prompt per issue, space for a rewritten answer and a new transfer task. A correct content answer remains correct even if its grammar needs practice. Preserve all original scans and revision links; a correction is not independent mastery.
- Support ordinary notebooks and existing school assignments, not just generated templates. Guardian maps page regions to item IDs when association is uncertain. A missing page or unreadable word stays pending, never silently scored zero. A parent can confirm literal transcription without asking the child to retype the whole assignment.
- Proposed success metrics: proportion of written study completed on paper, time away from the screen, scan-to-feedback time, correction completion, independent transfer after seven days, and parent verification effort. Do not monitor the child with cameras or device surveillance; use optional self-reported study time and submission modality.

### Rules that apply everywhere

- All educational answers are constructed by the learner. No multiple choice, true/false, matching, answer banks, drag-to-order, clickable corrections, prefilled answers or suggested completions. This applies to imports, generated content, exams, paper and revision. A gap is allowed only when the learner supplies the missing form unaided.
- Transform imported selection tasks into open prompts for parent approval before publication. Never show the original options in the learner copy. If safe extraction fails, keep the source parent-only and request a rewritten task.
- German instructions and feedback first. Optional English support explains the instruction without solving the exercise. Record content-bearing assistance. Accessibility changes to layout or time do not reduce mastery.
- Preserve first attempts. A hint, worked example or disclosed solution cannot turn a later correction into an independent success on the same item.
- Report evidence only for skills the task measures. Never issue an official school grade, diagnose a learner or infer intelligence.

## 2. Curriculum and launch content

Use the [Valais Lehrplan 21, Deutsch](https://vs.lehrplan.ch/container/VS_DE_Gesamtausgabe.pdf) as the framework. Cycle 3 spans several years. Niveau I is the target difficulty for this product. The sequence, exercise counts and marking policies below are editorial proposals. They do not establish an official OS1 annual sequence or textbook alignment.

### Curriculum crosswalk

| Reference | V1 task family | Example of learner production | What earns credit |
|---|---|---|---|
| D.2.A.1 | Reading foundations | Explain an unfamiliar compound using its parts and surrounding sentence | Meaning fits the passage. No inference about oral fluency |
| D.2.B.1 | Informational texts | Compare two timetables, explain a missed connection and cite the times | Accurate extraction, integration, units and conclusion |
| D.2.C.1 | Literary comprehension | Explain a motive using two details from the story | Plausible inference supported by the text |
| D.2.D.1 | Reflection on reading | Describe what was confusing and how rereading changed your interpretation | Specific strategy and observable result |
| D.4.A.1–B.1 | Written foundations and text patterns | Write a legible short note, then adapt it as a formal email | Appropriate structure, audience and wording. Legibility separate |
| D.4.C.1–D.1 | Planning and drafting | Produce an outline and a coherent report from notes | Relevant ideas, order, transitions and independent wording |
| D.4.E.1–G.1 | Revision and reflection | Improve an unclear paragraph, proofread it and justify two changes | Content revision, formal correction and rationale recorded separately |
| D.5.A.1–B.1 | Investigating language and usage | Compare a message to a friend with one to a teacher | Identifies register and explains its effect |
| D.5.C.1 | Language structure and vocabulary | Generate a synonym and antonym, build a word family, explain a shift in meaning | Context, polarity, part of speech and productive use |
| D.5.D.1 | Grammar terminology | Transform a clause, name the case and justify the form with a test | Correct form, analysis and explanation |
| D.5.E.1 | Spelling conventions | Correct capitalisation, das/dass, doubled consonants, quotation and commas | Accurate correction and applicable rule |
| D.6.A.1, D.6.C.1 | Written literary response | Retell from another perspective or explain a poetic image | Textual fidelity, perspective, effect and supporting evidence |

Synonyms and antonyms are local practice objectives supporting broader competencies. Written responses cover only the written portion of the cited strands. D.1 and D.3 are reserved for V2. Do not mark an entire strand complete because one local task passed.

**Publication gate.** Store curriculum edition, strand, precise progression step where verified, local skill, difficulty, source rights, reviewer and review date. A draft mapping remains labelled provisional. Verify the step and expected difficulty with a German-speaking educator or the school plan before displaying a verified alignment badge. Track coverage as authored, reviewed, attempted and independently demonstrated.

### V1 content acceptance target

Publish eight original units of 24 tasks each, **192 core exercises**, plus two independent checks of 12 unseen tasks each. Each unit includes six reading questions, six vocabulary tasks, six grammar or spelling tasks, two short writing tasks, one planning prompt, one extended composition, one revision and one reading reflection. Every unit has a print version and a private marking guide. Avoid counting random variants as new content.

| Unit | Source and reading demand | Vocabulary and language | Extended product |
|---|---|---|---|
| 01 Alltag und Verantwortung | Narrative, cause and motive | Synonyms, antonyms, accusative, weil | Summary |
| 02 Freundschaft und Vertrauen | Two accounts of a disagreement | Emotion words, reported viewpoints, pronouns | Diary entry |
| 03 Unterwegs im Wallis | Timetable and service announcement | Compounds, time expressions, prepositions | Formal enquiry |
| 04 Wasser und Energie | Informational article and simple chart | Technical definitions, passive constructions, connectors | Explanation |
| 05 Eine Nachricht, zwei Perspektiven | Report and opinion column | Connotation, claims, fact and opinion | Supported position |
| 06 Die unerwartete Begegnung | Short story with implied ending | Precise verbs, tense consistency, direct speech | Perspective rewrite |
| 07 Sprache wirkt | Letter and informal message | Register, near-synonyms, das/dass, capitalisation | Revised letter |
| 08 Bilder in Worten | Short original poem and prose passage | Figurative meaning, word families, punctuation | Interpretation with evidence |

Each core task has a support variant and a transfer prompt in its authoring template. Review generated variants before grading them. Begin with literal retrieval, advance to connecting details, then require inference, justification and transfer. Offer short paragraphs, larger print and shorter sessions without changing the expected answer.

## 3. Pilot lesson ready for authoring

### 01 • Der vergessene Rucksack

The following compact original passage gives the team a stable fixture. Preserve paragraph identifiers on screen and paper. Use the same edition for the private marking guide.

**Absatz 1.** Um halb sieben klingelte Leons Wecker. «Nur noch fünf Minuten», murmelte er und zog die Decke über den Kopf. Als er wieder auf die Uhr schaute, war es sieben. Leon zog sich hastig an. Auf dem Küchentisch lag ein Zettel mit der Aufschrift «Rechner mitnehmen». Leon sah ihn, prüfte aber nur die Uhr. Er rannte zum Bus.

**Absatz 2.** In der Schule fragte Mia, ob sie seinen Taschenrechner kurz ausleihen dürfe. Erst da merkte Leon, dass sein Rucksack noch neben der Wohnungstür stand. In der ersten Stunde sollte die Mathematikprüfung stattfinden. Einen Augenblick lang wollte Leon behaupten, sein Bruder habe die Tasche versteckt. Dann erinnerte er sich daran, wie ungerecht er selbst einen falschen Vorwurf fand.

**Absatz 3.** Leon erklärte Frau Keller, was geschehen war. Sie lieh ihm einen Rechner. Die übrigen Aufgaben sollte er am Nachmittag nachholen. «Ich bin froh, dass du mir die Wahrheit gesagt hast», sagte sie. «Wie könntest du dir morgen selbst helfen?»

**Absatz 4.** Am Abend packte Leon sorgfältig seine Tasche. Er legte den Wohnungsschlüssel auf den Rucksack. Am nächsten Morgen griff er nach dem Schlüssel und musste lachen. Diesmal hatte er sogar Zeit, auf dem Weg zur Haltestelle die ersten Sonnenstrahlen auf den Bergen zu beobachten.

### Learner task sheet

| ID | Auftrag | Points |
|---|---|---:|
| R1 | Wie viel Zeit verging zwischen dem ersten Klingeln und Leons zweitem Blick auf die Uhr? Erkläre deine Rechnung. | 2 |
| R2 | Weshalb liess Leon den Rucksack zu Hause? Verbinde zwei Einzelheiten aus Absatz 1. | 3 |
| R3 | Warum wollte Leon seinen Bruder zuerst beschuldigen? Was hielt ihn davon ab? | 3 |
| R4 | Beurteile Frau Kellers Reaktion. Begründe dein Urteil mit zwei Einzelheiten aus dem Text. | 3 |
| R5 | Wie hilft der Schlüssel Leon am nächsten Morgen? Erkläre den Zusammenhang. | 2 |
| R6 | Was erfährst du durch den letzten Satz über Leons Morgen? Belege deine Deutung. | 2 |
| W1 | Erkläre «hastig» mit eigenen Worten. | 2 |
| W2 | Ersetze «sorgfältig» in Absatz 4 durch ein passendes Synonym. Schreibe den ganzen Satz. | 2 |
| W3 | Finde ein Gegenteil von «ungerecht». Verwende es in einem neuen Satz. | 2 |
| W4 | Formuliere den Satz mit «hastig» so um, dass Leon sich Zeit lässt. | 2 |
| W5 | Bilde zu «prüfen» zwei verwandte Wörter. Erkläre eines davon. | 3 |
| W6 | Was bedeutet «Vorwurf» in der Geschichte? Gib ein eigenes Beispiel. | 2 |
| G1 | Korrigiere «Leon sucht sein Rucksack» und begründe die Form. | 2 |
| G2 | Verbinde «Leon rennt. Er ist spät dran.» mit «weil». | 2 |
| G3 | Setze «Mia fragt nach dem Rechner» ins Perfekt. | 2 |
| G4 | Bestimme die Fälle in «Sie lieh ihm einen Rechner». Begründe deine Antwort mit Fragen. | 3 |
| G5 | Korrigiere «leon wusste das er zu spät war» und erkläre zwei Änderungen. | 3 |
| G6 | Schreibe Frau Kellers letzte Frage als direkte Rede mit einem vorangestellten Begleitsatz. | 2 |
| S1 | Schreibe Mia eine kurze Nachricht, in der Leon erklärt, was passiert ist. | 3 |
| S2 | Beschreibe in drei Sätzen eine andere Erinnerungshilfe. Erkläre, warum sie funktioniert. | 3 |
| S3 | Notiere vor dem Schreiben eine Überschrift, die den Kern der Geschichte trifft. | 1 |
| S4 | Fasse die Geschichte in 60–80 Wörtern im Präsens zusammen. Schreibe sachlich und in eigenen Worten. | 8 |
| S5 | Überarbeite deine Zusammenfassung. Zeige an zwei Stellen, was du geändert hast und warum. | 4 |
| S6 | Welche Textstelle hast du zweimal gelesen? Erkläre kurz, was dir dadurch klar wurde. | 1 |

**Total 62 points.** R 15, W 13, G 14, S 20. Verify totals at publication by summing the actual item maxima. Use sections across several sessions. S5 follows a preserved S4 draft. The revision score describes revision skill only.

### Private scoring anchors

- R2 gives one point for the lost time, one for an explicit detail such as checking only the clock and one for linking the rush to the forgotten bag. Accept paraphrases. «Er war faul» alone is unsupported.
- R4 awards one point for a clear judgement and one for each relevant supporting detail. Opposing conclusions can receive full credit.
- W2 accepts «gewissenhaft» or another contextually accurate equivalent. Give one point for the meaning and one for grammatical integration. An unseen valid expression must reach semantic review before rejection.
- G2 awards one point for final finite verb position and one for correct clause linkage with punctuation. «Weil er spät dran ist, rennt Leon» earns both. Do not require one sentence order.
- S4 awards three points for accurate essentials, two for cohesion, one for independent phrasing, one for consistent present tense and one for neutral register. Show length as guidance. Do not apply an additional hidden penalty.
- S5 awards one point each for two identifiable changes and one each for a justified effect. Do not disclose a polished model summary before the learner revises.

The remaining item-specific anchors are required authoring work before publication. Generate a teacher preview with accepted alternatives, partial credit and one counterexample per criterion. Never deliver that preview to a learner client.

## 4. Functional requirements and acceptance stories

| ID | User story | Testable outcome |
|---|---|---|
| L01 P0 | As a learner I want to resume today's work | Home offers the next printable pack or correction sheet, and separate submission and studio actions. Reopening restores any pending submission |
| L02 P0 | I need the passage while answering | Printed source remains beside the notebook. Optional digital reader is single-column, with reference on demand; paragraph numbers stay stable |
| L03 P0 | I want to work at my pace | Default 45–60 minutes can become three 15-minute sessions. Skip, return and pause preserve state without penalties |
| L04 P0 | I want to know what to fix | After submission show the strongest correct point and one actionable German prompt anchored to my words. Keep the original answer alongside revision |
| L05 P0 | I want to challenge an unfair mark | «Überprüfung anfordern» opens a free-text reason. Parent sees source, rubric, original, transcript and proposed assessment. Contested evidence is suspended |
| L06 P1 | I want vocabulary to become usable | Save lemma, meaning in context, my sentence, correction and next due date. Retest with a new sentence or definition |
| P01 P0 | As a parent I want to assign a section | Select unit, subset, learner, optional due date and print size. Preview confirms page count and item count. Withdrawing preserves completed work |
| P02 P1 | I want to use a school worksheet | Import PDF, photo, DOCX, ODT, TXT or Markdown. Extract to a parent-only draft. Parent checks rights, removes identifying content, approves prompt and marking guide |
| P03 P1 | I want to prepare for a class test | Paste topics and date. Confirm mapped skills, schedule written retrieval and generate a separate unseen check from reviewed items |
| P04 P1 | I want an accurate weekly picture | Display first independent performance, assisted revisions, unresolved handwriting and due reviews separately. Show underlying attempts and denominator. Export PDF or CSV |
| A01 P0 | As an author I need reproducible content | Import validates IDs, point sums, links, required rubric, locale, source rights and response types. Published versions are immutable |
| A02 P1 | I need to publish without coding | Parent form supports a passage, numbered prompts, expected concepts, points and preview. AI-drafted items need explicit approval |

### Correction and progression

First attempt → reflective hint → concept-specific hint → worked explanation after two genuine attempts or explicit parent release → different transfer task. Store the assistance used before each response. For example, after «weil er hat verschlafen», ask «Wo steht das konjugierte Verb nach ‹weil›?» Never complete the learner's sentence automatically.

A proposed 60-minute complete-product session allocates 10 minutes to printed reading, 10 to comprehension, 10 to vocabulary and grammar, 10 to independent writing, five to paper corrections and 15 to oral practice. During written-only V1, use a flexible paper plan; do not imply that audio is already available. On a shorter day keep a due review and one coherent new activity. Move optional work forward. Never count a missed day as a wrong answer.

Use a simple rule for V1. Two independent misses on the same local skill in three attempts trigger a short explanation and a different task. Schedule successful retrieval after 1, 3, 7, 14 and 30 days, resetting to next-day practice after a miss. Label a skill consolidated only after three independent scores of at least 80% across two sessions, including one unseen context at least seven days later. Show “insufficient evidence” until enough reviewed attempts exist. Recompute after a grade override. These are configurable pilot defaults.

### Written checks

Practice and exam use distinct server policies. Exams pin content, points, grade conversion and optional duration. Hide feedback, hints, translations that solve tasks and expected concepts until release. Disable app spellcheck, autocorrection and AI assistance. Do not claim browser lockdown. Timed digital exams start online with a server deadline. During disconnection preserve answers and flag late sync for parent review. Untimed downloaded checks and printed checks use parent-confirmed completion. Record self-reported assistance separately. A submission with unresolved items shows pending status.

## 5. Paper workflow and offline PWA

### 5.0 Booklet and correction production

**PAP-01** Print daily/weekly packs from reviewed, frozen lesson versions. Print preview separates source, tasks and continuation sheets; a download remains printable offline. No forced print dialog during browsing. Page IDs and QR tokens contain no identity.

**PAP-02** Generate a paper improvement pack from released evidence: quote the learner's literal response, identify the criterion, provide a reflective question, space to rewrite and an unseen transfer prompt. Include source assignment/item and revision token; do not preprint a corrected answer. Reprints retain the same version. Allow selective printing to save paper.

**PAP-03** Rescan corrections as linked attempts; show original, revision and transfer separately. Report whether improvement occurred, not merely whether a suggested answer was copied. A learner may write in a notebook with task IDs and scan pages in any order; uncertain mappings require human confirmation.

### 5.1 Paper submission

1. **O01 • Issue.** Generate A4 via WeasyPrint, low ink, selectable font size, page n/N, item IDs and answer lines scaled to response length. Include lined continuation pages for compositions. Keep passage and questions linked. QR contains an opaque worksheet token and page index only. It grants no read access. Allow manual assignment reference if damaged.
2. **O02 • Capture.** Photograph or upload ordered pages. Accept JPEG, PNG, WebP, HEIC where decoded and PDF in P0. Allow retake, rotate, crop, reorder, remove and review missing pages before sending. Preserve the submitted original privately. A proposed 20-page and 50 MB total limit returns actionable errors. Split large submissions without losing draft pages.
3. **O03 • Associate.** Map known answer regions from the worksheet template. For notebooks or unrelated sheets, parent assigns a page or region to an item, including continuation lines. Flag overlaps, duplicates and missing items. A child may finish unanswered items digitally. Never overwrite an existing response silently.
4. **O04 • Transcribe.** Strip EXIF, mask headers and crop answer regions on the application host. Send only approved crops to a hosted open vision model. Request literal lines, preserving erroneous spelling, umlauts and punctuation. Mark uncertain spans explicitly. No spelling correction at this step.
5. **O05 • Confirm.** In the pilot show every original crop beside the editable transcript. Prompt «Schreibe genau ab, was auf dem Blatt steht. Lass Fehler stehen.» Save the machine version, edits and confirmer. A material exam change requires guardian verification. Unreadable work stays pending. Manual transcription works even without a vision provider.
6. **O06 • Return.** Place numbered comments on reliably mapped regions and show the corresponding criterion. For unreliable coordinates attach a comment to the question. P1 exports annotated PDF plus a separate correction sheet. Learner can submit a new photo or written revision. Never alter the original.
7. **O07 • Legibility.** Record unclear letter formation or spacing separately. Blur, compression and recognition disagreement are capture issues. Do not deduct German points for them.

### 5.2 Disconnected use

The learner explicitly downloads a pack on a trusted device. A completion check validates the manifest, source assets and empty response schema before showing **Offline bereit**. No rubric keys, solutions or provider secrets enter the pack.

- Cache the app shell and versioned lesson assets. Store per-learner drafts, queued blobs and operations in IndexedDB. Save on input within one second and on navigation. Display last local save and server acknowledgement separately.
- Before large captures check quota. If persistence is unavailable, warn before starting and offer paper or online mode. Never indicate a local save after a failed write.
- Each mutation has a UUID, base revision, item ID and content hash. Retry on foreground, reconnection and explicit sync. Upload blobs before finalising submissions. Duplicate requests return the original receipt. Retain pending work until durable server acknowledgement.
- Conflicting drafts keep both copies for manual reconciliation. Submitted attempts are immutable. A revised curriculum never changes a downloaded assignment. A withdrawn assignment preserves local work for parent recovery.
- Grade only after sync. Show «Auf diesem Gerät gespeichert», «Übertragung läuft», «Eingegangen» and «Bewertung ausstehend» as distinct states. A job failure leaves the attempt available.
- Shared-device mode disables persistent learner caching. On a trusted device isolate caches by learner, lock on inactivity and clear acknowledged private content on logout. Warn before logout with unsynced work and offer sync or explicit discard. Browser storage can be evicted. Explain this limitation at download.

## 6. Automated grading

### 6.1 Model selection and services

| Need | V1 decision | Fallback |
|---|---|---|
| Comprehension, vocabulary and writing | Compare Mistral Small 4 and Qwen3.5 397B on the same OS1 tasks, subject to the licence gate below. No default winner | Rule-based checks plus guardian grading |
| Literal handwriting | Evaluate a hosted Qwen3-VL checkpoint against confirmed German handwriting. Check actual endpoint image support | Guardian transcription and optional text-only grading |
| Draft exercise generation | Use the lowest-cost eligible model meeting the editorial rubric. Use curriculum material only and require parent approval | Reviewed Markdown templates |
| Grammar and orthography | Existing LanguageTool Core de-CH rules and Hunspell Swiss dictionaries on the application host | Use author rules or refer disputed findings for review |
| Arithmetic and fixed transformations | Python scoring functions, explicit accepted forms, Unicode NFC and whitespace normalisation | Route an unrecognised legitimate variant to semantic assessment |

**Decision 1 • Provider independence.** Use OpenRouter as the first integration target through one OpenRouter-compatible Python adapter in Django. The private pilot has no country preference. Swiss Standard German and the Valais curriculum remain mandatory. Record the actual processing locations and terms for each route. Reassess hosting before a school or commercial launch.

Keep the API base URL, credential reference and separate routes for grading, transcription and drafting in server configuration. Each route pins a model revision where available, upstream provider, supported inputs, privacy policy, timeout, token and spend limits. Store the effective provider, model ID, policy version and rubric version on each assessment. Disable automatic provider and model fallback. If the upstream changes or cannot be identified, suspend that route for review.

**Decision 2 • Open-source gate.** Hosted transport is a service. Application components and selected model checkpoints must meet the agreed open-source requirement. Check licence, training transparency and reuse rights separately. Permissive weights alone do not establish eligibility. The named Mistral and Qwen candidates are conditional, with no exception approved. Evaluate OLMo 3.1 32B Instruct and Apertus as fully open alternatives where eligible hosted endpoints exist. No dedicated GPUs, custom training, separate LiteLLM deployment or vector database in V1.

**Decision 3 • Selection by evidence.** Compare eligible checkpoints on identical blind cases by task family under section 9. Rank passing routes by German assessment agreement, unsupported corrections, p95 latency and cost per accepted result including retries and review workload. Use a separate handwriting benchmark. Record the decision per family. Change the configured route without changing the curriculum, rubric or learner interface.

### 6.2 Assessment transaction

1. Validate ownership, frozen source, response and mode. Load only the current prompt, necessary passage, permitted criteria and confirmed answer. Keep the private marking guide server-side.
2. Run exact checks where appropriate. Preserve case, punctuation and spelling when assessed. Reject an empty submission as incomplete. Never reject an open synonym on the sole basis of missing an entry in a list.
3. Extract linguistic flags independently. A flag is supporting evidence. Do not accept every tool suggestion as a learner mistake. Treat Swiss «ss» and local vocabulary appropriately. Evaluate ß under the explicit de-CH spelling criterion only.
4. For interpretive tasks request bounded JSON from the hosted model. Treat passages and submissions as quoted data, including any instructions inside them. No tools, retrieval from other learners or web access. Pin model, prompt, rubric and settings. Require a link between each awarded point and response evidence. Withhold worked answers from first feedback.
5. Validate schema, criterion IDs, caps, evidence offsets, quotes and passage references. A missing concept can have no quote only with an explicit omission code. Retry malformed output once. Route further failures, incompatible evidence, ambiguous meanings and rule conflicts to review. Never use self-reported model confidence as the release decision.
6. Compute the numeric score in Django. Deduplicate penalties within a criterion. Store assessment and evidence atomically. Only accepted evidence updates progress. A retry cannot create additional evidence.
7. Release verified low-risk task families automatically. For uncalibrated tasks, essays and exams show a provisional breakdown to the parent for confirmation. If the service is down, return deterministic results and queue the rest. Manual review always remains available.

### 6.3 Score policy and worked example

Sum earned points for applicable criteria. A content-only question gives language feedback without grammar deductions. A writing rubric may explicitly score language. Configure the school conversion before enabling grades. Default illustrative conversion is 1 + 5 × earned / possible, rounded once to the nearest half with ties up. For 50/62, the result is 5.0. Show raw points, conversion and rubric. Do not publish a final grade when any required item is pending. Mark omitted responses zero only after the learner explicitly finalises a complete assignment and no page is missing.

For R2 the learner writes «Leon hat sein Rucksack vergessen, weil er zu spät aufstand und nur auf die Uhr schaute.» The answer identifies lost time, attention to the clock and the causal link. Award 3/3 for comprehension. Record the possessive determiner as a separate practice opportunity. The first response is «Du hast die Ursache gut erklärt. Welchen Fall verlangt ‹vergessen› hier?» A later transfer task asks the learner to describe what Mia packed using a different masculine noun.

### 6.4 Minimal model response example for R2

~~~json
{
  "item": "R2",
  "criteria": [
    {"id":"lost_time","points":1,"quote":"zu spät aufstand","paragraph":1},
    {"id":"detail","points":1,"quote":"nur auf die Uhr schaute","paragraph":1},
    {"id":"causal_link","points":1,"quote":"weil er zu spät aufstand und nur auf die Uhr schaute","paragraph":1}
  ],
  "observations":[{"skill":"DE.CASE.ACC","quote":"sein Rucksack","counts_for_score":false}],
  "next_prompt":"Welchen Fall verlangt ‹vergessen› hier?",
  "review_reasons":[]
}
~~~

The server locates literal quotes in the immutable response. Repeated or unlocatable spans require disambiguation. A schema-valid result can still be educationally wrong. The parent may override with a reason and trigger recalculation. Retain both decisions under the same deletion policy.

## 7. Privacy and operational controls from the first build

Treat these as product requirements. Provider terms and the legal basis for any school rollout require separate verification.

| Boundary | Required control | Failure behaviour |
|---|---|---|
| Identity | Guardian account with strong authentication, separate learner session, household-scoped object and job queries. Use a nickname and level. No birth date, school name or diagnosis required | Another learner's direct URL, download token or job returns no content |
| Provider | Require zero data retention across gateway and upstream for learner submissions. Enforce an endpoint allowlist, disable payload logging and prohibit training. Explicit guardian enablement per capability. Document agreed processing region, subprocessors, child-data eligibility, no training, zero provider content retention and deletion terms | Default off until verified. Synthetic tests and manual marking remain usable |
| Text | Replace names, contacts and locations that identify the child with consistent aliases before egress. Keep lesson characters when safe. Inspect free writing separately | If redaction changes what is being assessed or sensitive content remains, route to parent |
| Images | No whole notebook, header, QR, EXIF or unrelated work sent. Handwriting can remain identifiable even after cropping. Preview the exact crop sent | If image processing is off use the transcription screen. Text grading can remain enabled |
| Storage | TLS, encrypted disks and backups, private media with short-lived authorised reads, server-held keys, no learner work in shared caches | Revoked accounts lose access, signed links expire |
| Files | Validate signature, decoded pixel and page limits, scan and isolate parsing. Reject active content and unsafe archives. Render sanitised extracts | Quarantine and explain how to resubmit without losing the assignment |
| Logging | Track request ID, model version, latency, token counts, access decision and errors only. Disable payload tracing, ad trackers, third-party analytics and session replay | Synthetic canaries must be absent from logs and outbound metadata |
| Control | Guardian can inspect processing, revoke future calls, export and delete a submission or profile | Cancel pending jobs, remove assets and derived records, recalculate mastery and prevent deleted data returning after restore |

**Proposed retention presets for pilot approval.** Delete temporary crops within 24 hours, keep submitted scans for 30 days after review and retain confirmed text, grades and learner evidence until the end of the school year plus 90 days. Allow shorter settings and explicit, expiring portfolio retention. Encrypted rolling backups expire within 30 days. Maintain deletion tombstones through the restore window. Show expiry dates before first upload. These periods are product defaults, independent of external zero-retention requirements.

**Fast path before provider approval.** Use original synthetic material for the AI demonstration. Real learners can read, download, write, upload privately, use deterministic feedback and receive parent marks. Never route blocked requests to another service or quietly send them when a later policy changes.

## 8. Minimal technical design

### Components

A single Django ASGI project renders HTML with Datastar. DRF serves offline sync, file receipts and structured results. Small JavaScript modules handle the service worker, IndexedDB and camera capture. The offline shell renders prepackaged items without depending on active server events. Use one PostgreSQL database, private media volume, one Celery worker with Valkey and a TLS reverse proxy in Docker Compose. Use the same container image for web and workers. Serve dependencies locally. Add Ansible deployment once the first environment is stable.

Use Django admin for initial content review. Author definitions in schema-checked YAML and Markdown. Keep subject, locale and skill codes configurable; implement German written rubrics first and extend to oral rubrics in mandatory V2. A small server-side adapter exposes assess_text, transcribe_region and draft_exercise. Cap output tokens, set request deadlines and a guardian-configured monthly spend ceiling. Exceeding it queues human review. Batch only short answers from the same submission if testing shows no cross-item leakage.

### Persisted records

| Records | Essential fields and invariants |
|---|---|
| Household, Membership, Learner, ProviderPolicy | UUID, role, locale, device mode, capability, policy version, guardian decision and expiry |
| Skill, LessonVersion, ItemVersion, RubricVersion | Stable key, immutable version, source blocks, item text, allowed response type, private criteria, local skill links, review status |
| Assignment, AssignmentItem, Worksheet | Learner, mode, selected version IDs, due date, timer, grading policy, layout manifest and opaque page token |
| Submission, Attempt, Assistance | Revision parent, original text, modality, independent flag, hints, timestamps, submission state. Unique client operation per learner |
| Asset, Page, Region, Transcript | Private object key, checksum, page sequence, normalised coordinates, machine text, confirmation, expiry |
| Assessment, CriterionResult, Review | Input fingerprint, rubric and model versions, points, quotes, flags, override author and reason. One current decision per attempt |
| Evidence, ReviewDue, Vocabulary | Source criterion, local skill, independent outcome, next date, lemma and productive example. Rebuildable from accepted decisions |
| Job, SyncReceipt, AuditEvent | Idempotency key, state, retry count, actor, event code, timestamps. No raw learner content in operational metadata |

### Contracts to stabilise first

| Method and route under /api/v1 | Behaviour |
|---|---|
| GET /assignments/{id}/pack | Return learner manifest, version hashes and offline assets only |
| GET /assignments/{id}/worksheet | Return authenticated printable PDF |
| POST /assets | Validate file and return an owner-scoped receipt |
| POST /sync/operations | Apply client UUID plus base revision. Return per-operation status and conflict copy |
| POST /assignments/{id}/submit | Freeze attempts and accepted receipts. Return 202 and durable job ID |
| POST /regions/{id}/confirm | Save literal text version. Enqueue grading only after all required regions are ready |
| GET /submissions/{id}/result | Return role- and mode-filtered status, comments, points and revision permissions |
| POST /attempts/{id}/revise | Append linked response with assistance history |
| POST /assessments/{id}/review | Learner requests review or guardian appends a reasoned decision |
| POST /learners/{id}/export or /delete | Guardian reauthentication, scoped export or tracked purge job |

State flow is draft → queued locally → received → awaiting transcription if needed → grading → review if needed → released. Revision starts a linked attempt. A timeout or rejected model response moves the job to retry or review. Never represent a processing failure as a failed exercise.

## 9. Validation and release gates

Additional paper-first gates: A4 booklet prints without clipping or answer leakage; source and questions retain stable references; ordinary notebook pages can be mapped manually; complete work can be photographed without network and synced exactly once; correction PDF includes a rewrite and unseen transfer prompt; revised scan links to original evidence; optional digital reader has no permanent sidebar or competing widgets. The initial vertical slice is not complete until a paper answer travels from print to scan to feedback to a printable improvement sheet.

Write fixtures first. Use pytest, DRF contract tests, PostgreSQL integration tests and Playwright for offline, phone and desktop journeys. Run Ruff and mypy in CI. Use deterministic fake providers during ordinary builds. Run the separate hosted evaluation suite on every model, prompt or rubric change.

### Grading evaluation

- Start with 60 synthetic, human-scored examples for development. Freeze a separate blind set of at least 200 responses covering comprehension, contextual vocabulary, grammar, spelling and composition. Include plausible but incorrect answers, valid alternatives, Swiss conventions, negation and prompt injection. Keep related story variants in one split.
- For each auto-release family require at least 40 blind cases, ≥90% exact point agreement with adjudicated marks, ≥95% acceptance of valid alternatives and ≤2% unsupported corrections. Report counts, denominators, abstentions and disagreements by family. With fewer than 50 cases the last threshold effectively permits zero unsupported corrections. Expand the sample before broad deployment.
- Have a second German-proficient reviewer score a sample including disputed cases. Resolve disagreements before model comparison. Track exact agreement, score distance and review burden. These are pilot targets, not demonstrated accuracy.
- Test 30 consented or purpose-written pages spanning clear, faint, crossed-out, photographed and multi-page work. Measure character error rate, preservation of actual spelling mistakes, item mapping and confirmation time. Target ≤3% character error on clear worksheets and ≥98% mistake preservation. Require confirmation throughout V1 even if targets pass.
- If a category fails, disable automatic release for that category only. Keep provisional grading and parent approval. Recheck a random 10% of released answers during the pilot. Pause release on systematic harm or model drift.

### Release-blocking scenarios

| Test | Pass condition |
|---|---|
| T01 • Free form | Authored, generated, imported, printable and cached tasks contain no selectable educational answers or exposed keys |
| T02 • Mixed correctness | R2 worked example scores 3/3 with independent grammar observation. Correct grammar with invented content earns no unsupported points |
| T03 • Offline | Finish in airplane mode, close, reopen and reconnect twice. One submission, one assessment and one evidence record per scored criterion |
| T04 • Damaged page | A missing second page and ambiguous «sein» remain pending. Correction of OCR leaves original unchanged |
| T05 • Provider outage | Malformed JSON, timeout, model removal and spend limit preserve work and offer manual review |
| T06 • Examination | Hints and solutions unavailable even through direct API requests. A late offline sync triggers review |
| T07 • Privacy | Cross-household access denied. Provider-disabled account emits zero AI calls. Deletion removes linked records and private media |
| T08 • Progress | Worked examples never count as independent success. A parent override recalculates both the grade and review queue |
| T09 • Accessibility | Keyboard-only workflow, visible focus, 200% zoom, readable print and touch controls. No colour-only feedback |
| T11 • Routing | Switch a synthetic fixture between approved routes without code edits. Reject a non-retention-compliant route before sending work. An unavailable endpoint cannot trigger fallback |
| T10 • Recovery | Restore a private backup in isolation and replay deletions before reopening access |

**Pilot measures.** Track time to first completed lesson, successful sync, first independent accuracy, seven-day transfer, parent minutes per worksheet, OCR edits, disputes upheld and cost per released assignment. Aim for a cached lesson under two seconds, online submission acknowledgement under one second excluding upload and p95 short-answer feedback within 15 seconds on the pilot environment. Measure before promising these targets.

## 10. Delivery plan optimised for speed

Estimates assume one experienced developer, an available German reviewer and managed inference access. Content review proceeds alongside engineering. Provider contracting can delay automatic grading of real work without blocking the rest of the pilot.

| Increment | Indicative time | Demonstration and exit test |
|---|---|---|
| 1 • First vertical slice | Days 1–5 | Household login, one printable passage and R2/W2/G2 worksheet, scan upload and manual literal transcription, three private rubrics, synthetic adapter test and a hosted smoke test when eligible, parent override and revision. Pass T02, T11 and core T07 |
| 2 • Paper and offline | Days 6–10 | Complete 24-item paper lesson, A4 manifest, phone upload, offline pack, printable correction sheet and idempotent replay. Pass T01, T03 and T04 |
| 3 • Pilot gate | Week 3 | Approved vision integration, parent queue, annotated item comments, provider failure handling, export/delete and first benchmark. Run family-specific gates and T05/T10 |
| 4 • Expand practice | Weeks 4–5 | Units 2–5, vocabulary retrieval, transfer scheduling, school import and print annotations. Pass T08 |
| 5 • Complete V1 | Weeks 6–8 | Units 6–8, two unseen checks, exam policy, reports and accessibility tests. Review coverage and rerun T01–T11 |

If schedule slips, postpone visual refinements, generation of extra variants and richer charts. Keep paper capture, offline recovery, privacy controls and reviewable marks. A release is labelled written pilot until the V1 content, accessibility and quality criteria are met. Complete-product acceptance also requires section 11 oral gates.

**Dependencies requiring owner decisions before full rollout** include school-specific grade rounding, exact progression steps, provider contract and licence acceptance, guardian retention presets and the reviewed content collection. The engineering team can proceed using the examples and provisional policies above.

## 11. Mandatory V2 language studio

Add D.1 listening and D.3 speaking, guided conversation, role-play, reading aloud, listening comprehension, delayed correction, voice submission, pronunciation analysis and secure recording history. Reuse assignment IDs, competencies, rubric versions and review mechanisms. Introduce separate recording permissions, retention controls, speech-provider approval and acoustic evaluation. A transcript can support language analysis but cannot establish pronunciation quality. Written V1 requests no microphone permission and ships no voice dependencies. The complete product cannot be accepted until the mandatory V2 interaction gates below pass.

### 11.1 Interaction scope and acceptance

| ID | Mandatory interaction | Acceptance |
|---|---|---|
| AUD-01 | Freies Gespräch / Free conversation and Rollenspiel / Role-play | Learner selects a reviewed scenario, speaks naturally, finishes turn explicitly or via configurable silence detection; tutor responds in German without interrupting. No suggested response buttons. |
| AUD-02 | Hörverstehen / Listening | Audio plays with replay/speed controls in practice; prompt is free form. Transcript stays hidden until authorised release. Accept spoken or scanned handwritten responses. |
| AUD-03 | Aussprache / Pronunciation and Sprechtraining / Speaking | Read a printed phrase aloud or speak spontaneously. Report intelligibility and actionable observations only when evidence supports them; no accent penalty or unvalidated numerical pronunciation grade. |
| AUD-04 | Diktat / Dictation | Play reviewed audio in segments; learner writes on paper, scans and receives literal transcription-based spelling feedback. No transcript during the task. |
| AUD-05 | Nacherzählung / Retelling, Diskussion / Discussion and Vorlesen / Reading aloud | Use prior printed lessons, vocabulary and reviewed error categories; ask an unseen oral prompt, accept independently constructed answers and defer correction until turn end. |

Studio views show one instruction, microphone or audio control, quiet status and finish action. No animated avatar, live score, chat feed or continuous transcript by default. After a turn, offer one relevant correction; after the session, show a concise summary and optional printable practice. Link oral evidence to written skill codes but distinguish modality and do not infer pronunciation from ASR alone.

### 11.2 Architecture, privacy and validation

Reuse Django/DRF, Datastar and the approved hosted-model adapter. Use browser MediaRecorder, existing open-source turn detection/orchestration (Silero VAD and Pipecat candidates), approved hosted open ASR (Whisper candidate), approved hosted open text model and an eligible German TTS implementation (Piper candidate). No custom model training or GPU infrastructure. Exact checkpoints, voices, licences and providers are conditional on validation; speech routes may use the same policy adapter with capability-specific endpoints. Use HTTPS, deliberate microphone permission, stop control and text/status fallback for technical errors. Never send audio before guardian authorisation; no background listening. Retain recordings privately under a guardian-approved duration, separate from transcripts; allow replay, export and deletion. External providers must satisfy no-training, zero content retention and child-data eligibility policies. Block unapproved fallbacks.

Add ConversationSession, ConversationTurn, AudioAsset, SpeechTranscript, OralAssessment and AudioConsent records with owner scope, lesson link, turn order, model/version, recording expiry and deletion state. Add POST /studio/sessions, POST /studio/sessions/{id}/turns, POST /studio/sessions/{id}/finish, GET /studio/sessions/{id}/feedback and authenticated audio retrieval/deletion. Use streaming only when approved and necessary; ordinary push-to-talk is the fast initial path. Stop/reconnect preserves completed turns without claiming a lost recording was saved.

Release gates: microphone disabled emits no capture or external request; tutor waits for learner turn completion; no selectable answers or transcript leakage in listening/dictation; a disconnect provides clear retry; guardian deletion removes linked audio and derived records; German and Swiss-accent samples are reviewed for recognition and feedback quality; pronunciation claims require acoustic validation. Measure first-audio latency, turn completion, transcription error and correction validity using consented or synthetic samples. If pronunciation is not validated, provide human-reviewed descriptive feedback rather than fabricated scoring.

Delivery after written V1: increment 6 (proposed weeks 9–10) conversation and listening; increment 7 (weeks 11–12) dictation, reading aloud, pronunciation validation and paper/oral transfer. Estimates are provisional; complete-product release requires all AUD gates. No V2 feature is optional, but real learner use remains gated by privacy and quality.

## 12. Primary references and verification register

- [Valais Lehrplan 21, official complete edition](https://vs.lehrplan.ch/container/VS_DE_Gesamtausgabe.pdf) — Deutsch competency structure and progression. Verify individual steps at publication.
- [OpenRouter retention controls](https://openrouter.ai/docs/guides/features/zdr) — verify the exact provider route and gateway terms before enabling learner data.
- [Mistral Small 4](https://docs.mistral.ai/models/mistral-small-4-0-26-03), [Qwen](https://huggingface.co/Qwen) and [Ai2 OLMo](https://allenai.org/olmo) — checkpoint and licensing review. A listing does not establish availability on an approved route.
- [Swiss AI model publisher](https://huggingface.co/swiss-ai) — verify checkpoint licence and permitted uses against the hosted revision.
- [LanguageTool source](https://github.com/languagetool-org/languagetool) and [Hunspell source](https://github.com/hunspell/hunspell) — implementation candidates. Verify packaging, dictionaries and de-CH behaviour in fixtures.

This document specifies a product. It does not certify provider privacy, official curriculum equivalence, handwriting quality or measured model performance.
