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

## Run 28 completed and independent artifact validation (2026-12-15)
- Tested commit 350911babe446c353f5fd8643f68d841be0700ea, Run 49549038196 / job 152557955151: all workflow steps success. Original suites 22 static + 7 evidence/SVG + 133 semantic + 2062 browser + 53 learning + 10 native = 2287/2287; expanded SVG coverage and package integrity steps also success (not added to old assertion count). No runtime edits this checkpoint. No regression failure requiring fix.
- SVG production DOM classification: 56 rendered diagnostic IDs / 59 occurrences, 35 co-located but not rendered, 23 no shared anchor in sweep. All 114 connection details pass; 0 style mismatches, reverse heuristic flags or page errors. All 58 missing IDs classified but not certified; manual anatomy/semantic and appropriate display route remains OPEN (RC32-007). Do not force links solely for coverage.
- Exam: read all 180 prompts/options/keys/explanations, first-pass conceptual screening only; no definite incorrect key identified in this screening. Independently recalculated Q151–Q180 from prompts: 30/30 values, units and unique correct options pass. Q127, Q129, Q131 conceptual arithmetic consistent. Eight renewed external key-point checks and two partial checks retained in audit/rc32/LEARNING_ACADEMIC_RECHECK.json; remaining independent source review pending. Additional screening evidence docs/RC32_EXAM_SCREENING.json; it supplements, does not override prior audit history. Exam preview inspected (Q129), four graph question metadata present but all visual graphs not inspected. Simulation: 12/12 selected invariants passed, all 12 calculation/note definitions read, 3 external key-point checks; oxygen dissociation preview inspected, full visual and academic sign-off pending.
- Artifact 16884230761 downloaded independently and opened; outer ZIP CRC passes and SHA256 matches Actions: b352102f05bc72cde31c212576a241183f6c889970e8f6a5fd9de0ae07d072a2. Both nested ZIP CRC checks pass. Web 5 files, SHA256 3ce0d9f0936e065169f0776db3939dbeebe22c20624d91ef5e59e5b9b1d25f48; Source 59 files, SHA256 58885820193476ed82ba8354eccb24812f221f93c882300979e4d5d197796094. All 5 web files byte-identical to source counterparts; CI separately compared archive contents to git HEAD. Candidate package integrity PASS for tested commit, not final release package. This subsequent documentation-only checkpoint is not included in that artifact. Link https://github.com/mrH2O6/human-biology-atlas/actions/runs/49549038196/artifacts/16884230761 .
- Final academic 0/114, 112 key-point supported / 2 partial (e31, e54), 19/19 historical specific evidence key points rechecked with flags/history retained, final closure pending. Source access limits as above. Real iPadOS Safari/Windows Chrome/Edge UAT pending. Release HOLD; no merge, tag, deployment or production release authorized.

## Controlled SVG and simulation closure candidate (2026-12-15)
- Parent 989d61a3aafa5d401601169ccd7da4d4b06306a2. Reopened Run28 downloaded artifact; independently read all 114 SVG records. Source-level endpoint/classification review, not full anatomical sign-off. Added only two explicit conditional causal routes n12/n13 in synapse, using existing receptor/EPSP/IPSP anchors. Local Chromium rendered actual screenshot and keyboard navigation successfully; coverage 58 rendered/33 colocated hidden/23 no shared anchor, detail 114/114, 0 reverse flags/style mismatches/page errors. Other absent edges not forced: AP graph sequence, hormone index/axis and cross-view anatomy are not necessarily physical routes. Detail displays explicit view or arrows-disabled notice. Manual 114 anatomy validation pending.
- Reopened external passages or indexed excerpts for e31/e54 and all 19 historical specific evidence key points. e31 thymosin-alpha1/TEC maturation/function and unresolved mechanism; e54 context-dependent proliferation and cell growth. 114 key-point supported records, not final verification; all historical flags and previous reviews preserved; final PENDING 114. Original textbook cannot be reopened reliably in runtime this turn; no claim of full curriculum verification.
- Simulation issue RC32-011: primary-only chart note incorrectly said two antigen exposures. Patched note to actual repeat state. RC32-012: no-flow alveolar/atmospheric equality clarified for open airway. Added regression tests. No change to simulation equations, question bank, node/link dataset, learning schema or prior evidence registers. Cache semantic3. Local Chromium earlier checked 12 models at default and min/max settings, 12 finite; default output screenshots inspected. New candidate CI required before claiming these corrections tested in final remote runtime. Further exam audit pending. HOLD; no main merge.

## RC3.2 checkpoint — independent artifact QA and source screening (2026-12-15)
- Runtime candidate 8e50abaedce350d0b6a62138c9e8938e30ea3854; Run 49551948442 success, job 152568276694. Closure 20/20, semantic 133/133, browser 2062/2062, learning 53/53; all other workflow steps success. Expanded SVG 58 rendered, 33 colocated hidden, 23 without shared anchor; details 114/114, zero style/reverse heuristic/page-error flags. New SVG per-ID disposition in docs/RC32_SVG_ANATOMY_SEMANTIC_REVIEW.json. Manual anatomical/geometry sign-off remains pending; no forced routes.
- Exam per-item source screening docs/RC32_LEARNING_SOURCE_CLOSURE.json: {"SOURCE_KEY_POINT_SUPPORTED":147,"PARTIAL_SOURCE_REVIEW":33}, 30/30 numeric independent recomputation (correct value, unique matching option and unit); all 180 final pending, exact distractors/visuals and curriculum scope not certified. 12 simulation key-point source mappings and default/min/max finite checks, default visual outputs inspected locally; quantitative/empirical validity not certified. RC32-011/012 fixed, new CI tests pass.
- 114 cumulative connection external key-point supported, including newly revisited e31/e54 and 19 prior-specific flags with preserved review history; final 0/114. Original textbook PDF not reliably reopened in current runtime; no complete curriculum certification.
- Downloaded artifact 16885772190 independently after upload: outer SHA256 fdcea749036123df7f34b7d1766d7372c4bf61e7fc8a177a44dcc43d8ee1c3ee, CRC pass. Web ZIP SHA256 aa83e41b59ddab7edcd6bd7e57d47a66fcd34abba7b8375dadf9edaccb934572 (5 files); Source ZIP SHA256 ebfcd00a83346e7ed29bc124a3cf8eb4313d7fec01893b3f8ca1c6a676866b71 (62 files plus directory entries); both CRC pass. Candidate only, docs-only checkpoint follows runtime candidate; not final release package. iPadOS Safari/Windows Edge actual devices pending. Release Gate HOLD; no main merge, deployment or approval.

## RC3.2 final-gate targeted source closure and exam wording candidate (2026-12-15)
- Reopened requested four checkpoint files at 2f22ac2ce786f0061798c2032c55faf1ef04a636. Exact external key-point passages or indexed excerpts for the 33 previously partial exam IDs, with individual locators in docs/RC32_LEARNING_SOURCE_CLOSURE.json. All 180 now cumulatively key-point supported; prior 147 inherited, not independently reopened. No blanket distractor or academic sign-off. Q036 renal tubule vs ureter terminology and Q099 presynaptic release vs postsynaptic end plate clarified; exact patch, original IDs/options/keys and learning history retained, cache semantic4. No node/connection or simulation model edits.
- Added full 180-question UI rendering/900 option text, synthetic correct-answer scoring and four graph invariant checks with screenshot capture. New CI pending. Local browser launch failed because Chromium executable unavailable. Source graph code reviewed; no new manual visual certification.
- Reconciled 114 SVG source/target/label rows against runtime; prior 58 rendered/33 colocated hidden/23 no shared anchor retained pending new CI; not anatomical sign-off. Actual PDF file opened with PyMuPDF but zero pages available; direct IPST Project 14 chapters 13–22 and myTCAS section 3 lines 46–65 checked. Topic-level mapping recorded; full textbook/item-level scope remains pending. Simulation 12 previous results retained; no new biological claim certification. All final statuses PENDING, historical specific flags preserved. Release HOLD; no main merge. New CI and independent post-upload package check required.

## Run 30 — full exam test harness failure (2026-12-15)
- Run 49554330905 job 152576714015 at 81fd8c2677d78227898199a59bbc5d478155a9c5 completed FAILURE solely in the new full-exam check. All 180 prompts/900 options matched; all 4 graph invariants passed; 0 page errors; 2062/2062 browser and 53/53 learning regression; static, SVG, simulation, migration and package steps passed. The submission check did not pass. Source inspection found finishExam guarded by a confirm dialog and the new Playwright script had no dialog handler (default auto-dismiss); this is the leading test-harness cause, not yet proven by rerun. Added explicit confirm handling and before/after submission, storage validation diagnostics. No application code changes in this follow-up. New CI required. Run 30 artifact 16886825676 is not a passing candidate; HOLD.

## Checkpoint — Run 31 and independent package inspection (2026-12-15)
- Runtime candidate c5a1e58de39792af83ae1519e42f76d6a175d5ba; GitHub Actions run 49554749776 / job 152578172138 SUCCESS, all steps successful. Browser 2062/2062, learning 53/53, semantic 133/133, controlled closure 20/20, native migration/offline 10/10. Full exam: 180 prompts, 900 options matched, 180 correct selections saved before submit, explicit confirmation accepted, 180 after submit and score 180/180, draft cleared, persisted progress valid, no page errors; Q075/Q111/Q130/Q142 graph invariants 4/4. Run 30 failure traced to absent test confirmation handler, resolved without application change. This verifies scoring against stored keys, not scientific truth.
- New conceptual screening register docs/RC32_EXAM_DISTRACTOR_AND_SIMULATION_SCREEN.json: all 180 stems/keys and 900 option entries considered, including 150 conceptual rationales and 30 independently recalculated numeric items with unit/unique-key check; not independent source-by-source proof of every distractor. All 33 former partial key-point evidence entries now supported; 180/180 cumulative key-point support (147 inherited). Q036/Q099 wording corrected in runtime. Q028 renal-tubule terminology, Q033 thin descending limb qualifier, Q044 timing of atrial/ventricular contraction, Q132 patent-airway premise remain editorial follow-ups, not identified wrong keys. Final academic exam status remains PENDING, 0/180 final.
- SVG: 114/114 source/target/label reconciled, CI details 114/114, 58 rendered diagnostic only, 33 colocated not rendered, 23 no shared anchor in sweep; no style mismatch, reverse heuristic flags or page errors. No forced rendering or complete manual anatomical visual sign-off. Historical 19 specific flags preserved; 0/114 final. 366 other initial-review items remain outside this checkpoint.
- Rechecked official IPST Project 14 chapter 13–22 listings and myTCAS Biology section 3 at topic level; not full textbook/item-level or TCAS70-specific certification. Uploaded PDF reader returned zero accessible pages, local Chromium unavailable; CI remote Chromium worked. 12 simulation source-code conceptual reviews recorded, 12 default rendered screenshots visually inspected from downloaded artifact; selected graph/model behavior checked in CI, not empirical calibration, full slider-state manual sign-off, or real iPad/Windows UAT. 0/12 final academic simulation sign-offs. Also visually inspected all four rendered exam graph screenshots: secondary immune response larger/faster; equal action-potential peaks; right-shifted Hb B lower saturation at equal intermediate PO2; luteal progesterone rises then falls. Q130 uses color-based A/B labels; accessibility enhancement remains possible. Graphs illustrative; not physiological quantitative validation.
- Downloaded artifact 16887470756 independently after upload: outer SHA256 aaf5bbf669134c57347da562a904837c1e34f02ee88de91dc415685e76ed6d0d, CRC pass. Nested Web ZIP 5 files SHA256 eafdec3e943207e1aa1c42bdd8d269286442fceac7a97158034e8d4312b81c4f; Source ZIP 68 files plus 7 directory entries SHA256 db810b96ef9c1309b40a74d00c6342ea3c3eb9803d4a42aafad73e3b09333be5. Both CRC pass; all 5 web files independently byte-matched to source. Package metadata commit matches tested runtime. Downloaded artifact includes exact test JSON and screenshots; this documentation-only checkpoint follows that artifact, so newly appended reports are not inside it. Candidate package only, not final release.
- Final Academic Verification and Release Gate HOLD. Preserve PENDING; no main merge, deployment or approval. main verified unchanged at 168cf9c479beb6c8943d1e7d1697b5b58f8f8099 before checkpoint. Next: editorial follow-ups, manual anatomical coverage and direction per connection, complete exact-source distractor/CORE-SUPPORT checks against accessible textbook and official blueprint, simulation scope verification, device UAT, remaining queue and final package. Do not use technical success as academic certification.

