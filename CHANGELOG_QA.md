# V0.1.2 Changelog / QA / Bug Log
- HB-001: PC rendered; ChatGPT iPad file preview showed JS_NOT_STARTED (user evidence 14 Dec 2026). Likely preview execution restriction; actual Safari not yet tested.
- PWA manifest, PNG icons, service worker with versioned cache, offline readiness status.
- Existing V0.1.1 dataset and logic retained; original scripts compared equal except version text.
- Node --check passed for startup, core, registration and service worker scripts.
- Browser integration tests blocked: bundled Chromium/WebKit binaries unavailable, system Chromium returned ERR_BLOCKED_BY_ADMINISTRATOR for local HTTP. Offline behavior, actual iPad Safari and Windows regression are UNVERIFIED for V0.1.2.
- No public deployment performed. User must publish via HTTPS or choose another host.
- HB-001 status: remediation package prepared; pending real device UAT. Do not mark closed until Safari and offline relaunch pass.
- Content checklist unchanged; no new biology content.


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

## RC3.2 Batch 43 — Run43 post-download closure (2026-12-16 ICT)
- Runtime 394c10a7ff47e57727b7794632c745a4fa5b29b3; Run43 49804734657/job 153445736545 SUCCESS all steps. Actual downloaded artifact 17004347874: static 24/24, closure 35/35, semantic 133/133, browser 2062/2062, learning 53/53, native 10/10, full exam 8/8. Outer/web/source CRC pass, SHA256 all three match, 5/5 web/source byte match, source 81 files; downloaded HTML matches exact local skin-only patch and repository blob. Local browser navigation blocked; inspected actual CI screenshots and DOM output instead. s35/s36 clearance 25/33 SVG units from Pacinian box, correct markers and directions. RC32-020 fixed, two schematic connections verified; 56/114 cumulative, 58 pending. Simulation 12/12 educational scope retained; no model/data/question change.
- Q101–115 reviewed against sources and all options/key/explanations; actual Q111 graph visually inspected from downloaded Run43, equal peaks. Full exam UI/scoring suite passed. 15 new scoped exam verified, cumulative 146/180, 34 pending. Seven new Initial Queue key-point rows dg7_077/078/079/084/085/086/088, all final pending; 122/366 keypoint records, 244 without review. Earlier 3 IDs e115–117 located in historical status, prior counts retained. IPST ch22 topic listing reopened, myTCAS indexed text but direct open failed; full curriculum and real-device UAT pending. Per-ID evidence docs/RC32_BATCH43_EVIDENCE.json. Release HOLD; no merge or deployment.

## RC3.2 Batch 43 · 2026-12-17 ICT · QA and visual follow-up

- RC32-020 closed. Keep exact skin-only s35 and s36 paths. Move the sustained-pressure and hypodermis labels. Confirm the marker shape and orientation, physical hit path, receptor origin, target entry and screen-transformed obstacle clearance.
- RC32-021 closed. Draw s37 and s41 below the Overview tiles and separate s41 from the Motor branch. Clarify the distinction between gray grouping lines and signal arrows. Preserve the Senses route.
- RC32-022 closed. In grouped skin selection, separate labels and terminal positions of s32–s34 from each other and s35/s36. Keep s32 dotted without an arrow. Check label clearance for all five.
- Independent post-download checks recorded for baseline 49959252509 and candidate runs 49966448491, 49967062970, 49967733742 and 49968230967. Final artifact 17077487108. See docs/RC32_BATCH43_FOLLOWUP.json for checksums, measurements, limits and per-ID assessments. No release.

## RC3.2 Batch 44 · 2026-12-17 ICT

- New detail-only diagrams, hormone and applied-study notes, independent complex practice. New QA module called from full exam. Checks and limits in docs/RC32_BATCH44_REPORT.md.
- RC32-023 FIXED in test. Run 50005980556 selected both a numbered step and Next. Commit 6f56a6e isolates numbered controls. Run 50006755931 then exposed two exit controls after feedback. Commit 0bb5717 targets the header action. Run 50007162947 passed all checks with the same five web members. Both earlier failed runs excluded from delivery.
- RC32-024 OPEN. The 40-row curriculum screen found four gaps and eleven partial teaching tasks. Uncalibrated practice and incomplete academic review remain explicit. RC32-020 through RC32-022 retained. No change to release hold.

## RC3.2 Batch 45 · 2026-12-17 ICT

- Added 15 guided data activities, endocrine lookup, source notes for 37 connections, additive review ledgers and offline browser tests. Existing question and node data remain byte-identical.
- RC32-024 PARTIAL. New material is present for all 15 rows previously marked gap or partial. Seven simulated observations still need real-specimen or real-measurement checks. No automatic upgrade to complete.
- RC32-025 FIXED. First run 50056208304 revealed a JavaScript type error entering from the organ panel and a non-unique test selector for the final menu. Pass the actual button and scope the menu test to the header. Added score summary, refined planarian schematic and replaced indirect references including e93, e63 and e27. Run 50056861163 passed. Exclude the first archive.
- RC32-026 OPEN. Deep per-claim review remains for 366 initial rows. Topic indexing is complete. Retain original status fields and previously verified scopes.


