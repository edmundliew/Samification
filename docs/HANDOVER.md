# Samification handover to Claude Code

Prepared 28 November 2026. This checkpoint consolidates the current local source, GitHub development history, the published privacy page, prototypes, sample CSVs and selected fictional review media. Historical documents retain their original dates and may describe older states.

## Start here

Use the development branch, which includes all work through build 10 and this handover.

```sh
git clone --branch development/v0.2-staff-access https://github.com/edmundliew/Samification.git
cd Samification
git status
```

On the existing Mac, the checkout is at `/Users/edmundliew/Documents/Codex/2026-10-31/i-w/Samification`. Open that folder in Claude Code and read `CLAUDE.md`. A new clone avoids local signing/build caches. Do not run two coding agents editing this checkout concurrently.

The initial task is a gap audit. Report each finding with file/line evidence, impact, reproduction steps, whether verified or suspected, and a proposed fix. Assess normal paths and failure/retry/expiry/restart cases. Then implement agreed fixes and record release commits.

## Product intent and accepted behavior

Nurses or clinicians import and verify a medication CSV, assign a medication challenge to a patient admission, send a short-lived game code, and review auditable patient performance. This trains and assesses virtual medication preparation before a clinician makes a separate decision under hospital policy.

Three access contexts exist. Approved clinicians work within their ward scopes. Patients pair to their own admission using a game code. Administrators approve and suspend staff access in a separate web portal. Email authentication and domain membership do not automatically approve any role.

The connected clinician UI uses Patients, Account and Help tabs. Medication review, assignment, pairing and results belong to the selected admission. The connected patient UI uses Play and Help. The local fictional demo has a clinician/patient preview switch, with Medications/Assign/Results/Help for clinicians and Challenges/Help for patients. Demo role switching grants no connected permissions.

The approved welcome screen places a prominent Try demo gameplay card first, followed by patient and staff entry. Build 10 includes this change.

Medication selection supports tap and drag from package images, horizontal medication scrolling, tap to remove a tray tablet, and Clear all alongside Check my daily tray. Time compartments use morning/afternoon/evening/bedtime pictograms. Incorrect feedback is red, correct feedback green, and hints appear only after an error.

## Repository map

- `App/` contains SwiftUI, staff/patient stores, connected screens, local demo and bundled photos.
- `Sources/SamificationCore/` contains CSV parsing, domain models, scoring, evidence lifecycle and backend clients.
- `Tests/` contains Swift package XCTest coverage.
- `supabase/migrations/` contains staff access, clinical workflow, pairing and evidence SQL.
- `supabase/tests/` contains isolated PostgreSQL/PGlite verification scripts.
- `supabase/admin/` contains controlled bootstrap/reviewer/test scripts. Inspect assumptions before executing.
- `web/admin/` contains the separate administrator portal, CSP and tests. Public deployment was not verified.
- `Config/` contains the plist, base xcconfig and local example.
- `scripts/generate_project.py` generates the Xcode project. Keep project build settings and generator consistent.
- `docs/privacy.html` is the live GitHub Pages privacy/support page.
- `handover/prototypes/` contains the deployed HTML demo snapshot and navigation/welcome design comparisons. Inline fragments require a wrapper or their original conversation host.
- `handover/review-media/` contains original fictional app screenshots, header, public preview and reviewer walkthrough. These predate the new welcome card.
- `handover/samples/` contains fictional medication CSVs.
- `docs/APP_STORE_METADATA.md`, `APP_REVIEW.md`, `ASSESSMENT_EVIDENCE.md`, `BACKEND_DEPLOYMENT.md`, `AUTH_DESIGN.md`, `WORKSPACES.md` provide detailed checkpoints.

## Setup and verification

Open `Samification.xcodeproj`, scheme Samification. Bundle ID is `com.edmundliew.samification`, version 0.2.0, local build setting 10, Apple team `3T3328WVBE`. Full Xcode is required for iOS builds. The app targets iOS 17+ and iPhone/iPad.

Copy `Config/Local.xcconfig.example` to ignored `Config/Local.xcconfig`. Supply the project's publishable client key from the owner's Supabase dashboard and the existing team ID. The project URL is `https://vqexfcvzoryocjnzjozv.supabase.co`. The existing Mac has this local file. No service-role key is needed in the app. Signing and App Store Connect require the owner's authenticated Apple account.

```sh
sh scripts/verify.sh
DEVELOPER_DIR=/Applications/Xcode.app/Contents/Developer swift test
node --test web/admin/test.mjs
xcodebuild -project Samification.xcodeproj -scheme Samification \
  -destination 'generic/platform=iOS Simulator' CODE_SIGNING_ALLOWED=NO build
```

If restricted-shell macro execution or simulator services fail, distinguish environment failures from source failures. Full native Xcode compilation and archive upload succeeded for build 10 on 13 November. A shell archive also compiled with the compiler subprocess sandbox flag disabled only for that invocation. No such workaround is persisted in the project.

## Assessment evidence

Preserve three directly measurable results, with no unassessed competency domains or combined eligibility score.

- Dose accuracy uses exact whole-tablet quantities for expected medication/period administrations.
- Schedule accuracy measures expected medication/time placements. Extra placements are separately counted and prevent an exact match.
- Assistance and retries records first attempt, total submissions, retry count, first correct attempt, hint/reference requests and prior exposure.