## RC3.2 editorial checkpoint — 2026-12-15 ICT
- Parent 7dcbf2387354a75b54b657e056e442b91a4243b2. Q028/Q033/Q044/Q132 editorial wording fixed in runtime; Q044 correct option text clarified at unchanged answer index 1. All 180 question IDs, keys, nodes, systems and 900 option positions preserved; only one option text changed. Dataset byte-identical within HTML; cache semantic5. Manifest updated and static test explicitly restricts option text delta to Q044 index 1. Source invariants checked in memory; new CI required.
- Actual attached textbook opened locally: 581 pages; printed pp103–104,124–125,149–151,199 rendered and inspected. Four key points independently reopened in OpenStax; myTCAS section 3 and IPST M5 book4 topic headings reopened. Q132 option logic directly supported; remaining distractor-specific clauses and item-level CORE/SUPPORT not universally closed. See audit/rc32/RC32_EDITORIAL_FINAL_GATE_RECHECK.json. No final academic status elevated.
- All 366 pending queue rows parsed (251 original priority-3 and 115 inferred priority-3; all legacy effect); five key-point reviews (e104,e105,e115,e116,e117) recorded, 361 not independently reviewed this turn; all 366 remain final PENDING. Historical queue not overwritten.
- No fresh 114-connection visual anatomy pass or exhaustive simulation-state pass. Prior evidence and statuses preserved. New CI and independent post-download package verification pending. No merge/deployment; release HOLD.

## RC3.2 Run 33 — native regression fix and scoped academic checkpoint (2026-12-15 ICT)
- Run32 failure: downloaded artifact 16887342650 confirms native migration 9/10, cache active assertion false. All three stale semantic4 test literals corrected to semantic5 in edbdd095fe1e2fb957681e3af409d3c336077b49; index.html and sw.js byte-identical to Run32. Run33 49558409422/job 152591123576 completed SUCCESS; all steps passed, static 24/24, controlled closure 20/20, browser 2062/2062, learning 53/53, native 10/10, full exam and graph checks passed, 114 SVG details; 58 rendered/33 colocated hidden/23 no shared anchor. Actual device UAT pending.
- Independently downloaded both artifacts and inspected nested ZIPs, CRC and SHA256. Run33 outer a88c4143d32ff6daeb2b754a9dd71c1c3b472d42f8ca040017a4ba0cd78534ad, web 1b9a8ca63c7e9da33368352b83ebbfeb291e74f1d0de9ae04b62e715271b6eec (5 files), source ea96d140aa5a8ad3b6b2af88210c4e0f6015aa251618875447676f80403c4b57 (70 files). All web files byte-identical to source. Candidate package predates this documentation-only checkpoint.
- New docs/RC32_RUN33_FINAL_GATE_EVIDENCE.json is per-ID overlay: Q028/Q033/Q044/Q132 each five options reviewed with source clause/locator; Q132 only VERIFIED_ITEM within normal patent-airway premise; 3 remain pending for qualifications/scope. Actual full textbook 581 pages accessible; printed pp103,124,150,199 inspected; official IPST chapters and myTCAS section 3 reopened; CORE/SUPPORT recommendations are editorial and topic-level. Cumulative final exam item 1/180; old history unchanged, this overlay supersedes Q132 only. No TCAS70-specific guarantee.
- Actual downloaded runtime opened in local Chromium: captured 90 unique connection screenshots before sweep interruption, manually inspected nine panels n5–n13 (partial visual screening; exact route heads not certified); 105 remaining manual reviews, including 24 not captured. Final connection 0/114. New simulation UI exercise: 175/175 sampled states across 12 models; every discrete setting for seven models; sampled Cartesian endpoints/defaults for continuous sliders, no errors. No new academic simulation sign-off, 0/12.
- Queue: new s3,s4,s27 key-point checks; reopened e104/e105 with local clause still partial. Cumulative 8/366 initial-review evidence, 358 not independently reviewed, 366 final pending. Priority history preserved. Release HOLD, no merge or deployment.

## RC3.2 batch 34 — scoped academic review and decimal rounding repair (2026-12-15 ICT)
- Read checkpoint 511f0ab2fdde13542909c686b2c067ba838b4747 and Run33 evidence. Reopened downloaded Run33 ZIP, SHA256/CRC both nesting levels and 5 web/source bytes match prior register. No new package until new CI completes.
- RC32-013: independent exhaustive cardiac output calculation found 653/16761 half-cent binary floating-point rounding mismatches. Fixed display rounding using integer mL/min product rounded to hundredths of L/min; local Chromium after patch 16761/16761, no page errors. Formula/graph unchanged. New exhaustive check in controlled closure test; cache semantic6 and both static/native assertions updated. Dataset/question bank unchanged. Run33 full regression remains baseline, new CI pending.
- Per-ID overlay docs/RC32_BATCH34_EVIDENCE.json: Q033 and Q044 verified within stated model/context after renewed source checks and distractor review, Q028 pending; cumulative exam 3/180 including Q132. 16 additional prior-runtime screenshots visually screened, four vessel edges c5_070–073 independently rendered and inspected with actual DOM marker and path; verified schematic connections 4/114, cumulative visual screening 25/114, 89 not yet screened, 110 not final. No blanket anatomy claim.
- Simulation qualitative models Blood glucose, ADH & Kidney, Thyroid feedback independently checked all three states each against source passages, previous actual UI testing retained. Verified limited qualitative scope 3/12. Breathing metrics three states consistent but visual final pending; cardiac numeric repair pending new CI. No empirical or clinical claim.
- Queue seven new renal key-point rows r4_002/003/004/009/010/021/022; prior e104/e105 local paracrine clause confirmed by review abstract. 15/366 cumulative key-point records, 351 not independently reviewed, final queue all pending. No overwritten historical register. All remaining source/visual/curriculum and actual-device UAT pending. Release HOLD; no merge or deployment.

## Batch 34 — Run 34 and post-download checkpoint (2026-12-15 ICT)
- Runtime cbdf48574e27b34dd35710dbffad9f947fc10464 tested in Run 49561930195 / job 152603705473 SUCCESS. Downloaded artifact 16891576160, actual result files read: static 24/24, closure 21/21 including 16761/16761 exact rounding, semantic 133/133 (suite success), browser 2062/2062, learning 53/53, native 10/10, full exam and all four graph checks pass. RC32-013 fixed and regression confirmed. Academic cardiac model graph sign-off pending. Runtime exact comparison against Run33 confirms only rounding expression changed; cache semantic6.
- Post-upload package independently inspected: outer SHA256 930860c948c2e7066c33bedb69caa36fc056eee92a22ef2848b472bb2a0ca9f0, web SHA256 2cdcd8ebec14826fa8a1423bf929f31a0301b637d324367960aa0cf52577fcab (5 files), source SHA256 15dc32d46faaad7f0e03479ecfbf389f9bb9cc605445816686ec181834760c98 (72 files). All ZIP CRC pass and web/source byte match. Candidate package includes batch34 initial report, not this later docs checkpoint.
- Completed screenshot capture for remaining 24 IDs in local Chromium using downloaded Run33 runtime (SVG unchanged in Run34). Verified file-name union equals 114 target IDs. All 24 panels visually screened via six contact sheets; selected source views have no selected edge paths, relationship details present. Per-ID observations appended to docs/RC32_BATCH34_EVIDENCE.json. Total new visual screens 40; cumulative 49/114 screened (65 not yet screened, 110 not final); four schematic vessel connections final verified. Capture completeness alone does not certify anatomy. Exam 3/180 final, qualitative simulations 3/12 final, initial queue evidence 15/366, 351 not independently reviewed, all queue final pending. Real-device UAT, full curriculum and academic closure still open. Release HOLD, no merge/deployment.

## RC3.2 batch 35 — quantitative exam closure and lung-volume legend repair (2026-12-15 ICT)
- Read 1737c1b1a25c8e9f4d054ef0be5df80c3e289407 and Batch34 evidence, reopened downloaded Run34 outer and nested ZIPs; all SHA256/CRC and five web/source bytes match. Preserve Run34 QA and all previous scoped verified items.
- New docs/RC32_BATCH35_EVIDENCE.json: Q151–Q180 independently recomputed from stems and all 150 numerical options/units checked against source formulas. 30 newly verified numerical items; cumulative exam 33/180, 147 remaining. Editorial CORE/SUPPORT mapping only, official IPST/MyTCAS topic scope reopened, no full textbook review this batch. Q028 remains pending.
- Eight fresh Run34 actual screenshots inspected: s14–18 ear mechanical routes verified schematic with source/target/marker and actual image; n16–18 AP graph phase screened, no physical arrow expected; final pending. Cumulative visual screened 57/114, 57 remaining; final verified 9/114, 105 pending.
- AP 5/5 states and cardiac output 16761/16761 calculations + 3 graph screenshots checked independently, verified as educational models; cumulative 5/12. Breathing three states visually screened but no-flow graphic ambiguity remains pending. Lung volumes independent full 105462 combinations passed numerically. RC32-014 discovered at low values: overlapping graph labels. Replaced labels with fixed separate colored legend; local min/default/max bounding boxes passed; new CI required. Runtime data and question bank unchanged, cache semantic7, exact patch manifest and controlled tests updated. No new release approval.
- Queue r4_057–063 seven additional source key points reviewed; cumulative 22/366, 344 not independently reviewed, all queue final pending. Actual device UAT and all other final academic items still open. HOLD, no merge/deployment.

