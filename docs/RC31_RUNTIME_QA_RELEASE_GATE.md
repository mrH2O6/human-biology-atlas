# RC3.1 Recovery — Runtime QA and Release Gate
Date: 2026-12-15 (ICT)
Tested commit: a831f597531889db24f572ed4980570cd3df8c89
Baseline / production / backup: 885126978e29b850682fbe7f5021b4a9a932c433

## Verified CI results
Run #2: https://github.com/mrH2O6/human-biology-atlas/actions/runs/49497164989
Job 152378008276 completed successfully. Logs inspected directly.
- Static recovery: 15/15
- Browser regression: 2062/2062, no uncaught JS errors
- Learning functions: 53/53
- Native same-origin migration and offline: 10/10
- Total: 2140/2140, excluding the separate earlier isolated logic tests (12/12).
Native test uses a synthetic history, actual Chromium localStorage, service worker and cache, same origin across the RC3 -> RC3.1 transition. It verifies the new controller and RC3.1 content before reload, preserves progress and draft, and reopens the app in a new tab offline. It is not an actual iPad/Windows device test or a test of the user's personal history.

## Delivery
CI packaging and upload completed. Artifact 16858047299:
https://github.com/mrH2O6/human-biology-atlas/actions/runs/49497164989/artifacts/16858047299
SHA256 recorded by GitHub: af12d86dccdf6baf67add544611d8c5ed533b061fc999cb4bf7e25aa2c0a8b3e
Expires 2027-03-15 08:25:16 UTC. Contains candidate web ZIP, source ZIP and QA outputs as configured. Archive bytes have not been independently extracted or checksum-verified in this chat. Durable source: tested commit above.

## Academic recovery and remaining limitations
See audit/recovery/RECOVERY_COUNTS.json. All 929 connection rows, 982 node rows, 6159 node fields and 1858 connection fields are present in reconstructed registers. Of these, 449 connection review rows recovered from RC3 and RC3.1, 53 amended, 480 semantically pending. 19 RC3.1 rows need specific evidence. Original historical metadata unavailable for 115 pending connection rows, 779 nodes and 5407 node field claims. Explicitly marked; no new academic certification. Original raw archives and full historical registers not recovered. Final Verified: 0. Prior report counts reflect key-point review, not complete academic verification.
Actual iPadOS Safari / Windows devices, final academic claim-level, SVG anatomical/arrow geometry and exam/simulation semantic review remain pending. Native CI success does not change these statuses.

## Bug log / changelog
- RC31-QA-001: Run #1 failed 3 native checks; test HTTP fixture returned 304 on same-second release swap. Fixed QA fixture to send fresh response and wait for actual new controller and RC3.1 cache body. Run #2 confirms resolution, 10/10 native. No application code changed for this fix.
- RC31-QA-002: GitHub Actions Node.js 20 deprecation warning (checkout@v4, setup-python@v5, upload-artifact@v4 forced to Node 24). Nonblocking in Run #2; follow-up workflow maintenance pending.
- RC31-REC-001: historical academic register metadata incomplete (counts above), open.
- RC31-REC-002: actual device and remaining academic audits, open.
- Recovered and versioned RC3.1 HTML/SW, reconciled registers and QA scripts, passed CI, packaged candidate.
- No production deployment, no changes to user's learning history.

## Release decision
TECHNICAL CI GATE PASS. Full recovery/release gate HOLD under the user's prior requirement to restore historical audit records and merge only when required criteria pass. main and backup remain RC3. Do not treat candidate QA as academic certification. No merge authorized on the basis of technical tests alone while historical evidence recovery remains incomplete.
