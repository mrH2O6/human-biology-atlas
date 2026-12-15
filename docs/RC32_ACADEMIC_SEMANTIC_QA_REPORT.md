# RC3.2 — Academic validation, semantic QA and release-gate report
Date: 2026-12-15 ICT. Scope: Priority 2 only. Baseline RC3.1 main: 168cf9c479beb6c8943d1e7d1697b5b58f8f8099.
Status: PARTIAL ACADEMIC VALIDATION; RELEASE HOLD. Not a final verified release.

## 1. Academic Validation Report
Six evidence batches (03–08) read back from GitHub: 12 + 16 + 17 + 9 + 29 + 31 = 114 unique IDs, exact original target set, no extra/missing. Runtime snapshots match current dataset on read-back. All 114 final PENDING. Prior 19 specific evidence flags, 366 remaining initial-review queue and HISTORICAL_STATUS_UNAVAILABLE not erased.
This checkpoint reopened local 581-page PDF, inspected sensory contact sheet printed pages 177–188 and individual pages 179–181,184–185,187; endocrine sheets 189–201 and 214–230 and individual pages 192–194,196,219,222. Individual printed page +14 = PDF page in these ranges. Batch records distinguish direct, partial and context-only evidence. Not all clauses or all prior batches independently reverified this turn. No full-book reproduction uploaded.
External references retrieved: OpenStax A&P 2e §§14.1,14.2,17.3,17.7,17.8,27.2; Biology 2e §§36.2–36.5,37.5; NCBI NBK553169, NBK553189, NBK537180, NBK279031, NBK537284, NBK279096, NBK279054; PMC11384998, PMC11172568; PubMed 3667888; DOI 10.1007/s10989-024-10666-y; Nature Metabolism DOI 10.1038/s42255-019-0095-y. A&P §17.10 and old male reproductive URL failed direct retrieval; search excerpts/corroboration used. Locator accuracy and exact clauses still require independent closure. No blanket article or source certification.
Curriculum: IPST Project 14 M6 book5 topic index chapter 18 (lines 46–56), 20–21 (64–77); myTCAS A-Level 66 Bio blueprint section 3 items 6–8 (58–61). Topic alignment only, not proof of each detail being in TCAS70 questions. CORE/SUPPORT classifications editorial.

## 2. Content Checklist
- [x] Pin baseline and development branch; no main merge.
- [x] Preserve 982 nodes / 929 connection IDs / 180 questions / original audit registers, per prior CI.
- [x] 12 proposed changes implemented, 114 evidence IDs recorded.
- [x] Record scope and textbook coverage limitations.
- [ ] Independently close exact clauses, source locators and specific evidence flags.
- [ ] Final biological geometry, arrow semantics, Thai terminology across all targets.
- [ ] Full dependent exam/simulation claim verification (including questions not directly linked by node).
- [ ] Actual device acceptance; final package and explicit owner release approval.

