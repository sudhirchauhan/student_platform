# Delivery plan

Use the [PRD](prd.md) for release decisions and [screen catalogue](../design/README.md) for interaction details. Screen numbers refer to the catalogue. T numbers refer to PRD §9. All milestones are planned.

## First demonstration

A guardian assigns **Der vergessene Rucksack**. A learner prints the passage and R2, W2 and G2, writes answers, then submits a scan. The guardian confirms a literal transcription, including spelling errors. For R2, a response that gives both required details earns 3/3 for comprehension even when grammar needs work. A guardian can inspect the evidence and override the decision with a reason. The learner rewrites on paper and submits a linked revision. Preserve both attempts.

Build in this order so the first demonstration can run with synthetic work and external processing disabled.

1. **Household and content** — Create guardian and learner roles, version the passage and three rubrics, then assign fixed versions. Test access with a second household. Reject its requests for the assignment, PDF and uploaded assets.
2. **Paper and capture** — Render authenticated A4 sheets with opaque page identifiers and answer regions. Store private uploads by checksum. Show the crop next to editable literal text. Block assessment when pages are missing or readings are disputed.
3. **Assessment and revision** — Exercise the provider adapter with synthetic fixtures. Validate evidence against the confirmed response and compute points server-side. Route uncertainty to a guardian. Record the override and regenerate feedback from the current decision. Print a correction prompt without revealing the solution.
4. **Transfer** — Schedule a different prompt for the same skill. Record hints and worked examples separately. Only independent evidence can demonstrate transfer. Recompute progress after a changed decision.

## Backlog and exit checks

| Increment | Screens and scope | Evidence required |
|---|---|---|
| P0.1 First demonstration | 02–06, 08–10, limited to three tasks | T02 mixed correctness, T11 routing and core T07 privacy. Run hosted smoke test only when eligible |
| P0.2 Complete paper loop | 01–09, all 24 tasks, typed fallback, mixed work, offline drafts and correction pack | T01 open responses, T03 reconnect twice with one receipt, T04 recover a damaged page without guessing |
| P0.3 Family pilot | 05–10, reviewed transcription, guardian queue, provider controls, export and deletion | T05 failure handling, full T07 isolation, T10 backup recovery and §9 benchmarks before automatic release |
| P1.1 Extend practice | 02, 08–10, units 2–5, school imports, vocabulary and delayed transfer | T08 excludes assisted work and reflects overrides |
| P1.2 Complete written V1 | 01–10, units 6–8, two unseen checks, exams, reports and accessibility | Rerun T01–T11 including T06 direct API restrictions and T09 keyboard and zoom |
| Mandatory V2 | 11–13 and guardian permissions in 10 | Pass §11 speech, listening, dictation, consent and interruption checks. Return written dictation through 05–09 |

In V1, show Sprachstudio as planned on screen 01. Keep the German-only interface and Swiss spelling. English control names in the catalogue help reviewers.

### Resolve overlapping audio IDs

The two sources use different numbering. For example, story AUD-04 concerns pronunciation while PRD AUD-04 concerns dictation. Use the source prefix in tickets.

| Story | Related PRD §11 requirement |
|---|---|
| Story AUD-01 | Activity selection across PRD AUD-01 through AUD-05 |
| Story AUD-02 | Guardian policy and recording consent across all modes, §11.2 |
| Story AUD-03 | PRD AUD-01 turn completion |
| Story AUD-04 | PRD AUD-03 acoustic evidence |
| Story AUD-05 | PRD AUD-02 listening and AUD-04 dictation |
| Story AUD-06 | Failure recovery across all modes, §11.2 |

Add explicit V2 tests for retelling, discussion and reading aloud under PRD AUD-05. A menu entry alone cannot demonstrate these activities.

## Engineering boundaries

Use one Django ASGI project with Datastar HTML and DRF under `/api/v1`. Follow the route and record definitions in §8. The proposed module split keeps the paper workflow usable during provider outages.

| Module | Owns | Critical boundary |
|---|---|---|
| Households | Membership, device mode, provider policy, deletion | Check role and household on each request and policy again before dispatch |
| Curriculum | Immutable lesson, item and rubric versions | Exclude private criteria and solutions from learner packs and offline caches |
| Assignments | Worksheet manifest, attempts, sync receipts | Replay a learner operation without creating a second submission |
| Capture | Pages, regions and transcript confirmation | Keep machine text separate from confirmed text. Require human confirmation throughout V1 |
| Assessment | Adapter, criteria, evidence and review | Fingerprint inputs, retain one current decision and abstain on invalid output |
| Practice | Correction sheets, vocabulary and transfer | Rebuild from accepted decisions and preserve revision history |

PostgreSQL holds records. Private media holds scans. A service worker and IndexedDB retain permitted offline work until receipt. Run web and Celery from one image with Valkey and a TLS proxy in Compose. Keep provider credentials server-side.

## Release decisions

- Prepare 60 synthetic scored development examples and at least 200 separate blind responses. Per automatically released family require at least 40 blind cases, ≥90% exact agreement, ≥95% valid alternative acceptance and ≤2% unsupported corrections. Keep other families under human review.
- Test 30 pages against the §9 targets of ≤3% character error on clear pages and ≥98% preservation of mistakes. These are targets, with no measured results yet.
- Before sending real work externally, confirm provider terms, model licences, guardian permission, retention and spend limits. Before broad rollout, settle school rounding and progression rules and obtain German reviewer approval of the collection.
