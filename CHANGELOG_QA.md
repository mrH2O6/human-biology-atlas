# V0.1.2 Changelog / QA / Bug Log
- HB-001: PC rendered; ChatGPT iPad file preview showed JS_NOT_STARTED (user evidence 14 Dec 2026). Likely preview execution restriction; actual Safari not yet tested.
- PWA manifest, PNG icons, service worker with versioned cache, offline readiness status.
- Existing V0.1.1 dataset and logic retained; original scripts compared equal except version text.
- Node --check passed for startup, core, registration and service worker scripts.
- Browser integration tests blocked: bundled Chromium/WebKit binaries unavailable, system Chromium returned ERR_BLOCKED_BY_ADMINISTRATOR for local HTTP. Offline behavior, actual iPad Safari and Windows regression are UNVERIFIED for V0.1.2.
- No public deployment performed. User must publish via HTTPS or choose another host.
- HB-001 status: remediation package prepared; pending real device UAT. Do not mark closed until Safari and offline relaunch pass.
- Content checklist unchanged; no new biology content.
