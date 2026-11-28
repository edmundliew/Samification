# Samification development context

Read `docs/HANDOVER.md` first. The handover branch is `development/v0.2-staff-access`; main historically contains an older app snapshot plus the published privacy page.

This is a SwiftUI iPhone/iPad app with Supabase Auth, ward-scoped clinician access, patient pairing and server-scored medication practice. Administrator approval is separate from authentication. Patients access only their paired admission. Preserve backend row-level security, immutable regimen snapshots and append-only assessment evidence.

The owner wants Claude Code to take over development, beginning with an implementation-gap audit. Audit the actual source and backend evidence, distinguish verified behavior from assumptions, then fix agreed priorities incrementally. Preserve local changes and commit every release to GitHub. Do not infer clinical competency or actual medication adherence from game scores.

Navigation redesigns in `handover/prototypes/samification-role-flows.html` are proposals awaiting the owner's choice. The gameplay preview card on the welcome screen was approved and implemented in build 10.

Run `sh scripts/verify.sh` and `swift test` for applicable changes, plus Xcode build/UI checks for SwiftUI work. Backend test runners under `supabase/tests` accept a local PGlite module path and use isolated databases. Review individual runners before invoking them. The web portal has `node --test web/admin/test.mjs`.

Live migrations 001–004 were manually applied. Reconcile migration history before adopting CLI migrations. A fresh clone needs `Config/Local.xcconfig`, based on the example, with the Supabase publishable client key. Privileged backend keys, signing certificates, reviewer passwords and real patient records belong outside Git.

App Store Connect status and live backend state must be checked again. The last confirmed App Store submission used build 9 and was Waiting for Review on 14 November 2026. Builds 10 and 11 were visible in TestFlight; build 11's source provenance is unresolved. Never assume build 11 matches this checkout. Check the highest uploaded build number before preparing another release.