## Batch 35 — Run 35 post-download and all target screenshot screening (2026-12-15 ICT)
- Runtime ff41124e024b712f2801af68100be98676d2daa2 tested in Run 49563987421/job 152611057078 SUCCESS. Downloaded artifact 16890768653 independently inspected: static 24/24, closure 23/23, semantic 133/133, browser 2062/2062, learning 53/53, native 10/10, full exam PASS, 114 SVG details, 16761/16761 CO and 105462/105462 lung capacity grid, legend min/default/max 3/3. RC32-014 fixed and regression confirmed. Exact downloaded HTML comparison with Run34 confirms only intended legend replacement, dataset/question bank byte-identical; cache semantic7.
- Package outer SHA256 7be0ac89be5373820cddd413730ddfd5f88d0962c072e9a473273e7c88033d9d, web 4769a5e89ec15b83dab5293710eb323d5edea4c3bf552ce7aa4d45dc9aab6272 (5 files), source ddef15ed48a6762675e3fc767b6ab682f7cba3caed49fb8c29a99455e438323d (73 files). All CRC pass, all five web/source files byte-match. Package includes initial Batch35 evidence not later docs-only update.
- Completed remaining 57 retained screenshot panels on ten contact sheets, with individual observations appended to docs/RC32_BATCH35_EVIDENCE.json. This round 65 additional screens, cumulative 114/114 visual screening, only 9/114 final verified schematic connections (105 pending). Contact sheets are coarse screens, not every arrowhead or detailed anatomy certification. Evidence ZIP 115 entries, CRC pass and hash in register, includes all 65 screenshot IDs and QA; attachment separate from repository.
- Lung volumes now verified as educational formula model after full numerical grid, three fixed legend screenshots visually reviewed and CI bounds tests. Simulation total 6/12 verified (limited educational scope); 6 pending, no clinical prediction. Exam total 33/180 verified, 147 pending; queue 22/366 key-point records, 344 not independently reviewed; all 366 final pending. Curriculum topic-level only; no full textbook or actual-device UAT this batch. Release HOLD, no merge or deployment.

## RC3.2 batch 36 — breathing endpoints and scoped academic review (2026-12-15 ICT)
- Parent 8e64baf07c3f8469aaee19bc8cd3a031b383cf51; re-opened Run35 downloaded outer and nested ZIPs, SHA256/CRC and five web/source files match. Prior verified records preserved.
- RC32-015: breathing three-state no-flow ambiguity resolved into 4 states (expiration, end expiration, inspiration, end inspiration), explicit lung volume FRC/FRC+TV, pressure equality at both open-airway endpoints, separate diaphragm/volume schematic, arrows only with airflow. Actual local Chromium UI 4/4 and screenshots inspected, no page errors. Cache semantic8 and static/native tests updated, exact runtime patch in manifest, new CI pending. Dataset and question bank unchanged.
- Per-ID overlay docs/RC32_BATCH36_EVIDENCE.json: n16–18 verified as temporal graph relations (not physical anatomy paths), 12/114 final. Exam Q001/002/003/008/010/028 independently reviewed with each option and references, 39/180 final. Q028 corroborated by independent renal physiology article to avoid misleading basolateral pump phrasing. CORE/SUPPORT topic-level only; no full textbook review.
- Oxygen dissociation 303/303 independent calculation and three selected-curve screenshots; muscle contraction 101/101 independent calculation and three representative screenshots; both verified as limited educational formula models. 8/12 simulations final, breathing pending new CI. New regression assertions for all three. Queue e118/e122/e128/e129/e130/e131 six new key-point reviews, cumulative 28/366, 338 not independently reviewed, all final pending. No real device UAT. Release HOLD; no merge/deployment.

## Batch 36 — Run 36 post-download and final-gate evidence (2026-12-15 ICT)
- Runtime 2e68d11f8113d6f2940441cd67ac84008c3cfc93 tested in Run 49566361044/job 152619559037 SUCCESS. Independent downloaded artifact 16893810245 inspected: static 24/24, controlled closure 27/27, semantic 133/133, browser 2062/2062, learning 53/53, native 10/10, full exam PASS; four-state quiet breathing, CO and lung grids, 303/303 O2 and 101/101 muscle checks passed. RC32-015 fixed, semantic8. Downloaded HTML identical to local tested candidate, original dataset and questionBank10 byte-identical to Run35.
- ZIP CRC at all three levels pass, five web files byte-match source. Outer SHA256 315240e9a268996ecbbaffa340b3f6f514b76ad2bc5029b579671a3167c4e3a9, web e04e78c1de87802b24c634394aff9142f34510397b534814c69498b8c0851f54 (5 files), source 95d31571a3791a85bccf0c558a0f0c830d7f34e5d8f8d4f84de0298a4007d225 (74 files). Candidate artifact predates this documentation-only checkpoint.
- Actual candidate Chromium selected n5–13 and n16–18; captured paths/markers and inspected screenshots. Six additional schematic routes n5,n7,n10,n11,n12,n13 verified; n16–18 verified temporal sequence, not physical routes. Cumulative final 18/114, 96 pending. n6 initial segment geometry and n8 cross-view review remain pending; RC32-016 n9 label potentially misleading, not yet repaired. n18 initial-rest anchor does not show separate final rest anchor; graph time sequence appropriate, no backward route forced. Prior 9 verified remain.
- Final exam 39/180 (6 new Q001/002/003/008/010/028); queue 28/366 key-point records, 338 not independently reviewed and 366 final pending. Curriculum editorial CORE/SUPPORT only; complete source and textbook review pending.
- Breathing model now verified educational qualitative after CI and four real screenshots, immune model verified qualitative after actual two-state screenshots and independent peak order checks. O2 and muscle verified formula models retained. Cumulative simulation 10/12, two remaining: digestive enzymes source-level screening only; menstrual cycle all 28 UI days and five screenshots checked but RC32-017 late-luteal FSH rebound needs review. No clinical predictions or device UAT claims. Evidence ZIP 53 entries CRC pass; hash in register. Release HOLD, no merge/deployment.

## RC3.2 Batch 37 — synapse causal wording and cycle model candidate (2026-12-15 ICT)
- Parent 7b292d108bead862c0b15749b402c4cdeb398551; read DEVELOPMENT_STATUS and Batch36 evidence; actual Run36 downloaded ZIP SHA256/CRC and web/source bytes rechecked. Prior scoped verified IDs preserved.
- RC32-016 n9 label and description clarified (calcium enters cytosol and triggers vesicle fusion, not vesicle calcium entry); exact single edge change, 982 nodes/929 edge identities and question bank unchanged. Historical evidence preserved, runtime registers updated and static checks extended from 13 to 14 approved changes. Actual local Chromium selected n9 and screenshot inspected; CAUSAL route M123 254 H232. RC32-017 FSH qualitative rebound added at late luteal/early follicular transition per Endotext; 28 actual UI states tested, day28 screenshot inspected. Digestive enzyme Gaussian caveat expanded; 23643 independent numerical checks zero mismatches and nine representative actual UI states passed. Cache semantic9. New controlled regression assertions and manifest; CI and post-download verification pending, no final status elevated yet. See docs/RC32_BATCH37_EVIDENCE.json. HOLD, no merge/deployment.

## Batch 37 — Run 38 post-download and scoped academic closure (2026-12-15 ICT)
- Run37 49568726948/job 152628050832 failed controlled closure due to hidden #atlas screenshot while Simulation mode active (log verified). QA-only fix restores Explore mode. Run38 49569198237/job 152629749075 at 6c3cad288e75de48169ae12cca86276ff5b31a81 SUCCESS all steps; actual downloaded results: static 24/24, closure 31/31, semantic 133/133, browser 2062/2062, learning 53/53, native 10/10, full exam PASS. RC32-016/017 fixed, semantic9; prior verified records retained; only n9 data row and specified presentation/model changes, question bank unchanged.
- Downloaded artifact 16895196829: outer SHA256 2034268a07ac348f4099dd6660fb02a0adb11b8a9a35058bd5b23b4fbf230f36, web 9a417de3a2824def92fbd8d873c8456f78577ef1c5d0eb91bada2a8e4a787132 (5 files), source c88f2f4f287fc03561ad239034872601fd9ec02bd5284112b120b9478453d0cf (75 files); all CRC pass; five web/source bytes match; downloaded HTML identical to local tested candidate. Package predates docs checkpoint.
- 10 new verified schematic connections n8/n9/n19–24/n1/n2 after actual local screenshot and path/marker checks, total 28/114, 86 pending. 22 exam items reviewed, 21 new verified; Q015 remains editorial pending; total 60/180, 120 pending. Six queue key-point records e124/e125/e126/e132/e133/e135; total 34/366, 332 not independently reviewed, all queue final pending.
- Menstrual cycle 28/28 actual UI days, five screenshots; late-luteal FSH rise supported by Endotext. Digestive enzymes 23643/23643 independent calculation combinations and 9/9 representative UI screens; verified limited illustrative scope only, not calibrated physiology. Simulation cumulative 12/12. Full curriculum, remaining academic and actual device UAT pending. Evidence ZIP 47 entries CRC pass and hash in register. HOLD; no merge/deployment.

## RC3.2 batch 38 — Q015 and axon initial segment candidate
- Read bf601b2dc9e7245faea975c37b0804dddb96e6c5 DEVELOPMENT_STATUS and Batch37 evidence. Independently reopened Run38 ZIP, all three SHA256/CRC checks and five web/source files match. Prior verified records preserved. Q015 stem now explicitly specifies stapes fixation with reduced vibration; explanation clarifies oval-window transmission. Answer index and options unchanged. Axon initial segment explicitly highlighted before first myelin segment in neuron SVG; n6 remains CAUSAL, no data changes. Actual local Chromium n6 and five eye/retina selected views captured; zero page errors. New controlled regression assertion, cache semantic10. New CI and independent candidate package verification pending. Release HOLD, no merge/deployment.

