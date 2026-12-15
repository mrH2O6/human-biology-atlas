# RC3.2 — Checkpoint 01 / Release Gate HOLD
Date: 2026-12-15 ICT
Production baseline: 168cf9c479beb6c8943d1e7d1697b5b58f8f8099
Development branch: development/rc32-priority2-semantic-audit

## Master plan / content checklist
- [x] Pin RC3.1 production and create isolated branch.
- [x] Extract 114 unique priority 2 rows from 480-row pending queue; retain every original field in separate overlay.
- [ ] Individually audit all 114 source/target/direction/label/description claims against inspected textbook pages and exact academic source passages.
- [ ] Verify IPST/myTCAS scope per row; distinguish core and supplementary.
- [ ] Amend only necessary app text and semantics, preserving IDs and storage; inspect SVG arrows and dependent exam/simulation.
- [ ] Repeat technical QA on actual RC3.2 candidate, package and inspect delivery.
- [ ] Obtain release approval before merge.

## Academic validation
11 preliminary neural key-point reviews, 103 not reviewed, 0 final verified. All 114 retain PENDING release status. See PRIORITY2_SEMANTIC_AUDIT.csv. Original recovery files and HISTORICAL_STATUS_UNAVAILABLE remain unchanged.
Textbook local PDF independently counted 581 pages; printed pages 162–168 inspected as rendered images. PDF page offset +14 for this range. Full book not yet audited. External URLs and locators in overlay require independent re-opening and confirmation; IPST/myTCAS scope not individually certified. Preliminary labels must not be treated as academic verification.

## QA report
Checkpoint integrity test and branch-specific workflow added. Actions run 49515265402 was queued at inspection; no pass asserted. Baseline runtime unchanged; existing RC3-to-RC3.1 migration test is not RC3.1-to-RC3.2 migration. Device, SVG, exam, simulation and actual candidate QA pending.
https://github.com/mrH2O6/human-biology-atlas/actions/runs/49515265402

## Bug log
- RC32-001 OPEN: 103 unreviewed rows and 11 partial; exact external evidence not fully confirmed.
- RC32-002 OPEN: historical recovery limitations inherited; do not overwrite unavailable status.
- RC32-003 OPEN: actual candidate runtime/geometry/exam/simulation/device validation not performed.
- RC32-004 OPEN: workflow run pending at initial inspection; candidate version and migration test not updated.

## Changelog
- dcd346357765d8d203fe44cf493821aa36466576: scope overlay and preliminary reviews.
- 3fe13aa3c5275c735ee9a0b7523530273ef64eb0: checkpoint integrity assertions.
- 60e56c9496d2b52846a1e18548866bc2b915bb0f: checkpoint CI workflow.
No runtime modifications, no release, no main merge. Packaging from checkpoint workflow is baseline only, not an RC3.2 production deliverable.

## Release decision
HOLD. Academic and actual candidate QA incomplete. Owner approval not requested until release criteria satisfied. No auto-merge.
