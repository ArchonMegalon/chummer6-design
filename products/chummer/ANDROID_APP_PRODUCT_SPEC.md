# Android flagship application

Status: canonical Android product contract
Updated: 2026-12-14 — SR5 table actions, Career recovery and linked runners

## Decision

Chummer ships a dedicated `chummer-android` product head. It is a full native
client, not a renamed PWA and not an embedded live-session website.

The Android app uses .NET MAUI Shell and platform controls. It reuses
`Chummer.Presentation` presenters, the local engine, and ruleset hosts, but it
does not reference `Chummer.Blazor`, `BlazorWebView`, or a Play/Campaign
`WebView`. Native pages translate shared commands, navigation tabs, workspace
actions, and dialogs into Android controls. The coordinator and page contracts
also compile on plain `net10.0`, leaving a clean path to an iPhone shell without
forcing Android and iOS to share web markup.

The SR5 phone completion target is the playtime companion: the declared Career,
Before Run, Playtime, After Run and applicable Downtime wizards, with complete
Windows character/amend synchronization. Preserve the existing Priority Create
wizard and drafts; new full Creation parity is outside this milestone. A readable post-creation Sheet and History
support those flows, but a universal Full Editing screen and exhaustive legacy
control parity are not prerequisites for this bounded phone increment. The
broader explicitly requested Android parity goal remains separate and open until
its own exhaustive mutation and phone/tablet evidence requirements are met.
For the bounded wizard increment, legacy editability inventories remain
regression and discovery inputs; they do not replace its declared journey
acceptance.

The 2026-11-05 clarification assigns comprehensive creation,
advanced editing and amend authoring to Windows and shared Core. Android consumes the same complete character and frozen
rule environment, exposes every input needed by its approved wizards, and preserves
advanced desktop data through mobile edits and sync. Details outside those flows
may be read-only; a required wizard step cannot be deferred to Windows or hidden
to make the workflow appear complete. Stage entry/editability, completion and
whole-character finalization are distinct authoritative states.

Follow [Android wizard and desktop editing boundary](ANDROID_WIZARD_AND_DESKTOP_EDITING_BOUNDARY.md).
This is a product ownership contract, not evidence that either client is complete.

## Approved delivery scope and completion criteria

The first milestone is complete Android SR5 playtime wizards, native shareable
character-sheet PDF and working Windows-client amend sync. This supersedes full
SR5 authoring/catalog-parity wording. The later sequence remains SR5 Finish character
with AI, then SR6, then the Linux client. The 2026-10-30 amendment permits AI
implementation in parallel with the remaining SR5 work, with separate ownership
and serialized heavy builds. Keep the AI new-request action hidden until its
complete, legal, all-archetype results are verified and delivered. Once released,
Finish with AI is available only with a verified linked account and current
authorization for the character; enforce this in both UI and service entry points.
SR6 includes its own rules/content, creation, Career/play, persistence,
import/export, PDF sharing and applicable Origin integration. Shared Core owns
edition-specific authority; an SR5 pack or calculation is never implicitly SR6.
This amendment supersedes older SR6 deferrals. It preserves the wizard-led phone
scope and does not add Full Editing, tablet parity or full Windows product
completion to its release path. The requested Windows amend-sync workflow is
nevertheless required for the SR5 companion milestone.

Windows SR6 proceeds independently under its existing owner, including supported
creation, Career/play, persistence/import/export and applicable rules/amend
workflows with native Windows verification and edition isolation. Android's
release order does not defer that work behind SR5 or AI Finish.

The workspace `GOAL.md` and `.artifacts/career-sr6-pdf1805/SCOPE.md` record the
delivery stages. Their existing `completion-checklist.json` records implementation
and evidence separately. A design statement, source file, passing ordinary item,
or published partial increment does not close an entire requirement family.
Intermediate Play Internal releases continue with an honest supported scope;
the overall goal stays open until the declared Android and Linux work is delivered.

Completion is assessed against these requirements:

- **Wizard completeness and shared rule coverage:** identify the inputs, typed
  actions and unresolved cases needed by each approved wizard. Reuse applicable
  Core/Windows rule verification for the same rules and source; do not require a
  duplicate exhaustive Android catalog or desktop-control matrix. Android proves
  its complete user routes and meaningful platform-specific boundaries. Include
  installed-equipment maintenance/sale/upgrades,
  lifestyle payments, magic and resonance progression (including submersion and
  echoes), foci, spirits/sprites and martial progression where applicable. A
  missing required wizard operation keeps that workflow open. Advanced editing
  outside the wizard contract belongs to Windows, with lossless Android reading,
  preservation and sync. Explain unavailable
  actions in context, preserve imported unsupported data, and never substitute
  defaults for unknown rules. Catalog visibility or syntax acceptance alone does
  not prove a rule's mechanical effects.