## Batch 38 — Run 39 post-download and scoped academic closure (2026-12-15 ICT)
- Run39 49572187124/job 152640429251 at 7e893cde372a4475f941e59de149bf747598abb2 SUCCESS all steps. Independently downloaded artifact 16896260925 and read actual results: static 24/24, controlled closure 32/32, semantic 133/133, browser 2062/2062, learning 53/53, native 10/10, full exam checks 8/8. Q015 and n6 candidate verified; cache semantic10. Prior simulation 12/12 scoped validation retained. Dataset byte-identical, only Q015 changed in question bank, options/answer index unchanged, simulation code unchanged.
- ZIP outer SHA256 198b3c94bc3dd1170eafbb7d415f64747c7a79b97c61bea12853a58b517a7815, web c40861d79cfaeed1a7e1b54fbea11d1351f64ff82675b4670921945ce35e108b (5 files), source 40a60700ae4f4e68000d967b273e1ca8c06f7699b7d6571662b71cf070123b3c (76 files); all CRC checks pass, 5/5 web/source files byte-match and downloaded HTML matches locally tested candidate. Package predates docs checkpoint.
- Batch38 per-ID evidence: 6 selected actual screenshots with SVG/semantic checks, five newly verified n6,s6,s7,s8,s9 (functional/structural schematic only); s1 optical geometry pending. Cumulative 33/114, 81 remaining. 15 exam items reviewed, 14 newly verified (Q015,Q029–032,Q034,Q036–043); Q035 key supported but editorial pending due implicit volume/concentration antecedent; cumulative 74/180, 106 pending. Eight new Queue key-point records r4_077/078/079/083/084/086/087/091, including partial r4_079; cumulative 42/366, 324 not independently reviewed, all 366 final pending. Curriculum CORE/SUPPORT editorial topic mapping; no full textbook or device UAT. Evidence ZIP 23 files CRC pass and hash in register. HOLD; no merge/deployment.

## RC3.2 batch 39 — Q035 and optical path candidate (2026-12-16 ICT)
- Read 3affe66a03727d784b06c4123ea4b924c3e55792 DEVELOPMENT_STATUS and Batch38 evidence; reopened Run39 outer and nested ZIPs, all SHA256/CRC and five web/source files match. Q035 explicitly asks volume and concentration; original choices and key retained. s1 straight axial illustrative ray through pupil center, restricted to eye view; actual local Chromium screenshot inspected, path M90 320 H185, pupil anchor (153,320), OPTICAL marker, no page errors. Not a quantitative ray trace. No changes to dataset or simulation code. Cache semantic11, exact patch manifests and new controlled regression assertion. CI and new candidate package verification pending; all prior verified statuses preserved. HOLD, no merge/deployment.

## Batch 39 — Run 40 post-download and scoped academic closure (2026-12-16 ICT)
- Runtime 7ee500281f2c62f3ab1da830a18621be52540f62 Run40 49756918464/job 153281913639 SUCCESS all steps. Actual independently downloaded artifact 16978806647: static 24/24, controlled closure 33/33, semantic 133/133, browser 2062/2062, learning 53/53, native 10/10, exam checks 8/8. Q035 and RC32-019/s1 fixed and verified. Dataset byte-identical; question bank delta only Q035 prompt; simulation code unchanged, prior scoped 12/12 retained. Cache semantic11.
- Outer SHA256 0c4ae26241f316b3a8840cfa12a1ed2fa4096513fe36787a957158f0e78996ed; web 416b3cbc92539dcc2890434d66a639b49080917e9118851f8c2ea99411d5a64c (5 files); source ec918fc00a426a749d5344590e513bae3293a79d749f3bde16ea39a266b584e6 (77 files). All CRC checks passed; 5/5 web/source byte match; HTML exact local candidate. Artifact predates this docs-only checkpoint.
- Batch39 per-ID: seven actual image/DOM checks verified s1,c5_032/035/036/037/039/042 as optical or functional flow schematic (not physical ray trace or anatomical vessel geometry), cumulative 40/114, 74 pending. Exam 15 reviewed, 14 new verified Q035/Q045–050/Q053–058/Q060; Q059 remains editorial pending because 'gradient' ambiguous. Exam 88/180, 92 pending; Q051/052 not reviewed this batch. Queue 22 additional key-point records (c5_108–111; r6_031/032/033/034/036/038–046/050–053); cumulative 64/366, 302 not independently reviewed, all 366 final pending. CORE/SUPPORT official topic mapping reopened with editorial classification only; full textbook/item-level audit and actual-device UAT pending. Local evidence ZIP 21 entries CRC PASS, hash in register. HOLD, no merge/deployment.

## RC3.2 Batch 40 — Q059 and scoped exam source review (2026-12-16 ICT)
- Parent 197f5edd0823b297e83ea0efdd3237278bd71054 (Batch39 Run40 checkpoint). Read Batch38 and Batch39 evidence; Q035 and s1 already fixed in Run40; no repeat changes. Preserve all prior statuses: 40/114 connections, 88/180 exam, 12/12 scoped simulation, 64/366 queue key points.
- Q059 ambiguity repaired: fixed partial-pressure difference across the barrier, area and diffusion properties, rather than undefined gradient. Only Q059 prompt/explanation differ in HTML; options, key, IDs, dataset, simulation code and other HTML unchanged by exact in-memory comparison. Cache semantic12; static and native migration expectations updated. Bug remains candidate pending regression and post-download package validation.
- Source-level per-ID option review Q051/Q052/Q059/Q061–070 (13 items) saved in docs/RC32_BATCH40_EVIDENCE.json; no new final certification pending candidate QA. IPST/myTCAS topic alignment, CORE/SUPPORT editorial. No new geometry, queue or device certification. Available book ends printed p136; no full curriculum claim. Release HOLD, no main merge/deployment.

## RC3.2 Batch 40 Run42 closure and Batch 41 — 2026-12-16 ICT
- Parent 57be795281fb02f95b7044c6477eb37bcaeab129; Run42 49760101454/job 153292611525 success all steps, logs and actual downloaded artifact 16980461987 inspected. Static 24/24, closure 33/33, semantic 133/133, browser 2062/2062, learning 53/53, native 10/10, exam checks 8/8. Outer/web/source CRC PASS, SHA256 matches CI all three; 5/5 web/source byte match, source 78 files. Downloaded HTML git blob matches repository; only Q059 changed versus previous candidate, all other HTML byte-identical. Q059 wording verified, no regression failure. Prior Simulation 12/12 scoped retained.
- Per-ID records docs/RC32_BATCH41_EVIDENCE.json: 13 Batch40 exam items independently rechecked plus Q071–080; 23 new verified, cumulative 111/180, 69 pending. Q075 actual downloaded graph inspected. Six actual downloaded-runtime Chromium screenshots + DOM route checks: dg7_033/034/115, i8_013/014/054; 46/114 verified scoped schematic, 68 pending. 20 new Initial Queue records dg7_001–020 (dg7_005 partial), cumulative 84/366 keypoint records, 282 without independent review, all 366 final pending. No runtime edits in this checkpoint. Topic-level IPST/myTCAS mapping only; partial book and device UAT limitations remain. Release HOLD; no main merge/deployment.

## RC3.2 Batch 42 — scoped academic verification (2026-12-16 ICT)
- Parent e5c09681b9c37f468b6ca894446c286cb2c070ec; read Batch41 and status, confirmed Run42 artifact 16980461987 reopened locally: outer/web/source CRC all pass and SHA256 all three match, 5/5 web/source bytes, HTML git blob 4bd84dd1ce5875c4455032ac21c932258c3ade39 matches repository. Run42 historic results retained; no runtime edit or new full CI. Prior Simulation 12/12 retained, not newly certified.
- Actual downloaded-runtime local Linux Chromium: Q081–100 rendered prompt/options and selected answer scoring 20/20, no page errors; independently source reviewed 20/20, cumulative 131/180, 49 pending. Ten sensory screenshots and DOM endpoints/paths inspected; eight new scoped schematic verified s22/s26/s28/s29/s30/s32/s33/s34, cumulative 54/114, 60 pending. s35/s36 biological key points supported but route grazes/crosses Pacinian icon: RC32-020 open visual refinement, do not certify or change runtime without controlled regression. Prior records preserved.
- 31 new initial queue key-point records, all IDs confirmed in original 366 and disjoint from previous 84, cumulative 115/366, 251 without independent keypoint review. dg7_005 updated supported with qualification (size not sole determinant) without double-counting, all 366 final pending. Batch41 queue source-ID field collision corrected by explicit endpoint overlay, not by rewriting old records. Full per-ID evidence docs/RC32_BATCH42_EVIDENCE.json. Local evidence ZIP 15 entries CRC PASS. IPST ch18/19/21 and myTCAS section 3 directly reopened, editorial scope only; partial textbook and real-device UAT pending. Release HOLD, no merge/deployment.

## RC3.2 Batch 43 — RC32-020 controlled route candidate (2026-12-16 ICT)
- Parent aaee4344e3c3e0203f55e363fc09f231cc77d91d; read Batch42 evidence/status. Prior 54/114 connections, 131/180 exam, 12/12 simulation and 115/366 queue keypoint records retained. Run42 ZIP reopened: CRC and all three SHA256 match, 5/5 web/source bytes, 78 source files. Skin-only explicit s35/s36 paths bypass Pacinian symbol; no dataset, question bank or simulation change (exact HTML replacement). Cache semantic13, static/native cache assertions updated, two new DOM path/marker/endpoint/clearance/direction assertions and screenshot captures added to closure suite. Local browser file and loopback navigation blocked by administrator, no local DOM pass claimed. New CI and actual downloaded package inspection pending. No new final statuses. Release HOLD; no main merge/deployment.

## RC3.2 Batch 43 — Run43 post-download closure (2026-12-16 ICT)
- Runtime 394c10a7ff47e57727b7794632c745a4fa5b29b3; Run43 49804734657/job 153445736545 SUCCESS all steps. Actual downloaded artifact 17004347874: static 24/24, closure 35/35, semantic 133/133, browser 2062/2062, learning 53/53, native 10/10, full exam 8/8. Outer/web/source CRC pass, SHA256 all three match, 5/5 web/source byte match, source 81 files; downloaded HTML matches exact local skin-only patch and repository blob. Local browser navigation blocked; inspected actual CI screenshots and DOM output instead. s35/s36 clearance 25/33 SVG units from Pacinian box, correct markers and directions. RC32-020 fixed, two schematic connections verified; 56/114 cumulative, 58 pending. Simulation 12/12 educational scope retained; no model/data/question change.
- Q101–115 reviewed against sources and all options/key/explanations; actual Q111 graph visually inspected from downloaded Run43, equal peaks. Full exam UI/scoring suite passed. 15 new scoped exam verified, cumulative 146/180, 34 pending. Seven new Initial Queue key-point rows dg7_077/078/079/084/085/086/088, all final pending; 122/366 keypoint records, 244 without review. Earlier 3 IDs e115–117 located in historical status, prior counts retained. IPST ch22 topic listing reopened, myTCAS indexed text but direct open failed; full curriculum and real-device UAT pending. Per-ID evidence docs/RC32_BATCH43_EVIDENCE.json. Release HOLD; no merge or deployment.

