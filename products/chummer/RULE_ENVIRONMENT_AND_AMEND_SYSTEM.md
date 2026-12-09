# Rule environment and amend system

## Current delivery boundary — 2026-11-05

The Android SR5 milestone is a playtime companion: complete Before Run, Play,
After Run/Career and applicable Downtime wizards. Comprehensive creation, advanced
editing and amend authoring belong to Windows. **Sync of a Windows character with
its applied amends is required for this milestone**, including actual amended
wizard calculations and accepted Android changes returning to Windows. Carry the
complete character, supported original source bytes, enabled order, settings and
verified environment together; preserve advanced data the phone cannot edit.
This is a required outcome, not a claim that the current implementation passes it.

Use the existing Core and account-private transport contracts. Adopt complete
verified revisions atomically, retain the last usable offline state, and expose
missing-rule and conflict recovery without silently switching to stock rules.
Windows remains owned by the user-started Friday worker. Full Windows product
completion is separate; its actual amend-sync workflow cannot be deferred to Linux.

Windows SR6 creation, Career/play, persistence/import/export and applicable
rules/amend work also proceeds independently under that owner, with native
Windows verification and strict edition isolation. Android's staged release
order does not postpone it behind Android SR5 or AI Finish.

## Earlier design and source audit

Design decision updated 2026-10-24 at the user's request. Chummer5a syntax compatibility and per-character desktop/mobile rule portability are required product work. This document specifies the target; it does not establish that Android currently syncs and activates custom-data files. Chummer6 is the product name: SR5 legacy compatibility and SR6 rules support are separate concerns.

Source audit on that date found partial support: the retained Chummer5a parser and the active Core resolver both process amendments, with differences in ordering and admitted operations. `RetainedCharacterRuleSourceInputs` and `WorkspacePrivateRuleSourceClosure` already retain/transport original source bytes separately, but shared runtime store registration does not enable that retention path and Android workspace continuations do not carry its source assets. Retained capture rejects XPath/regex directives, while complete creation amendment assessment currently establishes absence of amendments rather than arbitrary amendment support. These source findings do not constitute a runtime sync test. Extend the existing carriers and `RulePackManifest`/`ResolvedRuntimeLock` contracts instead of introducing a duplicate subsystem.

## Purpose

Chummer needs a first-class rule-environment system, not ad hoc custom-data cargo.

This file defines the current-target product and contract posture for:

* source packs
* rules presets
* amend packages
* activation receipts
* portability and restore behavior

It preserves the useful shape of the Chummer5a amend system so the same package family can later be governed and promoted instead of re-invented.

## Product promise

Chummer must let a user, campaign, or group say:

* these are the source packs and optional rule packages that define what this build means
* this is the exact amend set that is active right now
* this is what changed when the package set changed
* this is why the current result is legal, blocked, or divergent under this environment
* this runner or campaign can be restored on another device without mystery package drift

World-linked mission and campaign-consequence seams must flow through explicit structures rather than hidden state mutation.

Rule environments are therefore required in the current product design. Implementation and cross-device verification must be tracked separately from this requirement.

## Canonical terms

### `RuleEnvironment`

The versioned environment reference that a runner, campaign, or workspace restores against.

It carries:

* base ruleset identity
* source pack refs
* preset refs
* amend package refs
* option toggles
* compatibility fingerprint
* activation receipt refs
* owner scope and approval posture

### `RulesPreset`

A named package selector that activates a known combination of source packs, option toggles, and optional amend packages.

Presets are not magical aliases.
They must resolve to explicit package refs and fingerprints.

### `AmendPackage`

A versioned, checksummed package that changes catalog or language truth in a bounded, inspectable way.

An amend package may:

* replace a whole target file
* merge catalog fragments into a canonical target
* express selector-targeted patch operations against canonical content

### `ActivationReceipt`

The user-facing record of:

* what package graph was requested
* what compiled successfully
* what changed in effective content
* what was blocked, missing, downgraded, or lossy
* the compatibility fingerprint used for compute and portability

### `WorldOffer`

An explicit world-linked availability package that can contribute job seeds, rewards, and constraint deltas.

