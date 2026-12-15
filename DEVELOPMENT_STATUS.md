# DEVELOPMENT_STATUS — RC3.2
Date: 2026-12-15 ICT
Canonical branch: development/rc32-priority2
Production baseline: 168cf9c479beb6c8943d1e7d1697b5b58f8f8099
Release gate: HOLD. No merge or deployment authorized.

## Content and academic validation
- 114/114 prior key-point reviews, 0 final academically verified. Prior 19 specific evidence flags and 366 remaining initial-review queue preserved; historical unavailable flags remain unchanged.
- 12/12 proposals now applied (n1, n2, s11, s32, e28, e31, e34, e35, e36, e37, c5_037, i8_027). Applied changeset differs from proposal wording for e31 and i8_027; actual source URLs recorded in APPLIED_CHANGESET_RC32.json. All remain partial. External-source retrieval was attempted but exact passages are not independently documented in the retained evidence for this checkpoint; do not certify URLs/claims as fully verified. Uploaded full textbook not successfully reopened in this turn; curriculum and exact page/claim validation pending. In particular verify i8_027 visual legacy blood-kind semantics and e31 thymosin wording before release.
- Secondary overlay retained verbatim. Original recovery and prior RC32 proposal registers preserved.
- Runtime reconciled registers created: CONNECTION_RUNTIME_REGISTER.csv (929), TARGET_RUNTIME_REGISTER.csv (114), CONNECTION_RUNTIME_CLAIMS.csv (1858). Generated directly from runtime dataset. Final status PENDING throughout. These are runtime snapshots not final academic certification.
## Technical QA
- Earlier eight-change candidate run 49517952564 success; native migration 10/10 and learning 53/53 confirmed.
- Twelve-change run 49528699192 at 3e2733e6bc2229690b369bcd8b26dc81568085cc: logs inspected, static 14/14, regression 2062/2062, learning 53/53, native migration/offline 10/10, total 2139/2139. No uncaught JS errors. Synthetic Chromium native localStorage history, not actual user/device history. Original audit/recovery byte-identical, 982 nodes unchanged, 929 edge IDs/endpoints/kinds/order unchanged, 180 questions unchanged, exact 12 changed edges verified.
- Artifact https://github.com/mrH2O6/human-biology-atlas/actions/runs/49528699192/artifacts/16872586748 ; GitHub logged SHA256 81c7dc747268ab389ca6db830b18f7f86d9562efcb1c19e52fec8286c3db89bb. ZIP contents not independently downloaded/extracted/checksum verified. Package predates final runtime registers.
- Subsequent registry commits 53f6ea6, d2ee747, 8c4365a; run 49528965986 success; runs 49529035922 and 49529046832 in progress at last check. No assertion of final-head CI result yet.
## Bug log
- RC32-001 OPEN: exact claim evidence and curriculum validation incomplete for 114; no final verification.
- RC32-002 PARTIAL: 12 applied and runtime registers generated; need independently test register snapshots against dataset, resolve semantic edge geometry and source evidence.
- RC32-003 OPEN: actual iPad/Windows device tests and academic SVG/exam/simulation review pending (functional simulation/exam tests passed).
- RC32-004 FIXED: runs 49528123837 and 49528542339 failed static checks because eight-edge expectations stale; 3e2733e updates assertions against applied 12-edge changeset; run 49528699192 confirms resolution.
- RC32-005 OPEN: historical unavailable flags preserved, original evidence gaps remain.
- RC32-006 OPEN nonblocking: Node.js 20 deprecation warnings in Actions; review action upgrades separately.
## Changelog / resume
- Previous status at dd241254a0e49dab7dda873cd3e00f1d22f19266.
- ef03eeb: implement remaining 4, revise refs and wording.
- ccb8e78: applied changeset persisted.
- 3e2733e: update static tests.
- 53f6ea6, d2ee747, 8c4365a: runtime reconciled registers.
Next: verify exact textbook and external claim passages for all 114, separate core/support, validate geometry and dependent exam/simulation semantics, verify registry snapshots in CI, inspect newest run and package from full checkpoint, complete reports, device acceptance and explicit owner release approval. Never merge main without gate and approval.

## Checkpoint recovery — Batch 03–04 (2026-12-15)
- Batch 03 (12 IDs) and Batch 04 (16 IDs) recorded; 28/114 evidence records, not final verification. Batch 05 file lookup returned 404; 17 proposed records from prior chat not yet persisted. No claim of 45/114 durable records until read-back.
- Run 49530067061 at 212e3a48c2c376ec0449e9bb75b04aebb9e03daf completed successfully; previously inspected logs: static 20/20 (including 6 runtime register assertions), regression 2062/2062, learning 53/53, native 10/10, total 2145/2145. Artifact https://github.com/mrH2O6/human-biology-atlas/actions/runs/49530067061/artifacts/16873596109 . This supersedes earlier pending CI status above. No final academic verification or real-device tests.
- Resume: recover Batch 05 with independently inspected evidence where possible; keep missing sources explicit. Release HOLD.

