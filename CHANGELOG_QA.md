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
