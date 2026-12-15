# RC3.1 User Acceptance Testing — 2026-12-15

Production commit: 168cf9c479beb6c8943d1e7d1697b5b58f8f8099

Source: user-reported actual-device acceptance checklist, plus earlier screenshot showing RC3.1 initial launch and OFFLINE READY. These are not independently executed tests by the assistant.

| Check | Result |
|---|---|
| Select organs and connection arrows | USER_REPORTED_PASS |
| Zoom and pan | USER_REPORTED_PASS |
| Active Recall, Connection, Simulation and Exam | PENDING |
| Existing bookmarks and learning history | PENDING |
| Airplane Mode, close and reopen app | USER_REPORTED_PASS |
| Open app on Windows PC | USER_REPORTED_PASS |

Summary: 4 of 6 checklist groups passed, 2 pending, no failure reported. Exact OS/browser version and comprehensive Windows functional coverage not established. Initial iPad launch separately supported by screenshot. Native migration CI used synthetic data, not actual personal progress; no personal data accessed. Technical CI 2140/2140 remains separate. Academic status remains Partial Academic Validation. No app or production changes made. Recommend completing the two remaining checks, especially preservation of existing history, before next production update. Store this report on recovery branch to avoid unnecessary deployment.