- **Windows amend sync and portable rules (required):** follow [Rule environment and amend system](RULE_ENVIRONMENT_AND_AMEND_SYSTEM.md).
  Preserve supported Chummer5a XML and explicit compatibility diagnostics; sync
  verified source bytes, settings, order and base-data identity with each linked
  character. Import/restore and Android binding belong to the Android stages;
  Windows owns comprehensive desktop capture/authoring; Android must consume and
  preserve its synced environments. Demonstrate Windows amend attachment/change,
  Android sync and the actual amended calculation, a phone wizard mutation,
  save/reopen/restart/offline use and sync back with advanced data and original
  amends intact. Check missing/interrupted rules, revision conflicts and another
  character remaining pinned; standalone file import or a package label is not
  this acceptance. The later Linux stage implements the same
  contract and its own round trip. Bare
  legacy character files cannot supply missing external custom-data files.
- **Useful Finish Character results (later stage, not the SR5 playtime gate):** follow
  [Smart builds and Finish Character](SMART_BUILD_AND_FINISH_CHARACTER.md).
  Preserve the player's concept and locks; distinguish legal, complete and effective
  results using Core authority. Resolve the reported mystic adept power-selection
  gap and evaluate casting reliability against the chosen role. OODA repair must
  use concrete findings, preserve the best valid draft and stop honestly when choices
  or unsupported rules prevent a qualifying result. Source-only work does not prove
  generated build quality, application, persistence or delivery.
- **Data recovery:** preserve character identity, balances, history and bound
  rules across application updates, import, backup/restore and interrupted writes.
  Stage migration before adoption and preserve the last usable state on failure;
  diagnose an unsupported newer format without rewriting it. After process death
  or an uncertain commit, resolve the original operation before offering a retry,
  including after subsequent saves. Never automatically replay AI or purchases.