`WorldOffer`s must be:

* campaign-consumable
* scoped by source authority and consent posture
* explainable through environment receipts

### `ThreatTag`

A deterministic tag that binds pressure, opposition, and environmental constraints to objective and legality impact.

`ThreatTag`s cannot be ambient flags. They are versioned and explainable under the active environment and campaign overlay.

### `ScenarioModifier`

An explicit scenario modifier entry activated through a rule environment for one packet, mission, or district slice.

Modifiers include:

* impact scope
* provenance for why they apply
* duration and invalidation rules
* legal/availability boundaries

### `CampaignOverlayPackage`

An explicit environment-linked overlay package used to augment campaign-facing narrative, mission, and consequence surfaces.

The overlay must:

* carry compatibility and approval references
* be explicit in activation receipts
* avoid mutating campaign continuity semantics

## Chummer5a continuity rule

Chummer6 must accept existing Chummer5a custom-data packages without requiring users to rewrite files that the declared compatibility profile supports. Preserve original UTF-8 XML bytes and relative filenames alongside the compiled representation. Prefer the existing shared Core resolver and retained Chummer5a semantics; the Android and desktop UIs must not implement separate amend engines.

That means the current target must support the equivalent of:

* full-file replacement for bounded catalogs
* deterministic fragment merge into canonical catalogs
* selector-targeted add, replace, append, and remove behavior
* optional regex replace where legacy compatibility truly requires it
* add-if-not-found behavior when the package explicitly asks for it
* manifest, priority, and checksum validation

Compatibility is defined against a pinned Chummer5a source/data version and executable comparison fixtures, not a promise to emulate every historical version. The import contract covers `custom_*_<catalog>.xml`, `override_*_<catalog>.xml` and `amend_*_<catalog>.xml` (including the simple prefix-plus-catalog names), the `<chummer>` structure, ID/name/`isidnode` matching, `xpathfilter`, `amendoperation`, `addifnotfound`, `regexpattern`, implicit operations and the selected settings/custom-directory order. Preserve the reference version's actual file traversal and override/custom/amend ordering by recording the resolved ordered input list; do not substitute host filesystem enumeration or a new priority sort.

Support the legacy operations `replace`, `addnode`, `remove`, `recurse`, `append` and `regexreplace` through a versioned importer. Normalization must preserve their semantics, including missing-target, multiple-target, repeated-node and default-operation behavior. In particular, do not equate `addnode` with add-if-absent: the inspected upstream `XmlManager` implementation appends it to matched parents. Its implicit recursion and regex fallback behavior must also be tested against code rather than inferred from abbreviated documentation.

