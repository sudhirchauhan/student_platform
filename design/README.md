# Screen catalogue

From the [illustrated stories](../docs/stories.docx). IDs here belong to the story document. See the [delivery plan](../docs/plan.md) for PRD mappings.

## 01  Lernstart / Home

A quiet starting point. Four direct routes, no performance dashboard.

[HTML source](01.html) · Lernblätter — Worksheets; Arbeit abgeben — Submit work; Rückmeldungen — Feedback; Sprachstudio — Language studio.

![01  Lernstart / Home](01.jpg)

**HOME-01** Learner: open the next activity without navigating a dashboard.

Acceptance: Four primary actions only; guardian settings in a secondary menu; no charts or promotions.

**HOME-02** Learner: recognise whether spoken practice is available.

Acceptance: In V1 studio is clearly marked planned, not a broken or simulated feature.

## 02  Lernblätter / Worksheets

Prepare a complete pack and leave the device.

[HTML source](02.html) · PDF drucken — Print PDF; PDF speichern — Save PDF; Wochenpaket — Weekly pack.

![02  Lernblätter / Worksheets](02.jpg)

**PAP-01** Learner: print a daily pack and study with no device.

Acceptance: Source, tasks and continuation pages have stable IDs; no answers; preview counts match PDF.

**PAP-02** Guardian: prepare a week of work in advance.

Acceptance: Select reviewed units and print subset; downloaded PDFs print without a connection.

## 03  Lesetext / Printed reading passage

The printed page, not the app, is the primary reading surface. The story excerpt uses the PRD fixture.

[HTML source](03.html) · Lesetext — Reading passage; Textauszug — Text excerpt. Production booklet uses the complete passage.

![03  Lesetext / Printed reading passage](03.jpg)

**PAP-03** Learner: read and annotate printed passages without interruptions.

Acceptance: A4 black on white, single column, stable paragraph IDs, generous margins; no scores or help panels.

**PAP-04** Learner: use an optional digital reader if printing is unavailable.

Acceptance: Same full source and paragraph IDs; no persistent sidebar; typography settings on demand.

## 04  Schriftliche Aufgaben / Written exercises

Paper permits thinking, working out ideas, handwriting and revision without the app.

[HTML source](04.html) · Leseverstehen — Comprehension; Wortschatz — Vocabulary; Heft — Notebook.

![04  Schriftliche Aufgaben / Written exercises](04.jpg)

**PAP-05** Learner: answer open questions and write in a notebook.

Acceptance: All questions require production; no options or prefilled answers; continuation pages or numbered notebook responses accepted.

**PAP-06** Learner: plan, draft and revise compositions by hand.

Acceptance: Dedicated writing space and reflection prompts; first draft is retained and linked to revision.

## 05  Arbeit abgeben / Submit work

Only the capture workflow needs screen time; pages can be queued offline.

[HTML source](05.html) · Seite hinzufügen — Add page; Datei auswählen — Choose file; Später fortsetzen — Resume later.

![05  Arbeit abgeben / Submit work](05.jpg)

**SCAN-01** Learner: photograph a multi-page worksheet or notebook.

Acceptance: Accept ordered image/PDF uploads; rotate, crop, retake, reorder; missing pages are flagged.

**SCAN-02** Learner: capture with no internet and upload later.

Acceptance: Originals retained until durable acknowledgement; quota failures are reported; duplicate retries create no duplicate attempt.

## 06  Abschrift prüfen / Confirm transcription

A short review prevents a recognition mistake becoming a German mistake.

[HTML source](06.html) · Erkannter Text — Recognised text; Abschrift bestätigen — Confirm transcription; Unleserlich — Unreadable. Handwriting shown is a simulated sample, not a real scan.

![06  Abschrift prüfen / Confirm transcription](06.jpg)

**OCR-01** Guardian: verify the machine transcript against the original.

Acceptance: Preserve original, machine output, confirmed transcript and confirmer separately; no automatic spelling normalisation.

**OCR-02** Guardian: resolve ambiguous handwriting or page mapping.

Acceptance: Unconfirmed or unreadable items stay pending; exam changes require guardian verification; manual transcription available.

## 07  Übertragung / Synchronisation

Keep saving and grading states distinct without nagging the learner.

[HTML source](07.html) · Wartet auf Internetverbindung — Waiting for connection; Fertig — Done; Erneut versuchen — Retry.