## Batch 05 recovered and read back
- Commits 96eea6b and fb2bb26: 17 digestive/immune evidence rows recovered, seven textbook page renders reopened, direct key point on 3 rows and general textbook context on 14. External source locators and editorial CORE/SUPPORT assessments recorded; individual source locator accuracy still requires final review. All final statuses PENDING.
- Durable evidence records: 45/114 unique IDs (12 neural + 16 vascular + 17 digestive/immune). Remaining 69: 9 nervous, 29 sensory, 31 endocrine. These counts measure records, not certification.
- Technical QA 2145/2145 from Run 49530067061; no new runtime edits. SVG/Exam/Simulation semantic review and actual devices pending. Release HOLD; no main merge.

## Batch 06 nervous checkpoint
- ab31ac2993ad9b821a729691a91d4275bda3628d: 9 additional nervous evidence records, rendered book pages and external references recorded; final PENDING.
- Durable records 54/114; remaining 60 (29 sensory +31 endocrine). All 21 nervous IDs now have an evidence record. No runtime modification. Run 49530067061 remains verified technical result, 2145/2145. Release HOLD.

## Batch 07 sensory checkpoint
- 2f27beb6b9e9c4eb4d0b1213422c9fe57c63e42e: 29 sensory records saved and read back. Actual PDF 581 pages; contact sheet printed 177–188 and selected individual pages inspected; distinguish direct evidence from partial/context. External passages retrieved from OpenStax A&P/Biology and NCBI StatPearls; curriculum topic-level IPST chapter 18 and myTCAS section 3 item 6. Final academic and visual/exam/simulation statuses PENDING.
- Durable evidence records 83/114; remaining 31 endocrine. No runtime edit. Technical QA 2145/2145 at prior tested commit only. Release HOLD.

## Batch 08 endocrine checkpoint
- 0e0b6b7209af769091364a4e607982cd9b642a3b: 31 endocrine evidence records. Contact sheets printed 189–201 and 214–230; selected individual pages read. OpenStax, NCBI, Endotext, journal/committee source excerpts and curriculum topic listings consulted. Explicit context-only book locators do not verify detailed claims. Direct §17.10 retrieval failed; indexed excerpt and corroborating review used. No final verification.
- Batches 03–08 read back: 12+16+17+9+29+31=114 unique IDs, exact original target set, all final PENDING. Runtime snapshots checked against current dataset. Evidence-record coverage 114/114; exact source clause validation and semantic SVG/exam/simulation remain outstanding. No runtime edit. Technical QA 2145/2145 from prior Run 49530067061 only; release HOLD.

## Academic and semantic QA report checkpoint
- Report docs/RC32_ACADEMIC_SEMANTIC_QA_REPORT.md created 61b101b; observed results appended 6f09dd7. Contains Academic Validation Report, Content Checklist, QA Report, Bug Log, Changelog and Release Gate; source-level Exam review 20 endpoint-associated questions and static Simulation review 12 models. Q077 navigation review; no question answer change.
- Run 49534669124 (c65536b387efd54f92d02aa4e86e146fd9685e05), job 152507733667, logs inspected: 7/7 new evidence and SVG diagnostic assertions + prior 2145/2145 = 2152/2152. Rendered 33 occurrences, 31 unique IDs, 0 reverse heuristic flags; 83 unseen. Not academic certification. Artifact https://github.com/mrH2O6/human-biology-atlas/actions/runs/49534669124/artifacts/16875967930, not independently extracted. Runtime unchanged.
- Expanded SVG diagnostic by eligible endpoint selections committed 367c1abd97a519a4d3ec7d08ff12dbc94b9ec5eb, Run 49534949903 queued at inspection. No result asserted until logs read. All 114 final PENDING. Next: inspect run19, close source clauses and missing/ambiguous geometry and exam/simulation semantics; real devices, final package and owner approval. Main unchanged at baseline. Release HOLD.