Reference: [Chummer5a Custom Data Files](https://github.com/chummer5a/chummer5a/wiki/Custom-Data-Files) and [XmlManager source](https://github.com/chummer5a/chummer5a/blob/master/Chummer/Backend/Static/Managers/XmlManager.cs). Source blob inspected on 2026-10-24: `faa72872f2b612ab50b7c4ebae2f5f326ea02d26`. A shipped compatibility profile must pin its own exact reference commit/blob and data baseline; the moving branch link is not a runtime version selector.

Every import produces an `ActivationReceipt` classifying syntax, selector resolution, effective catalog output and rule-effect support independently. A file that parses but changes an unsupported improvement or formula is not fully compatible. Unsupported input is retained with a precise file/operation diagnostic. Never silently drop it or call a lossy conversion equivalent. A user may explicitly create a separate converted environment after reviewing its losses; the original character/environment remains recoverable. Successful lossless imports should not require a confirmation for every XML operation.

When the original same-phase filesystem order was never recorded and multiple files can interact, report that ambiguity and preview an explicitly selected order. Do not infer historical equivalence from today's alphabetical traversal. Resolve dependency and incompatibility constraints without silently reordering an existing character's packages.

## Canonical package modes

### `replace-file`

The package replaces a whole canonical target file.

Use this when:

* the source really is a full alternative catalog
* partial merge would be less trustworthy than replacement
* the replacement can be fingerprinted and explained clearly

### `merge-catalog`

The package contributes fragments into a known target catalog using deterministic precedence and canonical selectors.

Use this when:

* the package changes a subset of entries
* the user needs explainable diffs instead of opaque whole-file swaps
* later governed promotion should be able to reason about impact cleanly

### `legacy-amend-import`

The package started as Chummer5a-style custom data and is compiled into the canonical vNext amend graph under a pinned compatibility profile, preserving its original source files.

This mode is required so legacy amend packs can become a migration and oracle lane instead of dead compatibility cargo.

## Canonical amend graph

`chummer6-core` must compile every active rule environment into one deterministic amend graph before rules compute begins.

The graph must normalize package inputs into:

* target catalog
* stable selector set
* operation kind
* payload
* add-if-not-found posture
* priority order
* source package provenance
* world offer refs
* threat tag refs
* scenario modifier refs
* campaign overlay refs

Supported normalized operation kinds are:

* `add`
* `replace`
* `append`
* `remove`
* `regex_replace`

`recurse` is an implementation detail of legacy import, not a user-facing product term.

The engine must not compute against implicit filesystem precedence or ambient local files.

## Selector rule

Selectors must prefer stable ids and canonical named seams over freeform positional targeting.

Allowed selector ingredients:

* stable id
* canonical name
* bounded path within a known catalog schema
* explicit filter clauses when legacy compatibility requires them

Unbounded selector magic is forbidden as a product contract.
If a legacy amend pack depends on brittle targeting, the activation receipt must say so.

## Ownership split

### `chummer6-core`

Owns:

* amend package compilation
* package graph resolution
* checksum and manifest validation
* compatibility fingerprints
* activation receipts
* explainable impact summaries
* world offer and campaign overlay extension graph normalization
* legacy amend-pack import and loss classification

### `chummer6-ui`

Owns:

* rule-environment selection and inspection surfaces
* preset picker and active-environment badges
* amend-package preview and diff UX
* activation, rollback, and mismatch recovery UX
* explicit warnings when a runner or campaign needs packages that are not active locally

### `chummer6-hub`

Owns:

* person, campaign, and group rule-environment refs
* governed sharing and restore orchestration
* portability-safe activation and mismatch messaging

### `chummer6-hub-registry`

Owns immutable package and compatibility metadata when amend packages or governed rule packs are published.

### `chummer6-design`

Owns the current-target product promise, vocabulary, exit criteria, and future reuse discipline.

## Current-target UX shape

The flagship product needs one obvious rule-environment surface.

Required regions:

* `Environment`
  * active ruleset
  * source packs
  * presets
  * amend packages
  * compatibility fingerprint
* `Preview`
  * before/after package diff summary
  * impacted catalogs and entry counts
  * blocked or conflicting operations
  * missing-package and downgrade warnings
* `Explain`
  * package provenance
  * why this selector matched
  * why a package changed this outcome
* `Restore`
  * what this runner or campaign expects
  * what this device has
  * the next safe action

The product must not scatter these answers across hidden settings panels, startup flags, and operator folklore.

## Build and explain rule

Build, inspect, compare, explain, import, and restore flows must all expose the same active rule-environment truth.

That means:

* Build Lab previews use the compiled amend graph, not UI-local guesses
* explain receipts cite the active environment fingerprint
* imports classify missing or lossy amend-package carryover explicitly
* restore and cross-device flows say when a package mismatch would change compute

## Portability and restore rule

Runner and campaign portability must preserve:

* active rule-environment refs
* package fingerprints
* amend package refs
* activation receipt refs
* compatibility posture for the destination surface

The user must never have to guess whether a runner loaded under the same effective package graph.

## Character-bound environment and sync contract

Applying custom rules to a character on a linked Chummer6 desktop must carry those exact rules to that character on Android. Selecting a package globally makes it available; it does not silently change every saved character. Environment selection is part of a character revision and uses the existing workspace revision/concurrency mechanism.

The immutable `RuleEnvironment` manifest includes:

* manifest schema, edition, base rules/data release and content digests;
* compiler/evaluator compatibility profile and required capabilities;
* effective character settings and enabled books, with their digests;
* ordered enabled `AmendPackage` identities, versions, dependencies and file digests, including all files needed to reproduce resolution;
* effective catalog/output digests and the resulting environment fingerprint;
* the compatibility/activation receipt reference.

Use stable, portable relative names. Desktop absolute paths and directory display names are provenance or UI labels, never package identity or authority. Preserve source XML and selection order so they can be inspected and re-exported. Base packages may be referenced from a verified installed distribution rather than copied for every character. Required custom bytes must be retained or explicitly unresolved; a fingerprint alone cannot reconstruct them. A canonical manifest encoding defines the fingerprint, including ordering and dependency closure. Keep account authorization separate from content identity; knowing a digest grants no read access.

Bind the environment fingerprint to character save, derived projections, PDF/export, preview and mutation commit. Recheck it under the common workspace write lease together with character revision and source authority. A quote made before an environment change is stale. Original-operation receipt lookup must still recover an earlier committed mutation without requiring the newly selected catalogs or resubmitting it. Changes to a shared mutable resolver must not let one character's environment leak into another's compute or cache.

### Transfer and activation

1. On an intentional desktop save/apply, capture the selected files and settings into an immutable bundle, compile/validate it and preview meaningful effects. Persist the character revision and environment binding atomically. A watched folder change may offer an update; it does not mutate an already pinned environment.
2. Upload missing content and the manifest through the character owner's authenticated sync route. Reuse existing rule-source capture and portability carriers where they satisfy this contract. Do not upload an entire custom-data directory indiscriminately, credentials, unrelated files or desktop paths. Publish the character revision as ready only after its complete authorized dependency set is durably available; an incomplete transfer remains pending.
3. Android fetches the manifest and missing blobs into staging, checks lengths/digests and compatibility, compiles through the same Core authority and compares effective results. Advertise and check capabilities explicitly; an older app must not interpret a new compiler format optimistically.
4. Activate the character revision, complete environment and activation receipt in one local transaction. A crash or interrupted transfer leaves the last complete revision usable. No partial bundle becomes a resolver input. Retry transfer by content identity without replaying character mutations.
5. Cache verified content by digest and pin the dependency closure for saved/offline characters, unresolved mutations and retained recovery revisions. Reference-count shared packages; bound and expire staging/unreferenced cache. Do not evict the only required offline copy to meet an arbitrary cache age. Missing local sources must produce a restore action, not a silent stock-rule fallback.

If a device lacks required bytes or capabilities, keep a clearly labelled last verified sheet readable where available. Prevent affected recalculation and rules mutations until restored; if effect dependencies cannot be proven, block all rule mutations for that character. Show **Download rules**, **Import missing files** or **Update app** as applicable. Do not represent stale displayed values as current verified results.

### Updates, conflicts and rollback

Changing a pack creates a new immutable version and fingerprint. Show which characters would change and an effect summary before explicit per-character adoption. An acknowledged environment revision may sync normally to another device that has no divergent edits; do not demand duplicate approval there. Concurrent character edits or differing environments require the existing conflict workflow. Never merge ordered XML operations or choose an environment using last-write-wins alone. Preserve both branches and allow keep, fork or explicitly reviewed rebase; validate any rebase through Core.

Retain prior package versions needed by history/recovery. Restoring an earlier environment is a new reviewed character revision with fresh legality checks, not deletion or replay of already committed Career expenses. Campaign package changes are proposals until accepted for a character under its authority.

### Chummer5a import and export boundary

Unmodified Chummer5a is not assumed to sync to Chummer6. Its import flow selects the character, corresponding settings and enabled custom-data directories or a supported export archive, then captures the required files and actual order. A bare `.chum5` file may refer to external data that it does not contain: ask for those exact missing sources, with no silent replacement. File contents and archive paths are untrusted; reject traversal, links escaping the selected root, external XML entities/network resolution, executable extensions and excessive expansion or selector/regex work. Report bounded incompatibility instead of running unsafe extensions.

The normal Chummer6 portable character bundle includes the manifest and permitted required source bytes. A legacy export preserves original compatible XML and settings, with a loss report for changes that cannot round-trip. Do not promise lossless reverse conversion of new canonical operations to every Chummer5a version. A character PDF contains rendered values and provenance appropriate to the sheet, not an implicit package upload or public distribution of rule files.

Account-private backup/sync and public package publication are separate actions. Scope downloads to the owning account or explicit campaign grant, retain package provenance/licensing metadata, and follow existing deletion/retention policy. Public Registry publication remains optional; private custom packs must not require a public listing. Hash-based deduplication must not reveal another account's private files. SR5 imports retain SR5 edition identity; an SR6 conversion needs separate rules mappings and validation.

Classify captured files before transfer: user-authored deltas, reproducible base-package references and other copied source assets are distinct cases. Where copying is not permitted, keep exact references and require an authorized local installation of matching bytes; do not upload the complete retained capture merely because private storage exists.

## Implementation sequence and acceptance

Windows-to-Android amend sync is part of the current SR5 playtime/PDF milestone. Unrelated verified intermediate Play increments may ship before it is complete. Full Windows product completion is not a phone release prerequisite, but the requested Windows-originating sync workflow must work before the companion milestone is complete. Friday remains separately owned and user-started; this contract does not authorize a local Windows worker. AI Finish, SR6 and Linux remain separate later delivery stages.

1. **Core/import during Android work:** qualify the existing resolver, retained source carrier and legacy importer against a pinned reference. Add missing manifest/order/profile/capability bindings and honest diagnostics. Reuse current storage and authority contracts rather than build a second rules engine.
2. **Android restore/sync:** connect the complete retained source bundle to workspace roaming, stage/verify/activate atomically and pin offline dependencies. Expose per-character environment status and actionable missing-source recovery. Verify SR5 first and edition-isolated SR6 later.
3. **Windows integration during this SR5 milestone:** coordinate with Friday on character-bound package selection/capture/update, complete environment transfer and receiving accepted Android changes. Verify a real Windows client amend attachment or change, account sync, a matching amended Android wizard calculation, save/reopen/process restart/offline use, and return sync. Existing Chummer5a import remains usable without modifying that external client; importing a file alone is not this Windows sync acceptance.
4. **Linux after Android:** implement its desktop selection/capture/update UX against the same qualified contracts and verify its own round trip. Linux work does not postpone Windows-to-Android acceptance.

Completion requires focused evidence for:

* an unchanged representative Chummer5a pack for every supported operation/default, matching pinned legacy effective output, including file order, multiple matches, missing targets and dependent packs;
* a real Windows-client-applied pack reaching only its selected Android character, with equal environment/effective-output fingerprints and a meaningful amended wizard calculation after save, reopen, process restart and offline use; an accepted phone mutation then returns to Windows with advanced fields, original amend bytes and order intact;
* two characters using different versions of the same pack without state/cache leakage;
* interrupted upload/download/activation preserving the previous complete character and preventing mixed revisions;
* missing files, unsupported effects, wrong hashes/edition/capabilities and revoked access producing honest recovery or blocked mutation rather than stock computation;
* concurrent desktop/mobile edits preserving both versions and stale quotes failing before any debit;
* original-operation recovery across an environment change, plus explicit package rollback with unchanged historical expenses;
* original-source and portable-bundle export/reimport preserving bytes, order and fingerprints, with explicit legacy export losses;
* account-isolation and bounded XML/archive/selector handling, using existing test harnesses.

An implementation checklist must distinguish existing parser/source-retention code, compiled tests, actual runtime sync and physical-device evidence. Passing XML fixtures alone cannot close the per-character sync requirement.

## Flagship-grade bar

The current target is not flagship grade until:

* the active ruleset, preset, and amend package set are always visible on build and explain surfaces
* package activation can be previewed before commit with clear diffs and conflict warnings
* restore, import, and portability flows expose missing or incompatible packages before wrong compute happens
* Chummer5a-style amend packs can either compile into the canonical amend graph or emit explicit lossy/blocking receipts
* the same amend package family can later be governed and promoted without inventing a second representation for Karma Forge

## Non-goals

* ambient folder magic as the primary product experience
* a second rules engine inside the UI
* irreversible package activation without receipt or rollback path
* future-only governance abstractions with no current user-facing value