- **Account continuity and isolation:** Finish with AI requires a verified linked
  account and current owner authorization, as specified in the
  [linked-account contract](SMART_BUILD_AND_FINISH_CHARACTER.md#linked-account-requirement--2026-11-04).
  Offer **Link account** directly at its blocker and return from the browser to
  the same draft with its choices intact. Pending linking is not eligibility;
  successful linking does not start AI. Recheck account and character context
  after asynchronous work and before displaying or applying a proposal. Switching
  accounts must reject stale responses and dispatches while retaining uncertain
  operation records for authorized recovery without replay. Local character
  ownership and private rule assets remain protected. Manual creation, local
  suggestions, save and export do not require an account; expiry or offline
  operation must not erase them.
- **Cross-device consistency:** compare the same character revision and complete
  rule-environment identity before comparing computed values, previews or PDFs.
  Adopt character and rules atomically, retain a usable offline copy, and expose
  conflict choices without silently merging incompatible environments. Verify a
  second character remains on its pinned environment after an explicit update.
  PDF sharing exports the selected snapshot; it does not publish private packs
  or implicitly sync the character.
- **Usable native routes:** verify the changed flows for readable layout, large
  text, accessible controls, Back/cancel behavior and responsiveness. Save/reopen
  and a real process restart must preserve affected durable actions. PDF checks
  include actual rendered bytes, Unicode/long fields, a receiving app, cancel/retry
  and timely cleanup of temporary shares while preserving valid grants.
- **Delivery evidence:** distinguish source, focused managed tests, emulator,
  physical device and actual Play readback. The final Android-stage claim needs
  a physical ARM64 Play-installed check of its supported flows and update/data
  preservation. This is not a new prerequisite for each intermediate Internal
  upload. Reuse unchanged evidence only for the inputs and route it actually
  covers; neither a build nor an upload proves installation or usable behavior.
- **Linux completion:** locally package and verify installation/startup, updates
  preserving existing characters, creation, Career/play, account return, native
  file import/export and PDF output for the supported editions. Verify Android
  round-trip rules and character consistency, including offline reopen/restart.
  Linux follows completed Android delivery; Windows remains separately owned.

Use the existing 62 ledger identities and focused tests for these criteria. Older
full-family language is interpreted by the approved wizard/desktop boundary;
scope changes are recorded separately from actual implementation and test status.
Do not create a
new exhaustive test framework or make unrelated audits a delivery prerequisite.
An unresolved criterion stays explicit when a useful intermediate release ships.

## Phone-beta authority and claim tiers

`ANDROID_PHONE_BETA_SUPPORT_MATRIX.yaml` is the machine-readable authority for
the phone-beta scope, lifecycle navigation, feature-gate posture, minimum
journeys, and permitted claim language. This document explains the experience;
the matrix keeps release candidates from widening that experience by implication.

The three claim tiers are intentionally separate:

1. **Phone beta** proves the bounded capabilities declared for one exact physical
   ARM64 candidate. Tablet and Rook are not requirements.
2. **Phone feature-complete** proves every declared phone wizard and every
   mutation used by those wizards. It still makes no Full Editing or tablet
   claim.
3. **Android parity-complete / Chummer5 replacement** requires the exhaustive
   parity and human-acceptance gates, including a separately designed and proven
   tablet composition where the Android parity contract requires it.

Until exact candidate evidence satisfies a tier, public and in-app language uses
the narrower tier. A beta may list its exact supported edition, creation methods,
Career action families, formats, and journeys; it may not convert a bounded list
into “all Chummer5 features” or “replacement” wording.

## Phone information architecture

The native phone shell has five stable destinations over one selected-runner
context:

1. **Runners** is the library and document front door. It creates, imports,
   resumes, searches, renames, duplicates, archives, deletes/restores, and opens
   local or explicitly chosen linked runners. It shows lifecycle, dirty/saved,
   local/linked, conflict, missing-source, and recovery posture without making an
   account mandatory.
2. **Runner** is lifecycle-aware rather than permanently labelled Build.
   `Created=false` opens **Create**. `Created=true` opens **Sheet**, with adjacent
   **Actions** and **History** destinations inside the same runner context.
3. **Play** is the distraction-light local or session overlay. It appears in a
   beta only when the replayable event, rules, persistence, and recovery contract
   is proven; an absolute-value scratchpad does not qualify.
4. **Table** contains role-bound campaign and session work: roster/readiness,
   live-run state, settlement, and downtime. Chronicle Studio and generated-media
   tooling are secondary Table tools and cannot substitute for the run lifecycle.
5. **More** owns global Activity, files and exchange, rule environments and source
   packs, application settings, account and roaming posture, privacy,
   support/recovery, app version, and updates.

Runner submodes have distinct default jobs:

- **Create** is the source-driven creation journey and finalization review. It is
  a focused lifecycle surface, not a thin header above the unrestricted editor.
- **Sheet** is the normal landing surface for a created runner. It is readable and
  searchable, with identity, attributes, skills and pools, combat, equipment,
  magic/resonance where applicable, contacts, conditions, and source-aware
  explanations.
- **Actions** is the intent-oriented Career entry. It provides exact quotes,
  diffs, confirmation, and receipts for the action families the candidate proves.
- **History** combines a comprehensible runner timeline with direct access to
  receipts, pending/unknown outcomes, conflicts, scheduled work, settlements, and
  legal corrections without flattening their record types.

No selected runner opens Runners. An unfinished runner opens Create. A created
runner opens Sheet, not a continuation of “building.” Switching runner preserves
only navigation state that remains valid for the new stable runner identity.

## Platform workflow

- **Files** uses Android's Storage Access Framework. Chummer receives only the
  document grants a user chooses; broad storage permission is forbidden.
- **Share and print** render canonical output to a reviewable preview, then use
  Android Print Framework or the system share sheet.
- **Account** lives under More with explicit linked, pending, expired, offline,
  and unlinked posture. Linking uses authenticated browser approval plus signed
  installation-key proof and never makes offline local work dependent on Hub.
- **Updates** come from Google Play. The desktop updater is never invoked on
  Android. Play-managed installs use the native flexible update flow. A sideloaded
  build stays in Chummer and explains the Play-owned update posture without
  launching another app.

### Once-per-upgrade highlights

After an upgrade to a higher installed version code, show one compact native
sheet with the important changes since the previously acknowledged version as
short, localized bullet points. One acknowledgement returns to the existing
screen. The same notes remain accessible under Settings / What's new.

- Aggregate skipped shipped versions into one concise list; deduplicate repeated
  improvements instead of opening a sheet for each intermediate release.
- Bundle curated notes for offline use and bind them to the actual installed
  artifact/version and supported scope. Merged, planned, Core-only or disabled
  provider features are not shipped changes. Include no account, runner or book
  contents. This is product information, not a new release-authority service.
- Keep the acknowledged-version marker local to this installation, not in
  account roaming. Two devices update independently. Never lower the marker on
  downgrade; reinstalling the same version with retained data does not replay it.
- A first install establishes the current baseline without a historical dump.
  If an upgrade is known but its previous version is unavailable, show only the
  current release's highlights and label that scope honestly. If even the
  upgrade is unknown, establish a baseline rather than inventing prior history.
- Present only after a usable screen has restored, not over recovery, an error,
  a permission request, export or mutation confirmation. Do not change the
  selected runner, navigation or pending work to show release notes.
- Persist acknowledgement on explicit dismissal, not when display is merely
  scheduled. An interrupted unacknowledged sheet may return; acknowledged notes
  do not return on restart or account switch. Do not display an empty sheet.
  Advance the baseline without a popup only when the entire pending version
  range has no applicable notes; an empty intermediate release must not erase
  older unacknowledged highlights.

#### Minimal presentation and durable state

- Show at most five important bullets, a clear Continue action and an optional
  All changes link to Settings; do not add filler for a small update. Do not add
  a permanent home-screen panel, nested confirmation or new preference. Keep readable wrapping, screen-reader
  labels, large-font support and contrast in both themes. Use the app language;
  fall back to curated default-language text, never translation keys. Language
  changes alone do not trigger another automatic sheet.
- Keep the last observed installed version separate from the acknowledged
  high-water mark. Repeated launches while presentation is deferred must retain
  the pending range. Capture the displayed target version before presentation:
  acknowledging its sheet cannot acknowledge a newer update that arrived in the
  meantime. Persist only that captured target, monotonically and atomically.
  Navigation, process recreation and concurrent page appearance must not open
  duplicate sheets. If acknowledgement cannot be saved, allow Continue; retain
  the pending state for a later launch rather than claiming durable dismissal.
  Exclude this installation-local marker from account sync and device backup
  restoration onto another installation; no hardware tracking is needed.
- Curated bundled entries have stable change identities, numeric introduction
  version codes, localized text and applicable product/channel scope. Select
  only entries above the acknowledgement boundary and at or below the installed
  code. Deduplicate by identity, not translated wording; retain distinct fixes
  and important limitations. Do not infer ordering from preview-name strings.
  Settings can show the full bundled applicable history, without claiming that
  an unavailable older history has been recovered.
- Offline launch needs no Hub login, provider request or credit expenditure.
  Missing or malformed notes must not block runner restoration or dismiss
  pending highlights as though the user had read them. Treat unavailable notes
  differently from a valid empty applicable range. Release notes neither
  replace actionable migration/recovery messages nor acknowledge permission or
  data-loss confirmations on the user's behalf.

Focused acceptance covers normal/skipped upgrades, unchanged versions,
downgrades, missing/corrupt markers, first install, interrupted acknowledgement
and two installations. Also cover deferred display across multiple launches,
an empty intermediate release, acknowledgement of an older displayed target,
unavailable versus empty notes, failed acknowledgement persistence, duplicate
change identities and locale fallback. The native smoke checks readable bullets
at large font size in German and English, safe timing, dismissal and cold reopen.
Use focused checks for this feature, not another whole-app qualification matrix.
These are implementation requirements, not evidence that update highlights
already ship in an existing Internal build.

## Adaptive navigation

Phone and tablet are two deliberate native compositions over the same presenters,
mutation contracts, revision state, and recovery path.

### Phone composition

Phones use native bottom destinations for Runners, Runner, Play, Table, and More.
Dense desktop menus project into grouped list/detail pages plus search without
deleting supported user jobs. Deep navigation is acceptable inside the
context-gated Advanced Editor, but the normal Create, Sheet, Actions, and History
paths keep the current state and next safe action visible. Multiple desktop
windows become runner selections and navigation tasks so the same supported work
remains possible within Android lifecycle rules.

### Tablet composition

Tablets and expanded foldables use a purpose-designed large-screen shell rather
than a stretched phone page. Primary destinations use a navigation rail or
persistent destination pane. Editing workbenches keep the collection, selected
item, and field inspector visible together when width permits; supporting source,
validation, costs, limits, and conflict/recovery state remain adjacent instead of
being hidden behind repeated back navigation. Selection and unsaved edits survive
rotation, resize, and fold posture changes.

The tablet breakpoint is explicit and testable. At compact width the phone
composition is used. At expanded width the app must expose a materially different
master/detail or multi-pane visual tree with stable AutomationIds. A larger screen
capture of the phone stack does not count as tablet implementation or proof.

### Shared capability contract

The optional parity-complete tier requires both compositions to expose every
Chummer5-editable value through the same typed presenter operations and to verify
the same capability inventory. That exhaustive phone/tablet condition does not
apply to the current wizard-led phone completion scope. In every tier, native
routes use shared typed operations rather than raw character XML writes or web
content substitutes, and verify navigation-away, reopen, save/reload and process
restart for their declared durable mutations.

Navigation labels are short and stable. Explanatory detail is progressively
disclosed inside the selected workflow; landing screens prefer compact actions
and a single clear status over hero copy or repeated capability prose.

Back navigation follows this order: close transient sheet, leave editor detail,
return to workspace, then request app exit. Unsaved work always receives an
explicit save/discard/cancel decision.

## Runner document lifecycle

A runner workspace has a stable runner identity, a stable workspace identity,
its lifecycle state, active rule-environment fingerprints, content and saved
revisions, local or linked location, and the latest durable receipt. A file name,
display name, Hub identifier, or list position is never used as mutation identity.

The Runners surface owns the complete local document lifecycle:

- **Create** makes a new identity and an unfinished workspace. **Resume** reopens
  the same identity and preserves its valid Create or Career state.
- **Inspect/import** is review-first. It reports `safe`, `changed`,
  `needs_review`, or `blocked` before creating a workspace and identifies missing
  rule packs, unsupported fields, and any planned migration.
- **Rename** changes display metadata. **Save as** changes storage location.
  **Duplicate** creates a new runner and workspace identity with explicit
  provenance; these are not interchangeable operations.
- **Archive/restore** preserves identity and history. **Delete** previews local,
  linked, shared, export, recovery, and retention consequences and requires an
  explicit confirmation. A remote delete is never inferred from a local delete.
- **Compare, branch, stay local, or adopt newer** are explicit conflict choices.
  Adopting or branching records the source revisions and a durable receipt.
- **Export** creates a versioned exchange artifact. It does not silently move,
  relink, or mark the workspace saved.

Save, workspace checkpoint, export, sync, archive, and recovery snapshot are
separate commands and separate record types. Every destructive or identity-
changing operation exposes its consequence before confirmation and remains
recoverable where the retention contract permits.

## Shared catalog and chooser subsystem

Create, Sheet, Actions, and contextual Table workflows use one catalog contract
for qualities, skills, spells, powers, augmentations, weapons, armor, gear,
vehicles, contacts, lifestyle choices, Life Modules, and other rule-owned
entities. Each entry binds a stable typed identity and the active rule environment
rather than display text or list position.

The shared chooser provides search, facets, saved filters, virtualized result
sets, source and page, pack posture, cost and availability, prerequisites,
disabled reasons, comparison, and an offline cache with explicit stale or
missing-source state. Results are derived from the active edition, RuleProfile,
sourcebooks, custom data, and house-rule fingerprints. The same identity and
eligibility explanation must survive choose, configure, quote, confirm, receipt,
save, and reopen.

Selection produces only a typed draft or quote. It never mutates the runner,
defaults to the first visible row, accepts ambiguous display text, or bypasses a
disabled prerequisite. Unsupported families fail closed and remain absent from
generic catalogs, deep links, search, and suggestions.

### Editing a creation draft

A slider shows a proposed allocation until Core confirms it. Display saving
progress and enable continuation only after the current edit has a verified
result. A stale revision or mismatched preview stops autosave and offers a
visible route to reopen the same runner. Preserve the previous committed
draft. Leaving the page must never submit a refused or uncertain edit again.
After a runner or account change, discard old callbacks and start a fresh read.

## Playing an SR5 runner

Show the selected runner's saved Physical and Stun tracks as soon as the
local read completes. Opening Play with no equipment favorite must still
allow Perception. Load the equipment needed for a chosen action on demand.
When the player opens all actions, disable competing taps, show progress
where they tapped and show elapsed time after five seconds. A failed injury
read offers **Reload**. Finish or cancel the pending read before recovery,
then recheck the account, runner and active page.

| Player action | Required behavior |
|---|---|
| Before Run | Show retained equipment, contacts and applicable rigging setup. Explain a blocked RCC choice and return to the original gear review. |
| Roll dice | Offer a quick roll and pinned table actions. Explain the current Core pool, source, applicable specialization, wounds and amendments. If the pool cannot be established, explain why. |
| Record damage | Freeze the track and box count under review. Show the previous and proposed totals, lock the controls during save and keep progress visible across redraws. Match the result to the saved revision and receipt. |
| After Run | Review Karma, nuyen, reputation, contacts and corrections. Acknowledging a damage correction returns to the saved picker. Keep known results visible if refreshing the sheet fails. |
| Career and Downtime | Review the cost, affected items, prerequisites and resulting values before confirming advancement, training, treatment, lifestyle payments or calendar changes. Restore pending work after a restart. |

Generate the dice once. Optional animation displays those faces and respects
reduced motion. For SR5 a glitch requires more than half the dice to show one.
A critical glitch also requires zero hits. Showing the pool, rolling or
reopening the explanation cannot spend resources, perform a character action
or silently roll again. Recalculate from current sources after a runner,
equipment, condition or rules change.

Keep wounds and temporary modifiers distinct. Show only effects admitted by
the runner's retained rules and applicable campaign ruling. Preserve the
underlying tracks when a modifier changes. Keep an existing session readable
after a wording change by validating the original journal and recognizing
only known compatible representations. A changed rule source or invalid
digest still requires resolution.

### Career reviews with dependent choices

* A modular limb review identifies the connector, selected module and displaced
  equipment. Cancelling returns to the choice. Show the Core price, Essence
  effect and applicable Adapsin treatment for a cyberware purchase.
* For drone autosofts, spirits and sprites, name the affected entry, show the
  applicable inputs and keep the result visible while refreshing. Distinguish
  spirit binding from sprite registration.
* For initiation, show retained Arts and grade effects and let the player
  remove an unavailable discount before review. Resolve amended rules again
  when committing. Keep training and purchases distinct for active skills,
  skill groups, Knowledge and Language.
* Clear the previous runner's values, controls and preview immediately on an
  owner or runner change. Retain the original owner's pending operation for
  authorized lookup. A late callback cannot populate the new runner's page.

## Checking a saved change

**Check saved result** looks up the original operation without performing
it again. Explain this beside the action. Identify the runner and the change
under inspection. Use the original local operation ID, owner, workspace,
reviewed revision, command and source identity. Reauthorize the lookup in
the current session.

| What the app establishes | What the player can do |
|---|---|
| Saved, including a lost reply | Inspect the original receipt and the current runner. Refresh the view without buying, advancing or applying damage again. |
| Proven unapplied | Show that nothing changed. Close the intent using the supported recovery action and offer a fresh review. |
| Outcome still uncertain | Preserve the pending record across restarts. Explain what is being checked and offer read-only recovery. Keep conflicting actions unavailable. |
| Imported history, changed identity or conflicting evidence | Preserve the history and explain why it cannot confirm a local operation. Keep its operation key reserved. |

**Example.** A runner spends 6 Karma from a balance of 20. The reply is lost.
A later reward adds 4. Checking the earlier purchase shows the original
20 → 14 quote and today's balance of 18. Core must match the exact skill
advancement, retained rules and expense. Reject an inconsistent balance on
the immediate successor. A later unrelated save cannot create a second
expense, roll back a reward or erase a valid local receipt.

Apply the same distinction to a saved calendar week, a completed training
plan and a damage correction. Check recovery after process death, after
another save and after a second restart. Empty history lookups must leave
capacity available for the next real operation.

### Edition boundary

SR6 Career uses Core's natural limit and applicable limit modifiers for
permanent advancement. Show the quote, maximum and Karma change. Allow
cancellation and recover an uncertain confirmation by the original ID.
Keep augmentation contributions separate. SR6 Life Path chapters follow
[the integrated book route](ORIGIN_BOOK_STUDIO.md#one-story-per-creation-method).
These paths use SR6 data and do not inherit SR5 roll or advancement rules.

## Activity, receipts, and corrections

Runner/History is the runner-scoped activity source of truth. A global Activity
view under More aggregates across runners, tables, sync, import/export, and
support, but it links back to the owning stable identity and never merges unlike
record types.

The model distinguishes mutation receipts, expenses, settlements, scheduled
work, imports/exports, conflicts, sync attempts, pending or unknown outcomes,
corrections, and recovery events.

Every data-changing action records before/after revisions, exact typed targets,
rule-environment fingerprints, resource deltas, document/payload digests, actor
and device posture where applicable, timestamp, and outcome. An unknown outcome
is looked up by idempotency key before retry; it is never presented as a safe
failure. Committed history is append-only. A legal undo is a new compensating
transaction with its own quote, confirmation, revision, receipt, and link to the
corrected record, not deletion or rewriting of history.

Every surface that reports a committed, pending, unknown, or conflicted action
links to its receipt or Activity record. Corrections start only from that durable
record, so a toast, dialog, assistant response, or optimistic screen state can
never become the sole account of a data change.

## Feature-gating rules

- A missing required matrix capability blocks the phone-beta claim.
- An optional capability without exact candidate evidence is absent from primary
  navigation, search, deep links, generic command/catalog routes, and assistant
  suggestions. If shown, it inherits the same identity, persistence,
  accessibility, offline, and recovery bar as required work.
- A generic **All actions** surface, read-only projection, source-string test, or
  screenshot never promotes a capability. The UI may expose only typed operations
  supported by the exact bound rule and persistence authority.
- Situation-specific runner types and conversions remain hidden until their
  prerequisites, legal transitions, and durable mutation authority are proven.
- Local creation, editing, save, import, and export are never gated by account,
  premium status, provider availability, or marketing configuration.
- Rook, Tough Tongue, live avatars, speech, and lip sync are explicitly
  postponed, do not block phone beta, and have no beta launch point. Ordinary
  deterministic contextual help may exist without being branded as Rook.
- Tablet is separately postponed for phone beta. Its eventual visibility and
  parity claims require the purpose-designed tablet contract and evidence rather
  than inheriting phone proof.

## Offline and data safety

Character mutations use the local runtime and its existing revision/conflict
semantics. Play marks and notes are stored per runner/group on the device.
Campaign membership and GM group operations require a linked account and a live
server response; the UI does not pretend they work offline. A remote runner is
imported only after the user chooses it. Secrets use Android Keystore-backed
secure storage. Backups exclude grants, tokens, diagnostics, and transient
exports.

### Returning from linking and syncing

Follow [Return from the browser](ACCOUNT_AWARE_INSTALL_AND_SUPPORT_LINKING.md#return-from-the-browser)
on the visible account card. Keep an offline runner playable during a failed
transfer. If a previous upload is confirmed after more local edits, settle
only that upload using its exact receipt, local identity, remote revision and
server token. Tell the player the newer work is still on this device. The
next explicit **Sync** sends those changes. An uncertain reply never triggers
a second upload on its own.

## Platform adaptations

The parity reference is `ANDROID_WINDOWS_FEATURE_PARITY.yaml`. For capabilities
included in the declared phone scope, adapt desktop interactions to native
Android behavior without dropping their required semantics. In particular:

- `new_window`, `close_window`, and `close_all` map to document/task tabs.
- `print_setup`, `print_character`, and `print_multiple` map to PDF preview plus
  Android Print Framework.
- `open_*`, `save_*`, import, and export use persistable document grants.
- `update` opens Play-owned update posture.
- crash recovery writes a redacted local envelope and offers an explicit Hub
  submission; raw diagnostics never bypass Hub into Fleet.
- public help, community, and account links use verified `https://chummer.run`
  app links with an external-browser fallback.

## Historical release and parity posture

The preview.7 evidence below is historical. Current implementation and delivery
status belongs to the workspace requirement ledger and exact candidate release
record; it is not inferred from this design document.

Read the current version from Android's maintained release authority and actual
Play readback, not a version number copied into Design. Build, merge, signing,
Internal availability, physical installation and feature completion are separate
claims. The following retained observation is historical, not current status.

### Historical Preview 7 observation (2026-08-14)

As of 2026-08-14, Play accepted and processed
`chummer-android-0.1.0-preview.7-upload.aab`, version code `7`, targeting Android
API 36. The Internal testing track reports `0.1.0-preview.7` as available to
internal testers. The exact AAB SHA-256 is
`34b6b206b422e439e19e675e9f6ec849ed6b3c64b7db66852fdf3463ee4b509f`.
The activated upload certificate exactly matched the approved artifact.

At that observation, saved Play setup and listing changes were in review, not
store approval. The tester join page proved listing access, but no real-device
Play installation was recorded in that packet. It neither proves nor disproves
physical installation of later releases.

The released preview.7 is also not evidence for the newer exhaustive editing and
second-tablet-UI requirement. Attribute and origin-dossier phone editors were an
incomplete post-release slice pending emulator proof at that time. Do not reuse
that historical observation as current coverage. The fail-closed status lives in
`ANDROID_WINDOWS_FEATURE_PARITY.yaml`. The row-level inventory is generated from
all Chummer5 `Chummer/Forms` and `Chummer/Controls` C# UI sources, plus the
bundled Hub-client, Translator, crash-reporter, and data-viewer UI sources, by
`chummer-android/scripts/materialize_chummer5_editability_inventory.py`. It is
published as
`chummer-android/docs/ANDROID_CHUMMER5_EDITABILITY_INVENTORY.generated.json`.
Ambiguous event-wired controls remain `review_required`; they are not silently
classified as non-mutating. Older phone/tablet screenshots and broad destination
journeys do not close those rows.

The processed preview artifact above predates this phone-beta contract and does
not prove it. Current beta readiness must be read from exact candidate evidence
against `ANDROID_PHONE_BETA_SUPPORT_MATRIX.yaml`; design status, a Play listing,
or an x86_64 hosted journey is not physical ARM64 phone proof.

## Complete Creation, Career and Origin acceptance

The current SR5 companion milestone follows the playtime boundary above. Retain
these targets for the offered creation/Origin workflows and their later complete
claims; new full Creation parity and AI Finish do not become SR5 playtime gates.
Preserve existing Creation routes, drafts and safety through scoped changes.

Keep these completion targets open until demonstrated on an identified current
candidate. They do not require rerunning the full workflow for every unrelated
Internal change; each increment retains the risk-based local delivery policy.

1. Each advertised complete SR5 creation method reaches Career with the same
   runner identity, exact values, budgets and grants, and one durable
   finalization. Cover manual and assistant completion. Minimal Priority success
   is not proof of all methods or all Career action families.
2. Confirmations lead to the next valid wizard step. Recoverable read failures offer a
   same-page reload. Check uncertain writes before offering another
   action. Show the current phase of long operations. Estimate the time left
   only when the app has measurements for that work.
3. Measure a representative retained runner on a physical ARM64 Release build:
   cold launch to usable restoration, entry/re-entry, finalization to usable
   Career, and Origin read. Separate authentication/storage, provider and local
   rendering time. Preserve crash mitigations unless separately justified and
   tested; an overloaded emulator is not a physical performance result.
4. Keep one runner and book identity through successive Life Module decisions,
   multiple full provider chapters, automatic illustrations, explicit reading
   acknowledgement, rule effects, next choices, finalization and full EPUB/HTML
   export. Force-stop/reopen and recover an interrupted read without duplicate
   generation. Inspect actual values/budgets and accepted prose/images, not just
   screen navigation, summaries or fixtures.
5. Reconcile an uncertain provider operation using its existing authenticated
   request identity, or record it explicitly as unresolved/abandoned. Success of
   an independent book does not close the original incident. Never clear its
   fence or blindly repeat a paid generation to obtain a green result.
6. Record the current physical Play-managed install/update and changed routes.
   Separately observe a fresh eligible metadata-only diagnostic through the real
   outbox, receiver and operator path. Retry/restart retain deduplication and
   saved opt-outs; a seeded already-accepted report is not fresh delivery proof.

## Governed LTD opportunities

Chronicle Studio is the first Android-facing LTD lane. AIWriteBook is a
human-operated `pilot`, not an in-app automation dependency: Android prepares
and downloads a consented, spoiler-reviewed, redaction-reviewed source packet,
records upload and generation approvals, and imports a verified finished export.
The external provider never receives Chummer credentials and never owns campaign
or publication truth.

The next safe opportunities are status-only Teable projection for operator proof
debt, Emailit delivery after an explicit Chummer send approval, and public-safe
MarkupGo or PeekShot previews of already approved artifacts. None belongs in the
mobile hot path until its off-switch, quota, retention, fallback, and receipt
contract is live. Private runner files, raw campaign notes, rules truth, account
grants, and release authority remain forbidden provider inputs.

## Ownership

`chummer-android` owns only the Android host, adaptive navigation composition,
platform adapters, package recipe, device tests, and Play delivery evidence. It
does not own mechanics, cross-repo DTOs, live-session semantics, hosted identity,
release-channel truth, support-case truth, or shared design primitives.

## Release bar

The bounded **phone beta** bar is the required capability and journey set in
`ANDROID_PHONE_BETA_SUPPORT_MATRIX.yaml`, plus every optional capability visible
in that exact candidate. It requires exact app and dependency heads, artifact and
signing digests, declared edition/method/locale scope, and a physical ARM64
Play-managed install with persistence and new-process receipts. Tablet and Rook
are explicitly outside this tier and do not block it.

The broader explicitly requested parity goal remains open, but is not a
prerequisite for each Internal increment. The Android app is not called
parity-complete until automation proves every
visible Windows command and startup surface has a mapped Android behavior, the
release AAB targets the supported API level, contains no broad-storage or
cleartext-network permission, and passes clean-install, upgrade, offline,
rotation, process-death, deep-link, import/export, print/share, account-link,
sync-conflict, in-app live-session, group-invite, runner-selection, and
runner-ticket journeys on phone and tablet profiles.

That separate parity claim also requires a deterministic inventory of every Chummer5
control that mutates runner or application data. Every inventory row must map to
a shared durable mutation operation, a phone route, a purpose-designed tablet
surface, and passing API-36 phone and tablet E2E receipts that prove edit,
navigation-away, reopen, save/reload, and process-restart persistence. Quick-add,
read-only projection, source-string assertions, or a stretched phone layout do
not satisfy that gate.

Play publication additionally requires a Chummer-scoped Play Console lane,
Play App Signing, a Chummer-specific upload key, privacy/data-safety answers
grounded in the built artifact, captures from the tested app, and an internal-test
install receipt before production widening.

Routine Internal delivery follows the owner-approved local Docker transaction
in `RELEASE_PIPELINE.md` and the matrix's `internalDeliveryPolicy`: affected
build/tests and route smoke, with save/reopen/process restart for persistence
changes. Source/safety merge checks are not compile or runtime evidence. The
seven-journey hosted aggregate and ordered Review-to-Main proof are not mandatory
for that local lane. Keyless build/verification, an isolated existing-key signer,
artifact/certificate checks and actual Play readback remain required. This does
not lower the separate phone-beta claim bar above or authorize an upload.

Optional extended API-36 runtime authority remains wizard-only: Creation
Prerequisite, Career Active Skill, Career Weapon Fire,
Before Run Edge, Playtime Short Burst, Downtime Calendar, and After Run Settlement
must pass from one APK and one dependency graph. The matrix binds the exact
seven-journey gate bytes and aggregate schema
`chummer.android.api36-sr5-wizard-e2e-aggregate/v2`. The Full Editing journey is
excluded from the matrix and aggregate; neither a passing nor a stale Full
Editing receipt can affect authorization. These hosted journeys do not replace
the separately required physical Play-managed install/update evidence.

Design is a first-class policy authority, not a runtime package. Local delivery
records the exact policy used alongside the candidate's source/artifact records.
Android independently verifies the policy; Design cannot approve itself. The
extended aggregate and historical P0/ordered Review-to-Main receipts carry
`policyAuthorities.design`: the exact Design repository, commit, tree, matrix
and validator paths and SHA-256 values, and schema identity. Historical review
and main runs must use the same Design authority; a manual/local run cannot
substitute for either event. Changed inputs cannot reuse stale qualification,
and a later checkout cannot repair provenance retroactively. A documentation-only
policy change does not require two new full runtime runs for local delivery.
Design validation alone is neither Android runtime proof nor signing or
publication permission.