## Semantic correction and source-specific verification checkpoint
- Run19 49534949903 PASS: SVG 59 occurrences/56 IDs, 0 reverse heuristic flags, 58 unseen.
- 005b365: semantic presentation layer for all 114 IDs and Q077 review navigation correction. Original dataset, question bank, legacy kinds, learning schema/history untouched; old Q077 event node retained. 784ceed cache bumped to rc3.2-semantic1. Exact patch manifest abaf8e7 and static assertions.
- Run26 49545791443 at 754368db9487918e9091d4c787380eb6de0ced92, job 152546604006 logs inspected: 22 static +7 evidence/geometry +133 semantic patch +2062 browser +53 learning +10 native migration =2287/2287 PASS. All 114 detail classifications tested, 56 SVG styles observed with no mismatches, Q077 seeded history/review actual click passed, 12 simulation directional/formula invariants passed. Actual device and complete biological geometry pending. Artifact https://github.com/mrH2O6/human-biology-atlas/actions/runs/49545791443/artifacts/16882711761, not independently extracted; predates tracker/report.
- 6f58555 FINAL_VERIFICATION_TRACKER.json read back: 114 unique IDs, 19 original specific flags rechecked, 18 supported key points, 1 qualification review dg7_102. Other 95 not independently rechecked this turn; prior evidence retained. All final PENDING. No claim of 114 fully verified.
- 0dc664c report updated. RC32-007 presentation technically fixed, full semantic/geometry review open; RC32-008 exam review navigation fixed and tested; RC32-010 open: qualify ENS contribution to segmentation (ICC/myogenic contribution also possible). Dashboard attribution to legacy Q077 node retained for compatibility.
- Next: independent source closure for remaining 95 and detailed limitations across 19; confirm/revise dg7_102, cover remaining 58 SVG IDs and all dependent question/simulation claims; package validation, device UAT and explicit approval. Release HOLD; do not merge main.

## RC32-010 controlled follow-up and independent recheck (2026-12-15)
- Pinned parent 8e33f63b555fdd7ec5f27f4d45c7ddb3a21bd3ad, branch development/rc32-priority2. 28 of the 95 remaining connections independently rechecked against retrieved external passages: n5, n6, n7, n8, n9, n10, n11, n12, n13, n16, n17, n18, r4_005, c5_032, c5_035, r4_006, r4_013, r4_014, r4_025, r4_026, c5_036, c5_039, c5_037, c5_042, c5_070, c5_071, c5_072, c5_073. These are key-point reviews, not final verification; 67 of those 95 remain. Prior 19 flags retained; dg7_102 qualification addressed in runtime, pending new QA and final closure; the other 18 not independently reopened in this checkpoint.
- RC32-010: changed dg7_102 label/description, added two academic reference IDs, updated applied changeset (13 edges total), exact follow-up patch, three runtime registers, evidence snapshot, tracker and cache semantic2. Node/question/edge identities and learning schema not intentionally changed. Original recovery and historical columns retained. Source review: https://pmc.ncbi.nlm.nih.gov/articles/PMC11281822/ (review abstract) and https://pmc.ncbi.nlm.nih.gov/articles/PMC4885742/ (experimental animal findings, not extrapolated to all human segmentation). No claim of complete neural independence.
- The available project textbook render in this session contains 150 pages (printed pages 1–136), not the prior 581-page file; prior later-page evidence is not independently re-read. Printed pp101–102 renal anatomy and pp118,123,130–132 circulation available; curriculum detail still pending.
- New CI required; prior 2287/2287 belongs to Run 26 only. Remaining 58 SVG IDs, full exam/simulation academic validation, package extraction and real devices not completed. Final academic 0/114. HOLD, no merge or deployment.

## Run 27 and external claim recheck checkpoint (2026-12-15)
- Run 49548093310 / job 152554644203 at 64c55ed8450dfffd9044d9257e6bf43277e70ea8: success, logs read, 22 static + 7 evidence/SVG +133 semantic +2062 browser +53 learning +10 native = 2287/2287. 59 SVG occurrences, 56 unique, zero reverse heuristic and style mismatch. RC32-010 implementation regression passes; academic final gate open. Artifact 16881999562, SHA256 reported 318853f0e02e16b9bc5c64c0478492c4b038fbb0a34fc8deff398b8a91d12da4. ZIP download/extraction not independently done.
- Reopened external passages or indexed excerpts for all 67 remaining key points and 19 historical specific flags. 65/67 supported key points, 2 partial (e31 detailed thymosin family mechanisms; e54 exact cell size/count clause); 19/19 specific key-point sources rechecked, historical flags and previous reviews preserved, final closure still pending. Previous 28 retained, not reopened here. Final academic 0/114; no final certification. Prior RC32-010 review URL PMC11281822 blocked by CAPTCHA; independent Huizinga 2014 primary abstract and OpenStax §23.2 support qualified wording. IPST M5 book4 and M6 book5 topic listings and myTCAS section 3 retrieved; topic level not individual TCAS70 guarantee. 150-page available textbook insufficient for later printed pages; no false reread claim.
- Reviewed 20 exam prompts/options/keys/explanations again; 8 key-point source rechecks, remaining questions not final certified. Read all 12 simulation model calculations and notes; 12 selected invariants passed Run27, 3 models have renewed external key-point evidence; visual and exact source closure remain pending. Added LEARNING_ACADEMIC_RECHECK.json with explicit per-item pending state.
- Added real DOM SVG coverage classification (no forced routes), distinguishes co-located hidden edges vs no shared anchors; added CI-local CRC/file-list/byte-match and SHA256 package checks. New checks not yet executed at commit creation. No app runtime changes in this checkpoint. HOLD; main remains untouched.