Read `ASSESSMENT_EVIDENCE.md` for precise numerators, denominators and limitations. Server actions score an immutable assigned regimen. Preserve action order, UUID idempotency, canonical tray and locked completion. A retry is a subsequent accepted submission, not a tap. Clear all must preserve accepted history. Opening a reference is measurable; reading or understanding it is not. Food instructions and physical dexterity/actual medication taking are not scored. Rules identifier is `TRAY-0.1-PROPOSED`.

## App Review update - 28 November 2026

The owner signed in and withdrew the previous submission for editing. App Store Connect showed build 11 selected. The reviewer attachment was replaced with a ZIP containing all three illustrated role guides, START-HERE.txt and the existing walkthrough MP4. Review Notes now explain the one-device demo, two-device connected flow, temporary patient session limits, Supabase use and the separate administrator portal status. The public description was edited for clarity. Existing review credentials, contact fields, support link and manual release choice were preserved. Apple required-field validation passed and the updated 0.2.0 (11) submission returned **Waiting for Review**, with a **1 Item Submitted** confirmation. This does not resolve the source provenance of build 11 or certify the implementation gaps listed below. The review copy and confirmation are in `handover/app-review-2026-11-28/`.

## External state and release provenance

These are historical observations, not a live status check on the handover date.

- Supabase migrations 001–004 were manually activated via SQL Editor. Reconcile actual schema and migration history before deploying SQL. Retain RLS/RPC boundaries.
- A first administrator and a ward-scoped clinician test membership were provisioned for the owner. A separate reviewer identity has fictional ward access. Retrieve current credentials privately from the owner.
- Staff password sign-in, native reviewer workflow, pairing and connected evidence were previously tested. Email onboarding/password recovery and production SMTP still require a fresh audit.
- App Store Connect app ID is 6832386816. Build 9 was observed Waiting for Review on 14 November. The review login and walkthrough were supplied privately to Apple.
- Build 10 was archived and uploaded 13 November and assigned to Samification Internal. Its welcome-card source commit is `9d126ce2a8b881518231b18b714cac94a9190627`.
- Build 11 appeared later on 13 November and was assigned to the internal group by the last inspection. No corresponding local source/archive or documented feature changes were found. Verify provenance before selecting a release build.
- Privacy/support page is https://edmundliew.github.io/Samification/privacy.html. The App Store URL fields use #privacy and #support.
- The owner confirmed permission for the four supplied package photos on 13 November; Content Rights was saved. This does not establish product-image accuracy or a maintained catalogue.
- Earlier prototype hosting includes https://medjourney-review.edmundliewyonghock.chatgpt.site/ and https://219f0194.medjourney-demo.pages.dev/. Their current availability/content was not checked during handover.

GitHub Pages currently publishes main /docs. This handover is pushed on the development branch. Changes to its privacy file require an intentional merge into the Pages publishing branch.

## User guide

Open `handover/user-guide.html` in a browser for the role-specific app walkthrough. It includes Try demo, clinician setup, patient play, administrator access and troubleshooting. The source fragment is archived with the prototypes.

## Handover verification

On 28 November, `scripts/verify.sh` passed the core behavioral checks, SwiftUI syntax parsing and project plist validation. All five administrator portal tests passed. All 56 Swift package XCTest tests passed with no failures. The test invocation used `--disable-sandbox`, a temporary package cache and a temporary module cache to accommodate this execution environment. No live database mutation or new App Store upload was part of this handover.

## Priority gap audit

1. Account deletion initiation and backend fulfillment for staff and temporary patient identities. Ending a session/suspending staff does not delete the account.
2. In-app privacy link, actual retention/deletion procedures, Supabase logs/backups, App Privacy disclosure completeness and current review feedback.
3. Patient cold restart/session recovery. Temporary identity is currently memory-based and may require another pairing code after termination.
4. Authentication simplicity, registration approval, link/code handling, expiry, sign-out and role/session restoration.
5. CSV semantics, cancelled/duplicate orders, units/strength versus dose, unsupported directions, PRN and non-oral orders. Clinical confirmation must remain explicit.
6. Concurrent regimen changes, stale assignments, idempotency, offline/network retries, finishing/locking, ward isolation and pairing expiry.
7. Scoring discrepancy accounting, first-attempt preservation, assistance events, unsupported schedules and immutable version provenance.
8. Accessibility/Dynamic Type/VoiceOver, iPad layouts and actual tap/drag interaction on device.
9. Administrator portal live deployment and revocation/session behavior.
10. Production drug catalogue/image verification, currently bundled demo photos and generic fallbacks.
11. Build 11 provenance, signing/release reproducibility, current App Store state and updated screenshots.
12. Proposed navigation redesign. The owner requested alternatives and has not approved implementation of a new role flow.

## Suggested first message to Claude Code

Read CLAUDE.md and docs/HANDOVER.md. Take over development of Samification from this branch. Audit the app, backend migrations, security boundaries, assessment scoring, authentication, persistence, accessibility and release readiness against the documented requirements. Run the applicable checks. Report verified gaps with evidence and separate unverified risks. Preserve auditability and existing working behavior. Propose a prioritized implementation plan before major navigation or clinical scoring changes. Commit each completed release to this GitHub repository and document tests, build number and remaining gaps.