## 3. Semantic QA Report (source-level, not final academic verification)
### SVG
Inspected edgePath(), drawEdges(), renderDiagram(). Generic route from source anchor toward target anchor; explicit flowRoutes override it. All rendered edges receive marker-end based on color/feedback rather than semantic class. Risks: i8_027 is spleen part-whole/function but legacy kind blood; i8_054 histamine→vasodilation causal, not physical flow; s1 optical not neural; s14–s19 mechanical; s6–s9 neural relay/convergence; n8–n11 causal/transfer distinction; endocrine secretion edges are production, not organ-to-organ flow. Existing descriptions reduce but do not eliminate visual ambiguity. Do not change legacy kinds/IDs without a separate compatibility plan. Geometry, overlap, actual anatomical placements, and all view-specific directions remain pending. New CI qa_rc32_evidence_svg.py checks record coverage and captures rendered geometry diagnostics across default view selections, flags reverse orientation heuristically; not academic pass and not exhaustive view-state coverage.
### Exam
Read full prompt/options/key/explanation for 20 questions selected by target endpoints (from 180 total). First-pass semantic review of keys and explanations, not full source closure. IDs:
- Q005 cerebellum coordination; key plausible, exact evidence pending.
- Q006 sympathetic HR increases; Q007 parasympathetic GI motility; consistent with book table p176 and prior nervous evidence.
- Q008 Ca influx promotes release; consistent with synapse evidence.
- Q012 rod low light; Q015 ossicles transmit vibration; Q016 cochlea organ of Corti; Q019 concave lens for myopia; Q020 sensory transduction; Q115 foveal cone loss impairs detail/color. Key-point plausible; Q019 optics-specific independent source pending.
- Q037 afferent constriction lowers GFR, supported by OpenStax A&P §25.7 search excerpt; Q124 vasa recta countercurrent exchange, Biology 2e §41.2 search excerpt.
- Q058, Q114 CO2 drive/medulla, NCBI NBK482414 and OpenStax §22.3 search passages.
- Q065 HCl supports pepsin; pepsinogen is zymogen but does not acidify lumen. Q066 secretin; Q067 peristalsis; Q134 reduced bicarbonate decreases duodenal pH. Key-point plausible, source closure pending.
- Q077 correct answer thoracic duct for left leg; OpenStax §21.1 search passage supports; associated node rightduct8 is comparative distractor, possible misleading study-navigation link; verify UX before modifying.
- Q112 absolute refractory period: Na channel inactivation, consistent with previous AP evidence.
No wrong answer key identified in this first-pass set, not an assertion all distractors/all 180 are verified. Endpoint-based selection misses indirect dependencies. Preserve all question IDs and runtime until controlled correction.
### Simulation
Read simData calculation code for all 12; static conceptual review only, prior functional test logs separate. 
1 Action potential: resting→threshold→depolarization→repolarization→after-hyperpolarization sequence consistent, example voltages not universal.
2 Blood glucose: fasting/postmeal qualitative insulin/glucagon changes; scope normal physiology.
3 ADH/kidney: increased osmolality increases ADH/water reabsorption, decreases urine volume; model assumes intact renal gradient and fixed volume factors.
4 Thyroid feedback: increasing T3/T4 reduces TRH/TSH with intact axis; conditional.
5 Cardiac output: HR×SV/1000 L/min, units correct; independent sliders not physiological prediction.
6 Breathing: quiet inspiration diaphragm contracts, alveolar pressure below atmosphere; quiet expiration opposite; static schematic. No-flow pressure equality assumes open airway.
7 Lung volumes: VC, TLC, FRC, IC formulas consistent; RV not directly measured by spirometry.
8 O2 dissociation: Hill function and increased P50 right shift; illustrative numbers not patient data.
9 Digestive enzymes: assumed Gaussian curves, optimum values not measured. Keep explicit hypothetical designation.
10 Immune response: same antigen secondary response generally faster/stronger; invented curve clearly marked hypothetical.
11 Menstrual cycle: LH surge near midcycle and luteal progesterone rise; relative independent curves, not ovulation prediction; phase classification simplified.
12 Muscle contraction: constant A band, decreasing I/H, decreasing sarcomere; schematic not measured.
No new runtime simulation executed this turn yet; independent exact source verification and SVG/graph visual inspection for all remain PENDING. Do not equate code reading or functional tests with semantic validation.

## 4. QA Report
Verified prior Run 49530067061 at 212e3a48c2c376ec0449e9bb75b04aebb9e03daf: static 20/20, browser regression 2062/2062, learning 53/53, native RC3.1→RC3.2 migration/offline 10/10 = 2145/2145. Synthetic data, Chromium runner, no actual device. Artifact https://github.com/mrH2O6/human-biology-atlas/actions/runs/49530067061/artifacts/16873596109 (not independently extracted).
New evidence/geometry CI workflow committed c65536b387efd54f92d02aa4e86e146fd9685e05. New results not asserted here until run logs inspected. No runtime changes in this checkpoint.

## 5. Bug Log
RC32-001 OPEN: 114 evidence rows present; exact claims and source-specific closure incomplete.
RC32-002 PARTIAL: runtime registry integrity passed prior CI; semantic geometry open.
RC32-003 OPEN: SVG/exam/simulation semantic review incomplete and real devices untested.
RC32-004 FIXED previously: stale eight-edge static expectation corrected, twelve-edge CI passed.
RC32-005 OPEN: historical original evidence unavailable; flags preserved.
RC32-006 OPEN nonblocking: action Node20 deprecation.
RC32-007 OPEN: shared marker-end does not encode all relationship classes; i8_027 part-whole legacy blood kind most obvious; i8_054 causal; optical/mechanical cases.
RC32-008 REVIEW: Q077 link rightduct8 for question whose correct answer is thoracic duct; not a wrong answer key. Verify learning navigation.
RC32-009 OPEN: new evidence/geometry CI results pending at report creation.
## 6. Changelog
2f27beb sensory batch 29 records; 8083c5d status 83/114.
0e0b6b7 endocrine batch 31; 8bb1b29 status 114/114.
ad11d67 new evidence+SVG diagnostic script; c65536b workflow integration.
No app/runtime modifications, no main merge, no release.
## 7. Release Gate
HOLD. Full evidence record coverage is not final academic validation. No owner approval requested yet. Complete open evidence and visual/semantic QA, verify latest CI, package/inspect, real-device acceptance, then seek explicit approval. 