## RC3.2 Batch 46 • LOCAL • 17 December 2026

- RC32-026 Corrected short causal SVG routes, optical endpoint, connector to the olfactory inset and the path to the olfactory bulb. Diagram render inspected. Browser hit testing pending.
- RC32-027 Readiness label checked the RC3.1 key. Updated to match semantic20. 19 cache and status logic cases passed in memory. Native cold reopen pending.
- RC32-028 Cancel the brief orientation trial on tab changes. State transition checked in the Node adapter. Actual device timing pending.
- Scoped references for 20 node topics, 10 connections and 6 answer explanations. Legacy data and history schema unchanged. 66 Node checks plus separate text generation and scoring tests. New browser suite unexecuted.


## Batch 46 • CI follow-up on 18 December 2026 • HOLD

The local-only notes above describe the previous snapshot. The 18 December authorization covers this development branch. Tested 2741d66777f09586c3095c913fd8f1eb44c90be1 in [GitHub Actions 50209279380](https://github.com/mrH2O6/human-biology-atlas/actions/runs/50209279380). All steps passed. Verified downloaded artifact 17188551085 and both inner packages. The five extracted web files match the previously delivered Batch 46 archive byte for byte. See docs/RC32_BATCH46_CI.json.

Chromium on Linux passed 2,062 regression checks, 53 learning checks, 11 native checks including the current cache label on cold reopen, 117 sensory lab checks, 21 layouts and 18 diagram interactions. Desktop 1440×960 and emulated touch 1024×768 and 820×1180. Reviewed sample rendered screenshots. Physical devices, actual sensory observations, full anatomy and final academic review pending. Main and deployment unchanged.


## Batch 47 • 18 December 2026 • Development only • HOLD

Tested runtime 2fa625c9c56217e6b76b2b912a22ed6fc232aee3 passed [Actions 50211018571](https://github.com/mrH2O6/human-biology-atlas/actions/runs/50211018571). Post-download verification matched all 120 tested source files and five web files. Later documentation changes are separate from the tested runtime. See docs/RC32_BATCH47_REPORT.md and docs/RC32_BATCH47_CI.json.
- Added receptor comparison, an independent switch per example, links to L08 and Explore, a local paracrine model, practice and explanations. Updated cache to semantic21. No data schema change.
- RC32-029 FIXED. Visual inspection after run 50210741987 found the Alpha leader nearest a beta cell. Corrected the cell layout and added a test that pairs each of the three leader starts with the nearest caption and its endpoint with the nearest cell boundary. Passed at 1440, 1024 and 820 px. Checked the corrected screenshots.
- Verified all 22 detail panels across three widths. Tested five islet and three receptor diagram paths with pointer input, including the two terminal inhibition bars. Fourteen other relationships use the new comparison and detail panels. Physical device QA and exhaustive scientific sign-off remain open.


## Batch 48 • 18 December 2026 • Development only • HOLD

Tested runtime cf82f99e76ecf2f5f2a278ee3a1f1b988411b203 passed [Actions 50280081044](https://github.com/mrH2O6/human-biology-atlas/actions/runs/50280081044). Verified the downloaded artifact and both embedded ZIPs including 131 source files and five web files. Later documentation changes are separate from the tested runtime. See docs/RC32_BATCH48_REPORT.md and docs/RC32_BATCH48_CI.json.
- RC32-030 corrected the renal collecting system schematic, added the sampled urinary route, and adjusted relative kidney heights in the frontal view. Distinct markers and descriptions for filtration, reabsorption, secretion and flow.
- RC32-031 fixed the Ascending caption hidden by the collecting duct. Confirmed the revised label lies between the vasa recta and the collecting duct at all three widths.
- RC32-032 corrected checks after run 50214924295. Measure two separate kidney outlines and check the six directional gaps apart from the button content. Preserved all legacy checks and added numerical balance and retry coverage.
- Verified 21 details and 20 clickable paths representing 19 distinct relationships per viewport. The urine product and direct ADH mechanism use detail panels. Updated cache to semantic22 without changing the persisted schema.


## Batch 49 • 18 December 2026 • Development only • HOLD

Tested runtime 1c50c48f3805b4a0cd8384dd8ee817fd6f6eb07f passed [Actions 50288378969](https://github.com/mrH2O6/human-biology-atlas/actions/runs/50288378969). Rechecked the outer artifact digest and CRC and both embedded ZIPs. Compared 142 source files and five web files against the tested version. The subsequent report commit contains documentation only. See docs/RC32_BATCH49_REPORT.md and docs/RC32_BATCH49_CI.json.
- RC32-033 fixed the reversed Pons to Medulla arrow. The old gap between nodes was shorter than the endpoint offsets. Set a positive gap and an explicit left-facing route, checked in three viewports.
- RC32-034 added four previously omitted compensation links to the acid-base view. Each card opens its own relationship even when the source node is shared. Reworked the carbon transport view with clickable routes and a distinct pulmonary return path.
- Verified 26 details and 20 clickable SVG paths per viewport, including eight respiratory control paths. Independently checked chloride movement, two CO2 directions, four response combinations and ten answer keys. Updated cache to semantic23.


## Batch 50 • 22 December 2026 • Development only • HOLD

Tested runtime a22cdf9120f2cbe986ce4bab342b0204661cd6dd passed [Actions 51001005449](https://github.com/mrH2O6/human-biology-atlas/actions/runs/51001005449). Confirmed artifact digest, embedded ZIP checksums, CRC, 154 source files and five web files. See docs/RC32_BATCH50_REPORT.md and docs/RC32_BATCH50_CI.json. The following report commit only adds documentation.
- RC32-035 separated parallel thermoregulatory responses. Checked all 13 routes in three viewports for direction, activation and crossings of unrelated tiles. Added a pyrogen route and kept feedback loops separate.
- RC32-036 fixed the endpoint text mismatch on r4_077 from Actions 50293091753. The added explanation about pyrogenic signals now has its own paragraph. The existing panel checks still require the canonical endpoints and new tests check the explanation too.
- RC32-037 resolved an identifier collision in the local draft for the return from Atlas. Confirmed independent topic selection and practice answers.
- RC32-038 scoped the direct file check to the tab bar after run 50999948245 matched a tab and a shortcut for the same action. Runtime unchanged.
- Cache semantic24. Checked offline cold and fever activities by opening the actual local HTML without a network or a learner fixture.


## Batch 51 • 22 December 2026 • Development only • HOLD

Tested runtime 2fa9a5e53e6b2ac0d76f1a0ccc0a8ed31570f8fe passed [Actions 51005539050](https://github.com/mrH2O6/human-biology-atlas/actions/runs/51005539050). Confirmed artifact digest, embedded ZIP checksums, CRC, 166 source files and five web files. See docs/RC32_BATCH51_REPORT.md and docs/RC32_BATCH51_CI.json. A separate commit adds these reports after testing.
- RC32-039 corrected the brief M5/18 description and added excretory structures in six animal groups alongside the waste comparison. Independent research and explanation by learners are still pending.
- RC32-040 expanded the waste view with two amino acid nitrogen links. Checked direction, hit testing, markers and unrelated tiles along all seven routes in three viewports.
- RC32-041 corrected an initial test assumption about G50 membership. The group contains two respiration links in addition to the two amino acid links in scope.
- Added five practice tabs, separate transient responses and cache semantic25. Verified the archived app against the source, including the previous simulation baseline.


## Batch 52 • 23 December 2026 • Development only • HOLD

Tested commit f89d1331f93a58358a9a90a6662f402645e186e0 passed [Actions 51011855741](https://github.com/mrH2O6/human-biology-atlas/actions/runs/51011855741). Verified artifact digest, ZIP checksums and CRC, 180 source files and five web files. See docs/RC32_BATCH52_REPORT.md and docs/RC32_BATCH52_CI.json for the test scope. Reports are committed separately after testing.
- RC32-042 distinguished a possible obstruction from a site association in the renal disorders view. The bladder association has a dashed line without an arrow. Three relationships were tested with pointer and touch input in three viewports.
- RC32-043 separated the paired ureters from the shared outlet. Six scenes distinguish storage and voiding, the side of an obstruction and a possible ascending infection. Added five tabs and cache semantic26.
- RC32-044 restored Batch 51 in the static reconstruction sequence before applying Batch 52. Re-ran the workflow after the initial recovery check failed.


## Batch 53 • 23 December 2026 • Development only • HOLD

Tested commit 055406ea33fc4f2cf5f03d5d7af0ec0c9d4f6254 passed [Actions 51235006341](https://github.com/mrH2O6/human-biology-atlas/actions/runs/51235006341). Checked artifact digest, ZIP integrity, 194 source files and the five web files. See docs/RC32_BATCH53_REPORT.md and docs/RC32_BATCH53_CI.json. Reports are committed separately after the tests.
- RC32-045 made the two effects of renal impairment separately selectable in the renal disorders SVG. Rechecked the existing three routes and the dialysis diagram alongside the new pair.
- RC32-046 separated respiratory and renal responses to a pH disturbance in the interactive timeline. Distinguished reclamation of filtered bicarbonate from the addition of new bicarbonate through net acid excretion.
- RC32-047 distinguished the kidney as a hormone source from red marrow as the production site. The EPO diagram separates the initial signal, delayed response, recovery and a limited response in chronic kidney disease.
- RC32-048 fixed the initial test sequence by returning to Mechanisms before opening the two kidney branches. Added a transition assertion and explicit organ action labels.
- RC32-049 check the retained position after the anemia shortcut and explicitly start on question 1 for the sequential quiz checks. This correction only changes the test.
- New practice answers are transient. Updated the offline cache to semantic27 and checked cache migration and direct file behavior.


## Batch 54 • 23 December 2026 • Development only • HOLD

Tested commit cfbbde669f9053f0b8f17a401b810684c995193f passed [Actions 51238671812](https://github.com/mrH2O6/human-biology-atlas/actions/runs/51238671812). Checked artifact digest, ZIP integrity, 208 source files and the five web files. See docs/RC32_BATCH54_REPORT.md and docs/RC32_BATCH54_CI.json. Reports are committed separately after the tests.
- RC32-050 distinguished excretion of excess water from the signal for negative feedback. Nine arrows in the two branches of the water balance diagram now have direct interaction and endpoint checks.
- RC32-051 added separate solute amount and volume controls. All 16 combinations display the molar concentration of one solute. This exercise uses its own values, independent of plasma osmolality.
- RC32-052 separated low hormone supply, reduced response and reduced osmotic gradient. The diagram places V2 and AQP2 on opposite sides of the principal cell and provides text controls for each selectable region.
- New exercises use transient answers. Updated the offline cache to semantic28 and checked migration and direct file behavior.


## Batch 55 • 23 December 2026 • Development only • HOLD

Tested commit ddf88186c6f848fe43a19f70bc8ce07a9963a52e passed [Actions 51270470463](https://github.com/mrH2O6/human-biology-atlas/actions/runs/51270470463). Checked artifact digest, ZIP integrity, 223 source files and the five web files. See docs/RC32_BATCH55_REPORT.md and docs/RC32_BATCH55_CI.json. Reports are committed separately after the tests.
- RC32-053 separated category relationships and transport. Nine links in the comparative overview now have no arrowheads, with separate paths to the three double-circuit examples.
- RC32-054 distinguished the two passes through the same ventricular compartment in the frog and lizard schematics. Added notes on cutaneous return and crocodilian shunting. The insect example separates gas transport from hemolymph circulation.
- RC32-055 covered open and closed transport, single and double circuits, and independent chamber counts in the comparison table. Added 64 ordered pair checks per viewport.
- RC32-056 run 51269819483 caught six layouts where two path starts in each touched the source boundary. Moved those starts one SVG unit outward. The revised run used the same geometric checks. Reduced the height of the top selection menu at tablet widths.
- Updated the offline cache to semantic29. New activities use temporary state.


## Batch 56 • 23 December 2026 • Development only • HOLD

Tested commit 47a8c13cf35621727c302d5a1ad28edb8d544b7a passed [Actions 51280575969](https://github.com/mrH2O6/human-biology-atlas/actions/runs/51280575969). Checked artifact digest, ZIP integrity, 238 source files and the five web files. See docs/RC32_BATCH56_REPORT.md and docs/RC32_BATCH56_CI.json. Reports are committed separately after the tests.
- RC32-057 removed the directional arrow from the reference between hearttarget and heart5. Classified conduction, transmitters, target effects and input variables independently. Retained the six autonomic examples and added epi and heart5.
- RC32-058 distinguished SA automaticity, AV delay and ventricular contraction in the front-view schematic. Separated neural NE and ACh from adrenal catecholamines. Receptor details appear in support material.
- RC32-059 added a single-ventricle EDV and ESV exercise. Uses unrounded mL/min as the percentage baseline. Tested 64 combinations per viewport including Q127. No changes to exam scoring or simulation baselines.
- RC32-060 run 51279923013 stopped because the offline locator matched two calculator controls. Scoped each locator and retested both paths. Rechecked every percentage change and increased arrow label clearance.
- Updated cache version to semantic30. No deployment.


## Batch 57 • 23 December 2026 • Development only • HOLD

Tested commit a1821948e8c8e27a304155b2b758bd9ba951ae55 passed [Actions 51331806650](https://github.com/mrH2O6/human-biology-atlas/actions/runs/51331806650). Checked artifact digest, ZIP integrity, 253 source files and the five web files. See docs/RC32_BATCH57_REPORT.md and docs/RC32_BATCH57_CI.json. Reports are committed separately after the tests.
- RC32-061 rerouted c5_070 away from the Artery label. Added clickable c5_078 and c5_079. The four flow segments are solid and the two variable relationships are dashed. Checked six vessel and thirteen pressure paths and their arrowheads.
- RC32-062 separated volume per time from mean speed. Added 16 parallel network settings and 10 single-tube settings. Displayed the held quantity and distinguished total area from the cross section of a single branch.
- RC32-063 connected CO and SVR to pressure with stated units, CVP and assumptions. Added 16 settings and both negative feedback directions. Marked advanced calculations and afferent nerve details as supplemental. Retained prior simulation baselines and the main exam.
- RC32-064 [first run](https://github.com/mrH2O6/human-biology-atlas/actions/runs/51330524965) failed the vessel diagram bounds check at all three widths. A missing y coordinate put the vessel-wall caption outside the drawing. Set x to 250 and y to 462. Rechecked 36 text positions locally and repeated the unchanged browser suite.


## Batch 58 • 23 December 2026 • Development only • HOLD

Tested commit 90962108cb71c1e21731d8cb81fbc2266e24a6c5 passed [Actions 51338239410](https://github.com/mrH2O6/human-biology-atlas/actions/runs/51338239410). Checked artifact digest, ZIP integrity, 268 source files and the five web files. See docs/RC32_BATCH58_REPORT.md and docs/RC32_BATCH58_CI.json. Reports are committed separately after the tests.

- RC32-065 rebuilt exchange6 to show the two gas gradients, four transfer directions and four G23 relationships. Added labeled dashed links for factors and blood conditions. Fixed the missing y coordinate of the legend during local testing. Checked endpoints, markers and accessible selection in the browser.
- RC32-066 separated oxygen saturation, oxygen bound to Hb, total arterial oxygen content and systemic oxygen delivery. Added 16 binding examples and 16 Hb and flow comparisons with units.
- RC32-067 added an interactive Hill curve with 15 PO₂ and P50 pairs. Checked the plotted point, the half-saturation identity and comparison at equal PO₂. The equation is labeled supplemental.
- RC32-068 distinguished anemia from the mechanism of thalassemia. Reviewed 21 concepts, 19 relationships, six prior keys and the explanations attached to the new exercises. No diagnostic thresholds or treatment guidance.


## Batch 59 • 24 December 2026 • Development only • HOLD

Tested commit 28091e69635dfc3e8ad760014d7b775a6dd9b03a passed [Actions 51516549034](https://github.com/mrH2O6/human-biology-atlas/actions/runs/51516549034). Checked artifact digest, ZIP integrity, 283 source files and all five web files. See docs/RC32_BATCH59_REPORT.md and docs/RC32_BATCH59_CI.json. The documentation follows in a separate commit.

- RC32-069 added the three-field blood typing exercise, revised abo5 labels and conditional agglutination arrows. Verified all eight model readings.
- RC32-070 added reversible switches between red cells and plasma with retained D status. Verified all 64 red-cell and 16 plasma pairs plus round trips.
- RC32-071 linked IgG transfer with RhD sensitisation. Verified the four maternal-antibody and fetal-antigen combinations. Scoped review of 18 concepts, 9 relationships and two prior answer keys.
- RC32-072 fixed a fixture identifier in the semantic disjointness check after failed run 51516059191. Restored ctrl56 and reran the complete suite with the full expected mapping.


## Batch 60 • 24 December 2026 • Development only • HOLD

Tested commit 4e9de0bce1f8467a1b35b8d573d801af785c3b83 passed [Actions 51524544889](https://github.com/mrH2O6/human-biology-atlas/actions/runs/51524544889). Checked artifact digest, ZIP integrity, 298 source files and all five web files. See docs/RC32_BATCH60_REPORT.md and docs/RC32_BATCH60_CI.json. Reporting follows in a separate commit.

- RC32-073 routed c5_105 and c5_107 clear of the vascular spasm tile. Measured 3,076 centerline samples on 12 updated paths. No unrelated shape intersections.
- RC32-074 moved the thrombin feedback loop c5_106 from 2 to 15 SVG units inside the right edge. Verified both feedback arrowheads, dash patterns and activation.
- RC32-075 added hemostasis diagrams, four exercises and independent practice. Compared 160 rendered states including all six orders of the three switches in each binary model.
- RC32-076 corrected navigation order in local QA to follow displayed mechanism groups. Retained checks for all twelve connections.


## Batch 61 • 24 December 2026 • Development only • HOLD

Tested commit e89855eb922ba3e53b387cb5350a183f650368ed passed [Actions 51582553440](https://github.com/mrH2O6/human-biology-atlas/actions/runs/51582553440). Checked artifact digest, ZIP integrity, 313 source files and all five web files. See docs/RC32_BATCH61_REPORT.md and docs/RC32_BATCH61_CI.json. Reporting follows in a separate commit.

- RC32-077 connected renal perfusion to RAAS and atrial stretch to ANP. Restored visibility at both endpoints when jumping from the lesson.
- RC32-078 traced 18 directed paths with 3,298 samples. Added the parallel pressure response, negative feedback and ANP inhibition.
- RC32-079 checked 192 rendered outcomes including all six orders of the three controls in each model. Preserved exam draft and Q028 and Q038.
- RC32-080 fixed a false positive in local QA by checking distinct dash patterns for existing CAUSAL edge r4_051 and feedback r4_054. Checked inhibition marker on r4_056.


## Batch 62 • 25 December 2026 • Development only • HOLD

Tested commit 31c68457c5c6673f8497926782d1af6a6aff8f88 passed [Actions 51711933569](https://github.com/mrH2O6/human-biology-atlas/actions/runs/51711933569). Checked artifact digest, ZIP integrity, 329 source files and all five web files. See docs/RC32_BATCH62_REPORT.md and docs/RC32_BATCH62_CI.json. Reporting follows in a separate commit.

- RC32-081 made G28 visible on dis5. Seven selectable links cover delivery, venous return, narrowing and conditional injury. Five more jumps open existing clot5 paths.
- RC32-082 separated plaque in the vessel wall, clot and open lumen in three cross sections. Checked the risk dash on c5_129, arrow endpoints and clearances over 2,028 sampled points.
- RC32-083 added four independent experiments. Replayed 192 input sequences. Area and oxygen examples use hypothetical units and have no diagnostic thresholds.
- RC32-084 checked search, return from the platelet lesson, retained prediction, review links, independent practice score and a saved exam draft. The original dataset and question bank remain unchanged.
- RC32-085 separated the clot model from the clot5 Atlas screenshot. Initial run 51709814063 retained 72 distinct names. The new run has 75 separate captures and a guard against overwrites. All five browser files match the first run byte for byte.


## Batch 63 • 27 December 2026 • Development only • HOLD

Tested commit 37e183a8cf874e2c63a33b6c471e3ea183f97da8 passed [Actions 52095149525](https://github.com/mrH2O6/human-biology-atlas/actions/runs/52095149525). Verified the downloaded artifact digest, both ZIP hashes and CRC, 344 source files and all five web files. See docs/RC32_BATCH63_REPORT.md and docs/RC32_BATCH63_CI.json. Documentation follows in a separate commit.

- RC32-086 exposed 13 selectable relationships in animal6. Eight classification lines, three association lines and two arrows for air passage and ventilation support. Checked endpoints and interaction across three viewports.
- RC32-087 added paired illustrations and four models. Independently integrated the gill equations for eight settings. Compared 192 renderings under permuted input order and decoded 148 arrow instances across 45 SVG states.
- RC32-088 added search aliases, independent practice, prediction and sequencing. Tested return navigation, preservation of original exam progress and cache semantic37.
- RC32-089 corrected the lower text margin for the spiracle label. Initial run 52094387652 failed nine layout checks. Raised the baseline by 15 SVG units, shortened the wall and passed the unchanged browser suite. All 75 screenshot names are distinct.


## Batch 64 • 28 December 2026 • Development only • HOLD

Tested commit e1896adebd840c779ac6a08d394b6af25dc6bffc passed [Actions 52214385791](https://github.com/mrH2O6/human-biology-atlas/actions/runs/52214385791). Verified the downloaded artifact digest, both ZIP hashes and CRC, 360 source files and all five web files. See docs/RC32_BATCH64_REPORT.md and docs/RC32_BATCH64_CI.json. Documentation follows in a separate commit.

- RC32-090 added an optional airway map in respview6 and retained the original anatomy view. Six arrows track inhalation. Three dashed links mark structure, protection and clearance. Tested all nine links at three viewport sizes.
- RC32-091 added six paired illustrations and four activities. Checked 144 control permutations, 64 site transitions, 76 arrow shapes and 765 centerline samples. Compared 75 prior lesson screenshots with Batch 63. Identical RGB pixels in 75 pairs.
- RC32-092 corrected the airflow arrow direction in the mucus diagram before the branch update. Verified all eight settings, including the position of the trapped particle.
- RC32-093 added search aliases, shortcuts, prediction, sequencing and isolated practice. Tested return navigation, the saved exam draft, direct opening and semantic38 cache migration.


## Batch 65 • 28 December 2026 • Development only • HOLD

Tested commit 7ff4e2d439156611a7de8cc34f3e32d8d5db5a18 passed [Actions 52218335966](https://github.com/mrH2O6/human-biology-atlas/actions/runs/52218335966). Verified the downloaded artifact digest, both ZIP hashes and CRC, 376 source files and all five web files. See docs/RC32_BATCH65_REPORT.md and docs/RC32_BATCH65_CI.json. Documentation follows in a separate commit.

- RC32-094 added a switchable alveolar cell and function map without replacing the anatomy view. Two causal arrows and six dashed associations. Tested each edge on three viewports.
- RC32-095 corrected the lobe label and fissure positions in the frontal lung schematic before uploading. Compared the 75 Batch 64 screenshots against their previous run. Identical RGB pixels in 75 pairs.
- RC32-096 added partial pressure, Fick ratio, ideal interface and oxygen tracing activities. Checked 144 input permutations, 64 layer transitions, 26 arrow shapes and 706 connector samples.
- RC32-097 added search, predictions, ordering and practice, preserving the existing bank. Verified navigation, local opening, saved exam draft and cache semantic39.


## Batch 66 • 28 December 2026 • Development only • HOLD

Tested commit 2d51dd2ddae14dee88c2c03fbbbce58263c9785f passed [Actions 52259428286](https://github.com/mrH2O6/human-biology-atlas/actions/runs/52259428286). Verified the downloaded artifact digest, both ZIP hashes and CRC, 392 source files and all five web files. See docs/RC32_BATCH66_REPORT.md and docs/RC32_BATCH66_CI.json. Documentation follows in a separate commit.

- RC32-098 added the muscle and pressure map. Verified eight directional paths on three viewports and retained the causal classification of r6_079 in both chapters.
- RC32-099 adjusted the airway arrow and split the graph grid around its axis label before upload. The prior lesson had 75/75 matching RGB screenshots.
- RC32-100 added a four-phase cycle, ventilation calculations, separate practice and cache semantic40. Validated 94 settings sequences, 81 chart sample pairs, 24 arrow shapes, 1,026 route samples and 1,024 response patterns.
- RC32-101 documented an incorrect nerve attribution in the reference handout. Retained C3–C5 and the existing nerve route. Verified separate practice scores and saved exam continuity.


## Batch 67 • 28 December 2026 • Development only • HOLD

Tested commit c6f4c6a7870dba9b93c82f4dace2829a44554e0b passed [Actions 52265063718](https://github.com/mrH2O6/human-biology-atlas/actions/runs/52265063718). Verified the downloaded artifact digest, both ZIP hashes and CRC, 409 source files and all five web files. See docs/RC32_BATCH67_REPORT.md and docs/RC32_BATCH67_CI.json. Documentation follows in a separate commit.

- RC32-102 added the formula map and clarified sums versus multiplication. Checked the endpoints and click or touch interaction on 11 paths across three viewports.
- RC32-103 separated absolute volume graphs from relative spirometry. Verified 440 control sequences, 128 marked points, 288 curve segments and 176 component widths across the sampled illustrations.
- RC32-104 added graph interpretation, discrete scoring and cache semantic41. Checked 1,024 binary practice patterns, 146 replay checks and cross-lesson draft retention. Of 93 B66 screenshots, 93 matched prior RGB pixels.
- RC32-105 checked the project handout, documented the two example sets and reviewed 12 original keys. Clarified the scope of Q057 and the fixed-variable assumption in Q131.


## Batch 68 • 28 December 2026 • Development only • HOLD

Tested commit 49c19b865dc848baee2604847a3f80c057d29049 passed [Actions 52321340570](https://github.com/mrH2O6/human-biology-atlas/actions/runs/52321340570). Verified the downloaded artifact digest, both ZIP hashes and CRC, 426 source files and all five web files. See docs/RC32_BATCH68_REPORT.md and docs/RC32_BATCH68_CI.json. Documentation follows in a separate commit.

- RC32-106 added partial-pressure sketches for both exchange sites. Rechecked all six B58 paths and endpoints in three Chromium viewports.
- RC32-107 added separate predictions for each gas with reset and retry. Checked 648 pairs, 1,812 input sequences, 1,024 scoring patterns and cross-lesson draft isolation. Of 96 B67 screenshots, 96 matched previous RGB pixels.
- RC32-108 clarified the nonzero difference across the membrane in Q059 and Q129. Only those prompts and explanations changed in the bank. No changes to keys, ordering or choices.
- RC32-109 documented the percent versus pressure issue on project book page 152. Verified dry-gas arithmetic and the semantic43 offline cache against previous versions.


## Batch 69 • 30 December 2026 • Development only • HOLD

Tested commit a87e57d2d92d4c16b1e36462b2523456bb14a1a5 passed [Actions 52726884326](https://github.com/mrH2O6/human-biology-atlas/actions/runs/52726884326). Verified the artifact digest, both ZIP hashes and CRC, all 443 source files and the five web files. The separate documentation commit contains RC32_BATCH69_REPORT.md and RC32_BATCH69_CI.json under docs.

- RC32-110 added two selectable peripheral receptor locations to control6. The gold dashes indicate classification. Verified absence of arrowheads in all three viewport sizes.
- RC32-111 clarified pontine modulation, brainstem rhythm and the motor pathway. Rechecked the earlier B49 arrow and the other links across all ten paths in the breathing control diagram.
- RC32-112 compared total and alveolar ventilation, receptor stimuli and steady-state gas balance. Checked 312 input sequences and 96 bar widths.
- RC32-113 isolated prediction answers and quiz progress, tested 567 response pairs and 1,024 correctness patterns and updated the offline cache to semantic44. Of the 99 B68 reference screenshots, 99 matched at the pixel level.


## Batch 70 • 30 December 2026 • Development only • HOLD

Tested commit f3e4840db2bb5b8271ae0c1db9238777e8b4e1b5 passed [Actions 52776988772](https://github.com/mrH2O6/human-biology-atlas/actions/runs/52776988772). Verified the artifact digest, both ZIP hashes and CRC, all 460 source files and the five web files. The separate documentation commit contains RC32_BATCH70_REPORT.md and RC32_BATCH70_CI.json under docs.

- RC32-114 added a CO₂ and pH submap with eight selectable arrows and a return control in control6. Verified both endpoints and pointer activation in all three viewports.
- RC32-115 separated the initial disturbance, net buffer reaction and pH response. Tested four disturbances and four compensation patterns.
- RC32-116 isolated paired predictions and quiz progress. Checked 234 paired answers, 520 preset changes and 1,024 binary practice outcomes.
- RC32-117 moved the bicarbonate label and shortened the renal caption after reviewing the first run. Added a Chromium geometry check and compared the final rendering to the first run. Cache version semantic46. The B69 screenshot comparison found 99 of 99 pixel-identical images.


## Batch 71 • 30 December 2026 • Development only • HOLD

Tested commit 47238f2fe099dcd32dddaf4daafac94bf3c688bc passed [Actions 52785840402](https://github.com/mrH2O6/human-biology-atlas/actions/runs/52785840402). The downloaded artifact matched its digest. Both inner ZIPs passed CRC and SHA-256 checks. All 477 source files and five web files matched the tested revision. See RC32_BATCH71_REPORT.md and RC32_BATCH71_CI.json under docs for details.

- RC32-118 added a selectable G37 diagram for three mechanisms. Tested six topic shortcuts and three directed links. Marked CO binding separately from causal effects.
- RC32-119 added six scene pairs, four models and hidden predictions. Separate total diffusion from rate per unit area and available sites from actual occupancy.
- RC32-120 kept practice edits and temporary grades independent of saved exams. Verified 225 paired votes, 375 changes of preset and every final response vector in the ten-item practice.
- RC32-121 corrected the Python reference rounding for 15.8203125% and tightened the SVG lower boundary to 700. Both Chromium runs recorded identical values in 75 cases. Parallelized 18 isolated Playwright lesson suites in pairs. The workflow, deployment settings and previous suites are unchanged. Cache semantic47.


## Batch 72 • 31 December 2026 • Development only • HOLD

Tested commit 9595065d5eb264725884a98bcdd982be56f7a51a passed [Actions 52880557565](https://github.com/mrH2O6/human-biology-atlas/actions/runs/52880557565). The downloaded artifact matched its digest. Both inner ZIPs passed CRC and SHA-256 checks. All 494 source files and five web files matched the tested revision. See RC32_BATCH72_REPORT.md and RC32_BATCH72_CI.json under docs for details.

- RC32-122 added G38, a selectable map of six topics and four directed edges. Preserved the existing B53 hypoxia and EPO shortcut.
- RC32-123 added six paired scenes and four experiments. Separate ambient oxygen fraction from partial pressure, total ventilation from alveolar ventilation, and cardiac output from blood pressure. Show the delay in erythropoiesis in the explanatory text.
- RC32-124 tested the prediction reset across 400 preset changes, 225 vote pairs, 43 control orders and every final practice vector. Verified 36 synthetic exam drafts carried over from B71.
- RC32-125 recalculated 11 existing keys and tested the new four-edge SVG. Added three guide questions and four text shortcuts. Reduced two overlapping hit strokes in the standalone guide from 34 to 24 SVG units. Verified all six pairs of activation areas in the guide and the Atlas. Cache semantic48. No deployment changes.


## Batch 73 • 1 January 2027 • Development only • HOLD

Tested commit 3446971284d92dd19dc0131f39e358450173971c passed [Actions 53017520719](https://github.com/mrH2O6/human-biology-atlas/actions/runs/53017520719). The downloaded artifact matched its digest. Both inner ZIPs passed CRC and SHA-256 checks. All 511 source files and five web files matched the tested revision. See RC32_BATCH73_REPORT.md and RC32_BATCH73_CI.json under docs for details.

- RC32-126 added a four-topic G39 map. A dashed line shows the effect on pleural pressure. A solid hormone-target arrow runs from epinephrine to the bronchiole.
- RC32-127 separated the pressure driving airflow from the pressure across lung tissue. Models use gauge pressures and distinguish no net airflow from loss of lung distension. The airway model includes zero driving pressure.
- RC32-128 verified 350 preset changes, 225 vote pairs, 43 setting orders, all 59,049 final practice vectors, and a shared bronchiole shortcut across B71 and B73. Added the respiratory trace and linked two relevant diaphragm questions in the guide. The bank is unchanged.
- RC32-129 documented the remaining 12 r6 relationships without per-lesson SVG evidence. Distinguish structural links without arrowheads from missing records. Checked the offline guide and its three new application exercises. Cache semantic49. No deployment changes.

## Batch 74 • 1 January 2027 • Development only • HOLD

Tested [code 665fc6a6](https://github.com/mrH2O6/human-biology-atlas/tree/665fc6a6eaa326a03de5f277e2f0353c8bf677bf) passed [Actions 53114431676](https://github.com/mrH2O6/human-biology-atlas/actions/runs/53114431676). Verified the downloaded artifact digest, CRC, both inner hashes and byte identity of 529 source files and five web files. See RC32_BATCH74_REPORT.md and RC32_BATCH74_CI.json in docs.

- RC32-130 added a comparative digestion lesson with six paired scenes, four experiments, six predictions, three sequences and ten practice items. Kept the distinction between a comparison without an arrowhead and five paths showing possible movement.
- RC32-131 separated chicken and earthworm pathways, ruminant mixing, regurgitation and forward passage. The paired directions have independent hit strokes.
- RC32-132 fixed the abomasum image in the isolated surface exercise after inspecting the first candidate. Verified all four choices before and after revealing the answer. Use code 665fc6a6 for the web package.
- RC32-133 verified 648 preset switches, 202 answer pairs, 24 setting orders and 59,049 final practice vectors. Added a 127-record digestion trace, three supplemental questions and staged feeding prompts. Cache semantic50. No publication changes.

## Batch 75 • 2 January 2027 • Development only • HOLD

Tested [code 0507b921](https://github.com/mrH2O6/human-biology-atlas/tree/0507b92115414fb96224b63e7334a0b96f510473) passed [Actions 53282285745](https://github.com/mrH2O6/human-biology-atlas/actions/runs/53282285745). Rechecked the artifact digest, both package hashes, CRC and the bytes of all 548 source files and 5 web files. See RC32_BATCH75_REPORT.md and RC32_BATCH75_CI.json in docs.

- RC32-134 introduced the 15-site trace, with a separate duodenal landmark above the transverse colon and left and right from the body's perspective. Retained the distinction between stomach outflow and sphincter function.
- RC32-135 added the alternative mouth7 flow diagram. All 14 G41 directions use separate targets and reachable details. Captured 42 activations at three widths. The standard Atlas view remains available.
- RC32-136 added four experiments, a comparison of three gates in two states, paired visual explanations, picture practice and route ordering. Distinguish mixing from propagation and blood transport from lymphatic transport.
- RC32-137 verified 936 switches, 230 response pairs, 24 setting orders and 59,049 complete response vectors. Compared 99 earlier G40 captures, with 99 pixel matches. Supplied the updated digestion trace, 11 bank-key checks and five application prompts in the companion. Cache semantic51. No deployment changes.