![07  Übertragung / Synchronisation](07.jpg)

**SYNC-01** Learner: leave the app after capturing work offline.

Acceptance: Local saved, uploaded, awaiting transcription, grading, review and released are distinct; never claim a mark while queued.

**SYNC-02** Guardian: recover from failed upload or provider outage.

Acceptance: Retry with idempotency; keep originals; conflicts preserved; manual review remains available.

## 08  Rückmeldungen / Feedback

Meaning and language are evaluated separately; the next step is a paper correction.

[HTML source](08.html) · Verbesserungsblatt drucken — Print improvement sheet; Bewertung ansehen — View assessment.

![08  Rückmeldungen / Feedback](08.jpg)

**FB-01** Learner: understand what was correct and what to improve.

Acceptance: Separate content points from unscored grammar observations; cite exact evidence; no unvalidated grade release.

**FB-02** Learner: print feedback and rewrite independently.

Acceptance: Output annotated copy and separate correction sheet; no completed correction before permitted disclosure.

## 09  Verbesserungsblatt / Printed improvement sheet

The learner applies feedback rather than copying an AI rewrite.

[HTML source](09.html) · Verbesserungsblatt — Improvement sheet; Neue Anwendung — New application; Korrektur — Revision.

![09  Verbesserungsblatt / Printed improvement sheet](09.jpg)

**REV-01** Learner: rewrite the original response and solve a new transfer task.

Acceptance: One issue at a time, space for explanation and novel context; no solution printed; reprint version stable.

**REV-02** Guardian: compare first attempt, rewrite and later transfer.

Acceptance: Linked scans preserved; assisted revision never counts as independent mastery; delayed unseen task scheduled.

## 10  Elternbereich / Guardian workspace

Parents see evidence and exceptions, not an attention-heavy learner dashboard.

[HTML source](10.html) · Abschriften prüfen — Review transcripts; Bewertungen überprüfen — Review assessments; Wochenpaket drucken — Print weekly pack.

![10  Elternbereich / Guardian workspace](10.jpg)

**PAR-01** Guardian: assign school work, prepare packs and resolve marks.

Acceptance: Private authoring; imported choices converted to open prompts; override reason retained and mastery recomputed.

**PAR-02** Guardian: manage data and provider access.

Acceptance: Separate capability consent, retention, deletion and export; no unapproved provider fallback; household access checks.

## 11  Sprachstudio / Language studio

A separate online destination for mandatory oral learning; no avatar or score animation.

[HTML source](11.html) · Gespräch — Conversation; Rollenspiel — Role-play; Hörverstehen — Listening comprehension; Aussprache — Pronunciation; Vorlesen — Reading aloud.

![11  Sprachstudio / Language studio](11.jpg)

**AUD-01** Learner: choose a conversation, role-play, listening, dictation or reading aloud activity.

Acceptance: One current activity, no answer choices, linked to reviewed written skills; online requirement clearly stated.

**AUD-02** Guardian: control recording and external speech processing.

Acceptance: Consent before microphone use or egress; stop/revoke, retention and deletion available; no background capture.

## 12  Gespräch / Conversation

The learner speaks uninterrupted, then receives a brief response.

[HTML source](12.html) · Aufnahme starten — Start recording; Gespräch beenden — End conversation; Bereit zum Sprechen — Ready to speak.

![12  Gespräch / Conversation](12.jpg)

**AUD-03** Learner: finish speaking before the tutor responds.

Acceptance: Explicit finish or configurable silence detection; no interruption, no suggested responses, one relevant correction after turn.

**AUD-04** Learner: practise pronunciation and fluency without numerical guesses.

Acceptance: Use reviewed acoustic evidence; do not score accent or infer pronunciation from transcript; descriptive feedback only if validated.

## 13  Hören und Diktat / Listening and dictation

Audio becomes the source; paper remains the answer medium for dictation.

[HTML source](13.html) · Abschnitt abspielen — Play segment; Nächster Abschnitt — Next segment; Wiederholen — Replay.

![13  Hören und Diktat / Listening and dictation](13.jpg)

**AUD-05** Learner: listen and respond independently on paper or aloud.

Acceptance: Replay and speed controls in practice; transcript withheld; open responses; dictation scans follow normal grading flow.

**AUD-06** Learner: recover if audio or network fails.

Acceptance: Stop safely; preserve completed turns; explicit retry, no fabricated grade; session summary offers printable reinforcement.