## 8. Run #18 — observed CI evidence (supersedes pending CI status)
Run 49534669124, job 152507733667, tested c65536b387efd54f92d02aa4e86e146fd9685e05. Completed success; logs read. All 7 new checks true (six files, 114 unique IDs, runtime snapshots match, pending status retained, locator fields present, diagnostic no page errors, accessible labels match). Prior suites rerun: static 20/20, browser 2062/2062, learning 53/53, native 10/10. Total 2152/2152 technical assertions. SVG sweep 33 rendered occurrences / 31 unique IDs, 0 reverse heuristic flags, 83 target IDs not seen. This is NOT 114-edge visual certification. Coverage expansion, path geometry and relationship legend review remain open. RC32-009 closed for this tested run only. Artifact https://github.com/mrH2O6/human-biology-atlas/actions/runs/49534669124/artifacts/16875967930 SHA256 reported by GitHub 59a957c788c343bce496fa39cd12f285b873e546876c746115f15862acd54479; ZIP bytes not independently extracted/verified. Artifact predates this report and status commits; candidate runtime unchanged. Main checked at original baseline. Release HOLD.

## 9. Semantic presentation correction and source-specific review (2026-12-15)
Run 19 (49534949903) succeeded: 59 rendered occurrences / 56 unique IDs, zero reversed-endpoint heuristic flags, 58 IDs not rendered by sweep. Not complete geometry/anatomy certification.
Presentation patch manifest audit/rc32/SEMANTIC_PRESENTATION_PATCH.json; runtime patch 005b365, cache bump 784ceed. Classified all 114 target edges in separate editorial overlay without changing any node, connection ID/endpoints/kind/label/description/reference, question bank, or learning event schema. Structural class removes SVG marker; causal and sequence styles differentiated; category label added to detail; legend updated. Q077 review navigation redirects to thoracic7, retains original Q077 node in event validation to avoid historical data loss.
Run 26 (49545791443), tested 754368db9487918e9091d4c787380eb6de0ced92, job 152546604006 logs inspected. Static 22/22, evidence and geometry 7/7, semantic patch 133/133, browser 2062/2062, learning 53/53, migration/offline 10/10 = 2287/2287 assertions. Semantic details tested for 114 IDs, actual SVG style check 56 IDs no mismatch, Q077 seeded legacy history and draft plus correct answer and actual review click passed; twelve selected simulation invariants passed. Migration uses synthetic RC3.1 history in Chromium, not real iPad/Windows. Geometry diagnostic still 56/114. No assertion of full academic SVG or all exam distractors.
New FINAL_VERIFICATION_TRACKER.json (6f58555) contains 114 original evidence records with preserved status and 19 specific flag rechecks, 18 supported key points and 1 qualified review (dg7_102). Remaining 95 original records not independently reopened this turn; prior evidence retained. Textbook actual PDF opened (581 pages); printed pages 133, 184, 194 inspected; 184 confirms iris muscle behavior, 194 names GI hormones but not specific G/I/S cell details; p133 lymphatic context. Other pages inherited from earlier batches, not represented as reread. IPST M5 book4 topic index lines 46–79, M6 book5 46–75, myTCAS blueprint lines 46–65 inspected again; scope at topic level, not guaranteed exam inclusion.
RC32-007: presentation implementation and tested technical behavior corrected; semantic classification/geometry manual validation still OPEN for complete coverage.
RC32-008: exam result navigation and history compatibility FIXED and regression-tested; Dashboard historical weak-node attribution remains unchanged by design. No claim that it is redirected in other learning surfaces.
RC32-010 OPEN: dg7_102 wording may imply sole ENS control of segmentation; ENS modulates pattern but ICC/myogenic mechanisms can contribute independently; qualify in controlled future content correction; see tracker for retrieved animal evidence and review. Existing statement not shown false in every context; do not certify.
RC32-001, 002, 003, 005 remain OPEN or partial; specific flags preserved. Final academic 0/114; no final production release.
Run 26 candidate artifact 16882711761, https://github.com/mrH2O6/human-biology-atlas/actions/runs/49545791443/artifacts/16882711761; reported SHA256 726e517ff1cb415338f9dacd781d8e4dff273558681a70fb6b979569342dd07c. Artifact predates new tracker/report; download ZIP not independently extracted.
Release gate HOLD; no merge.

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