## RC3.2 Batch 43 — independent recheck, 2026-12-17 ICT
- HEAD on entry ee49df016362902937b7d809c3a08a427c6dad25 already contained the requested skin paths and Run43 closure. Preserve historical evidence. Additional overlay docs/RC32_BATCH43_RECHECK.json.
- QA only, no runtime change. 40e87d8 adds live Pacinian and terminal direction tests. e78f28b63c54619fdb00de6756aeaa786fa0a1dd adds 366 queue detail checks and six real route captures. Runs 49958785020 and 49959252509 successful. Downloaded 17004347874, 17072222999 and 17072859641. All CRC and SHA256 checks passed. All five web files identical across all three and to their respective source archives. Latest 81 source files before documentation closure. Latest static 24, evidence 7, closure 39, semantic 133, browser 2062, learning 53, exam 8, native 10 all passed. Detail rows 114/114 and 366/366. Local Chromium missing, CI Chromium only.
- RC32-020 confirmed fixed. s35 and s36 clear by about 25 and 33 SVG units. 60 requested rows include those two. New scoped diagram verifications l12, s40, dg7_101 bring total to 59/114. Remaining 55 include 30 co-located but unrendered, 23 without shared anchor and 2 with ambiguous overlap. RC32-021 OPEN overview s37/s41. Local draft only, excluded from branch and tested package.
- 49 exam rows include Q101–115 already closed. Q116–131 and Q133–150 newly reviewed, Q132 retained. Scoped item checks 180/180, not blanket curriculum approval. Simulation 12/12 retained unchanged.
- 251 queue rows include dg7_077/078/079/084/085/086/088 rechecked without double counting. Prior 122 plus 209 key-point screens and 35 partial screens. All 366 have a screening record, all 366 final pending. Full clause, anatomy, curriculum and device review remain open. HOLD. No merge or deployment.

## RC3.2 Batch 43 follow-up · 2026-12-17 ICT · HOLD

- Entry cb1306fa2d37195da9f4843fa425c4bc56e8e441 was six commits ahead of aaee4344e3c3e0203f55e363fc09f231cc77d91d. Batch 42 and both earlier Batch 43 ledgers were retained. Use docs/RC32_BATCH43_FOLLOWUP.json as an additive overlay by ID.
- Runtime 8d37a6ce3f3d32467a126a0f9f7ab6158acfb9e2, cache semantic17. Run 49968230967, job 154019869950, artifact 17077487108. All steps passed. Independent post-download CRC and SHA-256 checks passed for outer, web and source ZIPs. All five web files matched the 83-file source snapshot. Documentation follows the tested commit.
- RC32-020 confirmed with requested paths, actual Pacinian clearance about 25 and 33 SVG units. RC32-021 fixed in Overview. RC32-022 fixed only in the grouped skin view. Single-receptor trajectories preserved. Production data, questions, scoring code, simulation models and storage schema unchanged.
- Browser 2062/2062, learning 53/53, native 10/10, static 24/24, evidence 7/7, semantic 133/133, closure 39/39, full exam 8/8. Additional panel checks 982 nodes and 929 edges, route activations 8/8, group terminals 10/10. Correct keys 180/180 and rejected distractors 720/720. Simulation 12/12 retained at educational scope.
- Reconciled the original 49, 60 and 251 IDs. Exam 180/180 retained. Only s37 and s41 newly verified as schematics, bringing scoped connections to 61/114 including 3 temporal sequences. Remaining 53 comprise 30 co-located but unrendered and 23 without shared anchors in the sweep. Initial Queue 366 screened, 366 final pending. Full independent claim, textbook and device review remains open. No main merge or deployment.

## RC3.2 Batch 44 · 2026-12-17 ICT · HOLD

- Entered at 699720f3f215e73fa365bda22df94d5588bccb8e. Retain the Batch 42 and 43 ledgers. The additive evidence is in docs/RC32_BATCH44_EVIDENCE.json and five per-ID CSV tables with the same prefix. See docs/RC32_BATCH44_REPORT.md for limits.
- Application changes at 68a557cdf2c01735d8d37e04a8cab1b59ac9a45c. Two test-only fixes followed. Tested commit 0bb57178daf664ef9c4ebd561d6ba63930596206, run 50007162947, artifact 17093717818, cache semantic18. Full CI passed. Fresh download, CRC and digest verified for the outer ZIP and both inner ZIPs. Five web members byte-identical to source snapshot of 86 files. Documentation follows this snapshot.
- Added 53 detail schematics, six reading notes, ten study panels and 15 separately scored complex drills with 45 decisions. Curriculum mapping of 40 outcomes across nine groups and a sample of 26 official items. No claim of full syllabus coverage. No alteration to production dataset, question bank or existing progress format.
- Prior scoped 61 preserved. Added 16 schematic relationships with narrow verification, now 77/114, leaving 37 pending. Existing atlas path count remains 58 plus three temporal sequences. Initial queue 366 technically checked, 13 targeted key-point reviews, all 366 final pending. Legacy exam 180/180 and simulation 12/12 retained at previous scope. No real iPadOS Safari or Windows device sessions. No merge or deployment.

## RC3.2 Batch 45 · 2026-12-17 ICT · HOLD

- On entry development/rc32-priority2 at bfa7207b42c8b95b7f69502822d8ab463ad113f3, main 168cf9c479beb6c8943d1e7d1697b5b58f8f8099. Tested application commit 1d16b34d4bd743307505c9d983f7aab397b15e40, cache semantic19. CI 50056861163, job 154317223149, artifact 17119256082. Documentation follows the tested snapshot. No merge, deployment or publication.
- Exam → เลือกกิจกรรม offers L01–L08 human biology and L09–L15 comparisons, 45 original statements, three charts with tables, seven switchable diagrams and an adjustable blind-spot demonstration. L08 includes 28 endocrine entries. Related node panels provide shortcuts. Practice is tab-local and independent of the timed exam.
- Checked the 15 previously partial or gap rows against 40 outcomes. Keep 25 prior mappings, 8 new applied exercises and 7 simulated observations distinct. No universal syllabus sign-off. Additive evidence in docs/RC32_BATCH45_REPORT.md and RC32_BATCH45_EVIDENCE.json. Prior 77 scoped results retained. Rechecked 37 remaining labelled relations with public sources at key-point scope only. Fourteen historical evidence flags remain visible. The 366 initial rows have 74 reference groups and all remain pending final review.
- Passed 2,062 legacy browser checks, 180 keys, 720 distractors, legacy practice, all 12 simulation baselines, 982 node and 929 connection panels. New checks 96, lesson cases 45, diagram states 60, endocrine entries 84 and mechanism panels 111 over 3 Chromium viewports. Downloaded ZIP SHA-256 / CRC checked with five web files identical to source (95 entries). Physical device, full Thai terminology, individual academic and anatomical validation remain open.


## RC3.2 Batch 46 • 2026-12-17 ICT • LOCAL ONLY • HOLD

Local candidate based on adf00c0ef8ba887d38bff7e009be2efe418ef100. Neither branch was advanced. No CI run, merge or deployment. Keep main at 168cf9c479beb6c8943d1e7d1697b5b58f8f8099. Do not reuse the prior CI result for this runtime.
New sensory lab in Exam and L04, 5 practice checks, local observations, six presentation mappings, six adjusted connectors, semantic20 cache and corrected readiness check. Technical evidence in NODE_RESULTS.json and CACHE_RESULTS.json. Browser and device tests pending. See docs/RC32_BATCH46_REPORT.md and per-ID tables. Original ledgers and runtime dataset preserved. No final academic promotions.


## Batch 46 • CI follow-up on 18 December 2026 • HOLD

The local-only notes above describe the previous snapshot. The 18 December authorization covers this development branch. Tested 2741d66777f09586c3095c913fd8f1eb44c90be1 in [GitHub Actions 50209279380](https://github.com/mrH2O6/human-biology-atlas/actions/runs/50209279380). All steps passed. Verified downloaded artifact 17188551085 and both inner packages. The five extracted web files match the previously delivered Batch 46 archive byte for byte. See docs/RC32_BATCH46_CI.json.

Chromium on Linux passed 2,062 regression checks, 53 learning checks, 11 native checks including the current cache label on cold reopen, 117 sensory lab checks, 21 layouts and 18 diagram interactions. Desktop 1440×960 and emulated touch 1024×768 and 820×1180. Reviewed sample rendered screenshots. Physical devices, actual sensory observations, full anatomy and final academic review pending. Main and deployment unchanged.


## Batch 47 • 18 December 2026 • Development only • HOLD

Tested runtime 2fa625c9c56217e6b76b2b912a22ed6fc232aee3 passed [Actions 50211018571](https://github.com/mrH2O6/human-biology-atlas/actions/runs/50211018571). Post-download verification matched all 120 tested source files and five web files. Later documentation changes are separate from the tested runtime. See docs/RC32_BATCH47_REPORT.md and docs/RC32_BATCH47_CI.json.
Exam, L08 and the linked Atlas details now open the endocrine comparison module. It has 14 receptor examples, five presets, local islet signaling and 10 practice questions. Preserves original dataset, bank, history and draft format. No deployment. Production baseline remains at 168cf9c479beb6c8943d1e7d1697b5b58f8f8099.

Chromium Linux passed 2,062 regression cases, 53 learning checks, 11 migration and offline checks, 117 Batch 46 assertions and 99 Batch 47 assertions. Desktop and emulated touch only. Academic review covers named claims and terminology in 23 nodes, 22 relationships and nine legacy keys. See the accompanying source and coverage tables for limits. All final decisions remain pending.


## Batch 48 • 18 December 2026 • Development only • HOLD

Tested runtime cf82f99e76ecf2f5f2a278ee3a1f1b988411b203 passed [Actions 50280081044](https://github.com/mrH2O6/human-biology-atlas/actions/runs/50280081044). Verified the downloaded artifact and both embedded ZIPs including 131 source files and five web files. Later documentation changes are separate from the tested runtime. See docs/RC32_BATCH48_REPORT.md and docs/RC32_BATCH48_CI.json.
Exam and renal details now open a seven-position ordering task, an interactive transport schematic, a conserved-solute balance model and ten original practice items. Linked the ADH and aldosterone comparison in Batch 47. Preserved existing data, legacy exam and learning storage.

Linux Chromium passed 243 new assertions, 2,062 regression cases, 53 learning checks and 11 migration and offline checks. The three viewport sizes include two touch emulations. Windows and iPadOS devices remain pending. Reviewed named teaching claims and terms on 30 nodes, 21 relationships and 16 legacy items. No new final academic approvals or deployment.


## Batch 49 • 18 December 2026 • Development only • HOLD

Tested runtime 1c50c48f3805b4a0cd8384dd8ee817fd6f6eb07f passed [Actions 50288378969](https://github.com/mrH2O6/human-biology-atlas/actions/runs/50288378969). Rechecked the outer artifact digest and CRC and both embedded ZIPs. Compared 142 source files and five web files against the tested version. The subsequent report commit contains documentation only. See docs/RC32_BATCH49_REPORT.md and docs/RC32_BATCH49_CI.json.
Exam and related Atlas panels open a qualitative acid-base study. It includes two linked erythrocyte diagrams, a mechanism browser, four prediction scenarios and ten practice questions. Learner data, exam bank and baseline simulations are unchanged.

Linux Chromium passed 252 new assertions, 2,062 regression cases, 53 learning checks and 11 migration and offline checks. Desktop mouse and two emulated touch sizes only. The scope includes teaching claims and terms in 23 nodes, 26 relationships and 10 existing answer explanations. Physical device testing and final academic acceptance remain pending. No deployment.


## Batch 50 • 22 December 2026 • Development only • HOLD

Tested runtime a22cdf9120f2cbe986ce4bab342b0204661cd6dd passed [Actions 51001005449](https://github.com/mrH2O6/human-biology-atlas/actions/runs/51001005449). Confirmed artifact digest, embedded ZIP checksums, CRC, 154 source files and five web files. See docs/RC32_BATCH50_REPORT.md and docs/RC32_BATCH50_CI.json. The following report commit only adds documentation.
Open Exam or a related Atlas panel to compare skin heat transfer, the response to cold, and the febrile set point. Includes five prediction cases and ten practice items. The original data, test bank and progress format are unchanged.

Chromium on Linux passed 272 new assertions, 2,062 regression cases, 53 learning checks and 11 worker migration and offline checks. Includes a direct network-disabled file test. Academic review covered named claims and terms on 18 nodes, 20 relationships and three existing answer explanations. Device checks and final academic acceptance are pending. Production remains on RC3.1.


## Batch 51 • 22 December 2026 • Development only • HOLD

Tested runtime 2fa9a5e53e6b2ac0d76f1a0ccc0a8ed31570f8fe passed [Actions 51005539050](https://github.com/mrH2O6/human-biology-atlas/actions/runs/51005539050). Confirmed artifact digest, embedded ZIP checksums, CRC, 166 source files and five web files. See docs/RC32_BATCH51_REPORT.md and docs/RC32_BATCH51_CI.json. A separate commit adds these reports after testing.
Open Exam or a related Atlas panel to follow nitrogen from amino acids to hepatic urea synthesis, blood transport, filtration and excretion. Includes five hypotheticals on solute balance, six animal structure matches, three waste forms and ten practice items. No changes to the dataset, exam bank or saved progress format.

Linux Chromium passed 321 new assertions, 2,062 regression cases, 53 learning checks and 11 worker migration and offline checks. Direct loading and reloading of the local HTML was tested without network access. The academic review covers named claims and terminology on 26 nodes, 15 relationships, and two existing exam keys. Pending physical devices and final academic review. Production remains on RC3.1.


## Batch 52 • 23 December 2026 • Development only • HOLD

Tested commit f89d1331f93a58358a9a90a6662f402645e186e0 passed [Actions 51011855741](https://github.com/mrH2O6/human-biology-atlas/actions/runs/51011855741). Verified artifact digest, ZIP checksums and CRC, 180 source files and five web files. See docs/RC32_BATCH52_REPORT.md and docs/RC32_BATCH52_CI.json for the test scope. Reports are committed separately after testing.
Open Exam → นิ่วและทางเดินปัสสาวะ or search for นิ่ว. Compare flow from the two kidneys, a non-obstructive stone, a blocked ureter, a blocked bladder outlet and two examples of urinary infection. The module has six prediction cases, three path-ordering exercises and ten practice items. The dataset, exam bank and persisted exam format are unchanged.

Linux Chromium passed 411 new assertions, 2,062 regression cases, 53 learning checks and 11 worker migration and offline checks. Direct offline loading and reloading of the HTML was tested. Academic review is scoped to selected claims on 19 nodes, 13 relationships and two existing exam keys. Physical devices and final academic acceptance remain pending. Production remains on RC3.1.


## Batch 53 • 23 December 2026 • Development only • HOLD

Tested commit 055406ea33fc4f2cf5f03d5d7af0ec0c9d4f6254 passed [Actions 51235006341](https://github.com/mrH2O6/human-biology-atlas/actions/runs/51235006341). Checked artifact digest, ZIP integrity, 194 source files and the five web files. See docs/RC32_BATCH53_REPORT.md and docs/RC32_BATCH53_CI.json. Reports are committed separately after the tests.
Open Exam → ไตกับ pH และ EPO or the new shortcuts in Atlas. Compare the initial and later responses to a nonvolatile acid load, CO₂ retention, increased ventilation, impaired acid excretion, reduced renal oxygen, restored oxygen delivery and inadequate EPO against a reference state. The module includes eight scenes, six prediction cases, three sequences and ten practice questions. No change to the dataset, exam bank, persisted exam format or simulation baselines.

Linux Chromium passed 460 module assertions, 2,062 regression cases, 53 learning checks and 11 worker migration and offline checks. Checked direct offline loading and reloading with the network disabled. Source review covers selected claims on 14 nodes, 15 relationships and four existing exam keys. Final academic acceptance, real iPadOS Safari and Windows Chrome and Edge remain pending. Production remains on RC3.1.


## Batch 54 • 23 December 2026 • Development only • HOLD

Tested commit cfbbde669f9053f0b8f17a401b810684c995193f passed [Actions 51238671812](https://github.com/mrH2O6/human-biology-atlas/actions/runs/51238671812). Checked artifact digest, ZIP integrity, 208 source files and the five web files. See docs/RC32_BATCH54_REPORT.md and docs/RC32_BATCH54_CI.json. Reports are committed separately after the tests.
Open Exam → ADH และสมดุลน้ำ or use the shortcuts on 14 nodes and 15 relationships. The lesson includes six states, a two-beaker comparison with 16 settings, six prediction cases, three sequences and ten practice questions. The original exam bank, dataset, saved exam format and simulation baselines are unchanged.

Linux Chromium passed 493 module assertions, 2,062 regression cases, 53 learning checks and 11 worker migration and offline checks. Direct offline loading and reloading checked with the network disabled. Selected claims and four existing exam keys cross-checked. Final academic acceptance, actual iPadOS Safari and Windows Chrome and Edge remain pending. No publication.


## Batch 55 • 23 December 2026 • Development only • HOLD

Tested commit ddf88186c6f848fe43a19f70bc8ce07a9963a52e passed [Actions 51270470463](https://github.com/mrH2O6/human-biology-atlas/actions/runs/51270470463). Checked artifact digest, ZIP integrity, 223 source files and the five web files. See docs/RC32_BATCH55_REPORT.md and docs/RC32_BATCH55_CI.json. Reports are committed separately after the tests.
Open Exam → วงจรเลือดสัตว์ or the shortcuts on 18 nodes and 15 relationships. Follow 38 steps across eight diagrams and compare any two examples. Six prediction cases, three ordering activities and ten practice questions are separate from saved exam scores. Classification lines have no arrows. The lesson uses directional arrows for transport. The dataset, exam bank, persisted exam format and simulation baselines are unchanged.

Linux Chromium passed 772 module checks, 2,062 regression cases, 53 learning checks and 11 worker migration and offline checks. The new lesson was opened and reloaded directly from disk while offline. Checked selected scientific claims and four existing exam keys. Final academic acceptance, actual iPadOS Safari and Windows Chrome and Edge remain pending. No publication.


## Batch 56 • 23 December 2026 • Development only • HOLD

Tested commit 47a8c13cf35621727c302d5a1ad28edb8d544b7a passed [Actions 51280575969](https://github.com/mrH2O6/human-biology-atlas/actions/runs/51280575969). Checked artifact digest, ZIP integrity, 238 source files and the five web files. See docs/RC32_BATCH56_REPORT.md and docs/RC32_BATCH56_CI.json. Reports are committed separately after the tests.
Open Exam → ควบคุมหัวใจ or a shortcut on 16 nodes and 20 relationships. Select SA, AV or the LV wall and compare sympathetic, vagal and circulating adrenal signals. The CO calculator derives SV and passes it to the existing simulation. Six predictions, three sequences and ten practice items use temporary state. Dataset, main bank and stored exam format unchanged.

Linux Chromium passed 698 module assertions, 2,062 regression cases, 53 learning checks and 11 storage migration and offline checks. Covered 64 volume/rate combinations at three viewports. Both CO controls and reload were exercised on a local file with networking disabled. Checked selected claims and all 17 legacy keys attached to these nodes. Final academic acceptance, real iPadOS Safari and Windows Chrome and Edge remain pending. No publication.


## Batch 57 • 23 December 2026 • Development only • HOLD

Tested commit a1821948e8c8e27a304155b2b758bd9ba951ae55 passed [Actions 51331806650](https://github.com/mrH2O6/human-biology-atlas/actions/runs/51331806650). Checked artifact digest, ZIP integrity, 253 source files and the five web files. See docs/RC32_BATCH57_REPORT.md and docs/RC32_BATCH57_CI.json. Reports are committed separately after the tests.
Open Exam → การไหลและความดัน from the main screen or follow shortcuts on 18 concepts and 19 relationships. Trace the vessel network, compare total area and speed at fixed flow, test single-tube radius at fixed pressure difference or fixed flow, then vary CO and SVR with CVP fixed. Six predictions, three sequences and ten practice items use temporary state. No change to the main dataset, question bank or saved exam format.

Chromium on Linux passed 676 module assertions, 2,062 regression cases, 53 learning checks and 11 storage migration and offline checks. Tested every model setting and activated all 19 arrows at each of three viewport sizes. Reopened an offline local file. Reviewed selected claims and all 16 main-bank keys linked to these concepts. Real iPadOS Safari and Windows Chrome and Edge tests and final academic acceptance remain pending. No publication.


## Batch 58 • 23 December 2026 • Development only • HOLD

Tested commit 90962108cb71c1e21731d8cb81fbc2266e24a6c5 passed [Actions 51338239410](https://github.com/mrH2O6/human-biology-atlas/actions/runs/51338239410). Checked artifact digest, ZIP integrity, 268 source files and the five web files. See docs/RC32_BATCH58_REPORT.md and docs/RC32_BATCH58_CI.json. Reports are committed separately after the tests.

Open Exam → ฮีโมโกลบินและ O₂ or follow a shortcut from 21 concepts and 19 relationships. Follow O₂ and CO₂ across two exchange surfaces. Compare occupied heme sites, read a shifted saturation curve and vary Hb and CO in a delivery example. Six prediction cases, three ordering tasks and ten practice items use temporary state. Main dataset, question bank and saved exam format unchanged.

Linux Chromium passed 684 module checks, 2,062 regression cases, 53 learning checks and 11 migration and offline checks. Tested 47 configurations and activated all ten exchange arrows at each of three viewports. Repeated the three exercises offline from a local file. Checked six existing answer keys attached to these nodes. Final academic acceptance and real iPadOS Safari and Windows Chrome and Edge tests are pending. No change to main or publication.


## Batch 59 • 24 December 2026 • Development only • HOLD

Tested commit 28091e69635dfc3e8ad760014d7b775a6dd9b03a passed [Actions 51516549034](https://github.com/mrH2O6/human-biology-atlas/actions/runs/51516549034). Checked artifact digest, ZIP integrity, 283 source files and all five web files. See docs/RC32_BATCH59_REPORT.md and docs/RC32_BATCH59_CI.json. The documentation follows in a separate commit.

Open Exam → หมู่เลือด ABO และ Rh or follow a shortcut from 18 concepts and 9 relationships. Read three simulated reaction fields. Compare the same donor and recipient across red cell and plasma exercises. Check both conditions for maternal IgG anti-D to bind fetal red cells. Six scenes, six prediction cases, three ordering tasks and ten practice questions use temporary state.

Linux Chromium passed 1030 module checks, 2,062 regression cases, 53 learning checks and 11 migration and offline checks. Tested 92 configurations and activated four ABO and RhD arrows at each of three viewports. Tested all four exercises from a file with the network disabled. No changes to the main dataset, bank, exam storage format or simulation baselines. Final academic review and physical iPadOS Safari, Windows Chrome and Edge tests are pending. No changes to main or publication.


## Batch 60 • 24 December 2026 • Development only • HOLD

Tested commit 4e9de0bce1f8467a1b35b8d573d801af785c3b83 passed [Actions 51524544889](https://github.com/mrH2O6/human-biology-atlas/actions/runs/51524544889). Checked artifact digest, ZIP integrity, 298 source files and all five web files. See docs/RC32_BATCH60_REPORT.md and docs/RC32_BATCH60_CI.json. Reporting follows in a separate commit.

Open Exam → เกล็ดเลือดและการแข็งตัว or follow a shortcut from 12 concepts and 12 clot5 relationships. Compare adhesion, aggregation, local ADP feedback, thrombin, fibrin and fibrinolysis. The lesson includes six before/after scenes, four qualitative exercises, six predictions, three ordering tasks and ten practice questions. Main exam, dataset, saved draft format and simulation results remain unchanged.

Chromium on Linux passed 784 module checks, 2,062 regression cases, 53 learning checks and 11 migration and offline checks. Tested 30 configurations at three sizes, including two emulated touch viewports. Tested all four exercises offline. Checked 6,159 node fields and 1,858 relationship fields against tracked registers. Scientific acceptance and actual iPadOS Safari and Windows Chrome and Edge remain pending. Development branch only.


## Batch 61 • 24 December 2026 • Development only • HOLD

Tested commit e89855eb922ba3e53b387cb5350a183f650368ed passed [Actions 51582553440](https://github.com/mrH2O6/human-biology-atlas/actions/runs/51582553440). Checked artifact digest, ZIP integrity, 313 source files and all five web files. See docs/RC32_BATCH61_REPORT.md and docs/RC32_BATCH61_CI.json. Reporting follows in a separate commit.

Open Exam → ไต หัวใจ และความดัน. Six interactive diagram pairs, four models with 32 configurations, six prediction cases, three ordering exercises and ten independent practice questions. The updated raasview contains 16 topics and 18 interactive links. The 180-item exam, dataset, saved draft format and baseline simulation outputs are unchanged.

Chromium on Linux passed 805 module checks, 2,062 regression cases, 53 learning checks and 11 migration and offline checks. Validated three viewports including two emulated touch sizes, direct offline opening and cache migration. Actual iPadOS Safari and Windows Chrome and Edge, full science and anatomical review remain pending.


## Batch 62 • 25 December 2026 • Development only • HOLD

Tested commit 31c68457c5c6673f8497926782d1af6a6aff8f88 passed [Actions 51711933569](https://github.com/mrH2O6/human-biology-atlas/actions/runs/51711933569). Checked artifact digest, ZIP integrity, 329 source files and all five web files. See docs/RC32_BATCH62_REPORT.md and docs/RC32_BATCH62_CI.json. Reporting follows in a separate commit.

Open Exam → หลอดเลือดโคโรนารี → ทดลอง → ปิดแขนง. Compare a closed branch with a closed shared inlet. The lesson has six paired scenes, four models with 32 configurations, six predictions, three ordering tasks and ten practice questions separate from the 180-item bank.

Chromium on Linux passed 858 module checks, 2,062 regression cases, 53 learning checks and 11 migration and offline checks. Direct offline file tested. Two emulated touch sizes and one desktop size. Physical iPadOS Safari and Windows Chrome/Edge, detailed anatomical review and final academic acceptance remain pending. No production deployment.


## Batch 63 • 27 December 2026 • Development only • HOLD

Tested commit 37e183a8cf874e2c63a33b6c471e3ea183f97da8 passed [Actions 52095149525](https://github.com/mrH2O6/human-biology-atlas/actions/runs/52095149525). Verified the downloaded artifact digest, both ZIP hashes and CRC, 344 source files and all five web files. See docs/RC32_BATCH63_REPORT.md and docs/RC32_BATCH63_CI.json. Documentation follows in a separate commit.

Open Exam → การแลกเปลี่ยนแก๊สของสัตว์ → ทดลอง → เหงือกปลา. Compare local partial pressures at four positions before switching the blood flow direction. Six diagram pairs, four models with 32 settings, six predictions, three ordering tasks and ten practice questions. The original 180-item bank and stored draft format are unchanged.

Linux Chromium passed 924 lesson checks, 2,062 regression cases, 53 learning checks and 11 migration and offline checks. Retested all nine insect layout failures from run 52094387652 without altering the browser tests. Verified direct offline loading and reload. One desktop and two emulated touch sizes. Physical iPadOS Safari, Windows Chrome and Edge, complete anatomical and academic review remain pending.

G29 adds nine unique targeted records. B46–63 have scoped evidence for 102/366 original rows. Final acceptance is pending for all 366. Next group G30 covers the respiratory tract and ciliary clearance. No deployment.


## Batch 64 • 28 December 2026 • Development only • HOLD

Tested commit e1896adebd840c779ac6a08d394b6af25dc6bffc passed [Actions 52214385791](https://github.com/mrH2O6/human-biology-atlas/actions/runs/52214385791). Verified the downloaded artifact digest, both ZIP hashes and CRC, 360 source files and all five web files. See docs/RC32_BATCH64_REPORT.md and docs/RC32_BATCH64_CI.json. Documentation follows in a separate commit.

Open Exam → ทางเดินหายใจของมนุษย์ → ทดลอง → ลมกับเมือก. Compare the blue airflow arrow with the green mucus transport arrow and the position of the trapped particle. Six diagram pairs, four activities with 32 settings, six predictions, three sequencing tasks and ten practice questions. The original dataset and 180-item bank are unchanged.

Linux Chromium passed 1,086 named lesson checks, 2,062 regression cases, 53 learning checks and 11 migration and offline checks. Opened the local file and reloaded it with networking disabled. One desktop and two emulated touch sizes. Actual iPadOS Safari, Windows Chrome and Edge, complete anatomical and academic review remain pending.

G30 adds eight unique records. B46–64 have scoped evidence for 110/366 original rows. All 366 still await final acceptance. Next group G31 covers lung and alveolar structure. No deployment.


## Batch 65 • 28 December 2026 • Development only • HOLD

Tested commit 7ff4e2d439156611a7de8cc34f3e32d8d5db5a18 passed [Actions 52218335966](https://github.com/mrH2O6/human-biology-atlas/actions/runs/52218335966). Verified the downloaded artifact digest, both ZIP hashes and CRC, 376 source files and all five web files. See docs/RC32_BATCH65_REPORT.md and docs/RC32_BATCH65_CI.json. Documentation follows in a separate commit.

Open Exam → ปอดและถุงลมปอด → ทดลอง → ตาม O₂ ถึงเลือด. Follow an oxygen molecule through the thin barrier, plasma and red cell membrane to haemoglobin. Compare diffusion rates with surface pressure using separate controls. Six diagram pairs, four activities with 32 settings, six predictions, three ordering tasks and ten independent questions. The original dataset and 180-item bank remain unchanged.

Linux Chromium passed 1,065 named lesson checks, 2,062 regression cases, 53 learning checks and 11 migration and offline checks. Opened the local file and reloaded it with networking disabled. One desktop and two emulated touch sizes. Actual iPadOS Safari, Windows Chrome and Edge, complete anatomical and academic review remain pending.

G31 adds eight unique rows. B46–65 have targeted evidence for 118/366 original rows. All 366 await final review. Next G32 covers breathing mechanics and pressure. No deployment.


## Batch 66 • 28 December 2026 • Development only • HOLD

Tested commit 2d51dd2ddae14dee88c2c03fbbbce58263c9785f passed [Actions 52259428286](https://github.com/mrH2O6/human-biology-atlas/actions/runs/52259428286). Verified the downloaded artifact digest, both ZIP hashes and CRC, 392 source files and all five web files. See docs/RC32_BATCH66_REPORT.md and docs/RC32_BATCH66_CI.json. Documentation follows in a separate commit.

Open Exam → กลไกการหายใจ → ทดลอง → หนึ่งรอบหายใจ. Follow diaphragm motion, lung volume, pressure and airflow in four phases. Compare end-inspiration with end-expiration, then quiet and forced expiration. Six diagram pairs, 27 states in four activities, six predictions, three ordering tasks and ten practice questions. Three independent, original transfer questions in the companion guide. The dataset and 180-item bank are unchanged.

Linux Chromium passed 1,092 named checks for the new lesson, 2,062 regression cases, 53 learning checks and 11 migration and offline checks. Actual iPadOS Safari, Windows Chrome and Edge, complete anatomical and academic review remain pending.

G32 adds seven unique rows and revisits r6_079 from B49. B46–66 have targeted evidence for 125/366 initial rows. All 366 await final acceptance. Next G33 covers lung volumes and capacities. No deployment.


## Batch 67 • 28 December 2026 • Development only • HOLD

Tested commit c6f4c6a7870dba9b93c82f4dace2829a44554e0b passed [Actions 52265063718](https://github.com/mrH2O6/human-biology-atlas/actions/runs/52265063718). Verified the downloaded artifact digest, both ZIP hashes and CRC, 409 source files and all five web files. See docs/RC32_BATCH67_REPORT.md and docs/RC32_BATCH67_CI.json. Documentation follows in a separate commit.

Open Exam → ปริมาตรและความจุปอด → ทดลอง → อ่านกราฟ. Switch between Atlas and หน้า 151, then select VC, TLC, RV or FRC. The spirometry tab can hide RV or supply it independently. Compare the same relative graph in each case. There are six diagram pairs, four experiments with 44 configurations, six predictions, three ordering activities and ten separate questions. Four questions use graphs. Three additional questions and a simulated exhaled-volume worksheet are in the offline guide.

Linux Chromium passed 1,269 checks for the new lesson, 2,062 regressions, 53 learning checks and 11 migration and offline checks. The tested ZIP matches the submitted files. The 180-item bank remains unchanged. Physical devices, actual measurement and full academic acceptance are pending.

G33 adds r6_038–048. B46–67 include targeted evidence for 136 of 366 initial entries. All require final acceptance. G34 follows with alveolar and tissue exchange. No deployment.


## Batch 68 • 28 December 2026 • Development only • HOLD

Tested commit 49c19b865dc848baee2604847a3f80c057d29049 passed [Actions 52321340570](https://github.com/mrH2O6/human-biology-atlas/actions/runs/52321340570). Verified the downloaded artifact digest, both ZIP hashes and CRC, 426 source files and all five web files. See docs/RC32_BATCH68_REPORT.md and docs/RC32_BATCH68_CI.json. Documentation follows in a separate commit.

Open Exam → ทิศทางการแพร่แก๊ส → ทดลอง → ที่ปอด or ที่เนื้อเยื่อ → ทายก่อนดู. Blood stays on the right. Predict each gas separately and vary one partial pressure at a time. There are six scene pairs, four experiments with 90 states, six predictions, three ordering tasks and ten separate review questions. The offline companion includes three more exercises.

Linux Chromium passed 1,479 lesson checks, 2,062 regression checks, 53 learning checks and 11 migration and offline checks. Package checks refer to the revision clarifying Q059 and Q129. All 180 IDs, answer indices and option texts are preserved. JavaScriptCoreGTK and Node agree on the tested script outputs in the simulated DOM. Physical devices and full academic validation remain pending.

G34 revisits r6_050–055 from B58. No additional records counted. 136 of 366 entries have targeted evidence. All await final acceptance. G35 is next. No deployment.


## Batch 69 • 30 December 2026 • Development only • HOLD

Tested commit a87e57d2d92d4c16b1e36462b2523456bb14a1a5 passed [Actions 52726884326](https://github.com/mrH2O6/human-biology-atlas/actions/runs/52726884326). Verified the artifact digest, both ZIP hashes and CRC, all 443 source files and the five web files. The separate documentation commit contains RC32_BATCH69_REPORT.md and RC32_BATCH69_CI.json under docs.

Open Exam → การควบคุมการหายใจ → ทดลอง → ลมรวมกับ VA. Predict both rates before checking. Use ลองถี่และตื้น to compare equal minute volumes. Study the two incoming nerves, the pontine and medullary network and the outgoing motor pathway.

Linux Chromium passed 1,260 lesson checks, 2,062 regression checks, 53 learning checks and 11 migration and offline checks. Checked all 180 original questions for rendering and scoring. Their stored data are identical to B68. The B69 practice score stays separate. Verified 36 synthetic draft transfers, 63 settings and 567 paired predictions with the local adapter.

G35 adds targeted evidence for r6_074 and r6_075. Rechecked r6_076 from B49. The initial queue now has partial evidence for 138 of 366 unique entries. The full academic and device reviews remain pending. G36 follows. No deployment.


## Batch 70 • 30 December 2026 • Development only • HOLD

Tested commit f3e4840db2bb5b8271ae0c1db9238777e8b4e1b5 passed [Actions 52776988772](https://github.com/mrH2O6/human-biology-atlas/actions/runs/52776988772). Verified the artifact digest, both ZIP hashes and CRC, all 460 source files and the five web files. The separate documentation commit contains RC32_BATCH70_REPORT.md and RC32_BATCH70_CI.json under docs.

Open Exam → ดุลกรด–เบสของเลือด → ทดลอง → การระบาย. Predict the direction of PaCO₂ and pH. Compare adding acid with removing CO₂, then choose the first disturbance and identify how the other organ responds.

Linux Chromium passed 900 lesson checks, 2,062 regression checks, 53 learning checks and 11 migration and offline checks. All 180 prior questions retained their content and scoring. Tested 36 synthetic draft transfers, 26 settings, 234 paired predictions and 520 preset changes with the local adapter.

G36 extends the previous B49 detail evidence for r6_081–083 to a selectable SVG. Coverage stays at 138 of 366 distinct initial records. Academic acceptance for the full atlas and real device testing remain pending. Next group G37. No deployment.


## Batch 71 • 30 December 2026 • Development only • HOLD

Tested commit 47238f2fe099dcd32dddaf4daafac94bf3c688bc passed [Actions 52785840402](https://github.com/mrH2O6/human-biology-atlas/actions/runs/52785840402). The downloaded artifact matched its digest. Both inner ZIPs passed CRC and SHA-256 checks. All 477 source files and five web files matched the tested revision. See RC32_BATCH71_REPORT.md and RC32_BATCH71_CI.json under docs for details.

Open Exam → หืด ถุงลมโป่งพอง และ CO → ทดลอง. Compare airway narrowing and lost alveolar walls, then predict flow, diffusion and available binding sites. Return to the underlying atlas through กลไก → ดูเส้นใน Atlas.

Chromium on Linux passed 894 checks for G37, 2,062 regression checks, 53 learning checks and 11 migration and offline checks. The initial run had one rounding discrepancy repeated at three widths. Only the test changed for the rerun. The 180 existing questions, their keys and the baseline graph stayed intact. The Node adapter covered all 59,049 final ten-answer vectors. No physical target device certification.

The three G37 links are new to the initial queue coverage total. Targeted evidence now exists for 141 of 366 distinct records. The final academic review remains pending. Keep the release on hold.


## Batch 72 • 31 December 2026 • Development only • HOLD

Tested commit 9595065d5eb264725884a98bcdd982be56f7a51a passed [Actions 52880557565](https://github.com/mrH2O6/human-biology-atlas/actions/runs/52880557565). The downloaded artifact matched its digest. Both inner ZIPs passed CRC and SHA-256 checks. All 494 source files and five web files matched the tested revision. See RC32_BATCH72_REPORT.md and RC32_BATCH72_CI.json under docs for details.

Open Exam → ที่สูง EPO และการออกกำลังกาย → ทดลอง → ลมหายใจ. Compare 12 breaths of 500 mL with 24 of 250 mL using ลองแบบเร็วและตื้น. Try ทายก่อนดู, then follow the renal feedback path via กลไก → ไตกับ EPO → ดูเส้นใน Atlas.

Linux Chromium passed 894 lesson checks, 2,062 regression checks, 53 learning checks and 11 migration and offline checks. Rechecked all four G38 arrows at three widths. Both the B53 and B72 lessons remain reachable on r6_089. Original graph, simulation baselines and 180 exam items preserved. The Node runner covered all 59,049 final practice vectors. Physical target devices and full academic approval remain pending.

Targeted evidence covers 144 of 366 distinct initial queue entries. Three are new in G38. One already had evidence from B53. Keep the release on hold.


## Batch 73 • 1 January 2027 • Development only • HOLD

Tested commit 3446971284d92dd19dc0131f39e358450173971c passed [Actions 53017520719](https://github.com/mrH2O6/human-biology-atlas/actions/runs/53017520719). The downloaded artifact matched its digest. Both inner ZIPs passed CRC and SHA-256 checks. All 511 source files and five web files matched the tested revision. See RC32_BATCH73_REPORT.md and RC32_BATCH73_CI.json under docs for details.

Open Exam → ลมในช่องเยื่อหุ้มปอดและหลอดลมฝอย → ทดลอง → ทิศทางลม. Tap ลองลมหยุดแต่ปอดยังกาง. Keep Ppl at −7 and vary PA. Follow กลไก → หลอดลมฝอย → ดูเส้นใน Atlas for epinephrine and airway resistance.

Linux Chromium passed 900 G39 checks, 2,062 regression checks, 53 learning checks and 11 migration and offline checks. The original graph, 180 bank entries and simulation baselines are unchanged. Rechecked 36 stored draft combinations using Q053 and Q132 in memory.

Targeted records now cover 146 of 366 initial entries, including all 66 r6 entries in that queue. The separate r6 trace covers all 93 panel records, with recorded SVG activations for 81 distinct relationships. Twelve outside the queue need dedicated lesson SVG evidence. Physical device checks and full academic acceptance are pending.

## Batch 74 • 1 January 2027 • Development only • HOLD

Tested [code 665fc6a6](https://github.com/mrH2O6/human-biology-atlas/tree/665fc6a6eaa326a03de5f277e2f0353c8bf677bf) passed [Actions 53114431676](https://github.com/mrH2O6/human-biology-atlas/actions/runs/53114431676). Verified the downloaded artifact digest, CRC, both inner hashes and byte identity of 529 source files and five web files. See RC32_BATCH74_REPORT.md and RC32_BATCH74_CI.json in docs.

Open Exam → การย่อยอาหารเปรียบเทียบ → ทดลอง → เทียบทางผ่าน → ถัดจากพัก. Switch between earthworm and chicken. Open กลไก → ดูเส้นใน Atlas for the alternative animal7 diagram. The dedicated map separates a comparison from five directional links.

Chromium on Linux passed 906 G40 checks, 2,062 regression checks, 53 learning and 11 migration and offline checks. Verified the four compartment illustrations including the corrected standalone abomasum. Retained the 180-question bank and 12 simulation baselines. In-memory carryover checks covered 36 draft combinations for Q062 and Q069.

Targeted work now covers 152 of 366 initial records. See RC32_BATCH74_DIGESTION.csv for all 127 digestive records. Live feeding observations, full academic approval and physical target devices remain pending. Next G41 covers dg7_007–020.

## Batch 75 • 2 January 2027 • Development only • HOLD

Tested [code 0507b921](https://github.com/mrH2O6/human-biology-atlas/tree/0507b92115414fb96224b63e7334a0b96f510473) passed [Actions 53282285745](https://github.com/mrH2O6/human-biology-atlas/actions/runs/53282285745). Rechecked the artifact digest, both package hashes, CRC and the bytes of all 548 source files and 5 web files. See RC32_BATCH75_REPORT.md and RC32_BATCH75_CI.json in docs.

Open Exam → ตามรอยอาหารในร่างกายมนุษย์ → ตามอาหาร 15 จุด. Start at the mouth and follow material still in the lumen. In ทดลอง compare three gates. Use กลไก to open the mouth7 flow diagram. Compare transport by villus blood capillaries and lacteals.

Linux Chromium passed 1,056 G41 checks, 2,062 regression checks, 53 learning checks and 11 offline and migration checks. Tested 14 arrows at three widths, 15 landmarks, 18 experiment states, six paired diagrams, three ordered paths, six predictions and ten practice questions. Original graph, exam bank and 12 simulation baselines are preserved.

Targeted checks cover 166 of 366 initial entries. 200 await a first targeted check. Academic acceptance and physical iPadOS Safari and Windows Chrome and Edge remain pending. G42 follows with oral preparation, swallowing and peristalsis.
