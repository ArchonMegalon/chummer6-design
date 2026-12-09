# Smart builds and Finish Character

Status: accepted work direction; target design, not a delivered capability claim
Updated: 2026-11-17

Read with [Finish my character](FINISH_MY_CHARACTER_ASSISTANT.md), which retains
the native flow, optional decision cards, campaign/GM authority, player goals,
AI/consultation preferences and recoverable capacity queue. This document extends
that contract with shared hosted planning, eligibility and role-quality checks;
neither document establishes implementation or release acceptance.

The [Android wizard boundary](ANDROID_WIZARD_AND_DESKTOP_EDITING_BOUNDARY.md)
defines the current SR5 playtime milestone. Windows SR6 creation, Career/play,
persistence/import/export and applicable rules/amend work proceeds independently
under the existing Windows owner, with native Windows verification and edition
isolation. Android's SR5 → complete AI Finish → SR6 → Linux release order does
not defer Windows SR6 or make full Windows completion an Android prerequisite.

## Shared hosted completion — user decision, 2026-11-17

Android and Windows use **one Finish Character service on chummer.run, through
the existing authorized 1min.ai route, for every completion domain**. This is
not a hosted skill allocator alongside independent client finishers. The server
owns candidate planning, coupled budget allocation, evaluation and repair. Core
owns legal operations, costs, limits and finalization against the character's
exact frozen rules environment, including applied amends. The clients collect
the brief and choices, show progress, review the result and apply/reconcile the
accepted operation. Provider credentials stay on the server.

| Completion domain | Shared planning responsibility |
| --- | --- |
| Attributes | Allocate for the role and its dependencies; distinguish natural, augmented and edition-specific limits through Core. |
| Skills, groups and specializations | Prioritize effective primary actions, supporting skills and coverage using actual Core costs and dice pools; do not flatten every skill to ratings 2–4 or let an unsuitable group consume the primary-skill budget. |
| Qualities | Propose coherent bundles with Core-quoted costs, trade-offs and required individual choices; retain authored selections and obtain explicit bundle consent. |
| Magic and Resonance | Plan applicable tradition/stream, spells, powers, preparations and other required selections together with attributes, skills and resource costs. |
| Contacts | Use the intended role, existing contacts and relevant Qualities to suggest useful connections; Core validates each choice. |
| Resources and equipment | Reserve essentials before optional purchases; cover applicable weapons, armor, tools, implants, vehicles, devices and loadouts without exceeding shared funds or other limits. |
| Lifestyles and remaining requirements | Resolve applicable lifestyle and creation inputs; include every required Core finalization check instead of a fixed client checklist. |

These are responsibility categories, not hardcoded lists of legal choices. The
supported edition, creation method, talent and frozen rule packages determine
which inputs apply. Missing support remains an explicit blocker. A legal starter
template alone is not evidence of a strong or finished build.

### One plan, with an explicit Quality decision before preview

1. Capture the authorized character revision, rules/content digest, existing
   choices and locks, role brief and spending reserves. Reuse the existing stable
   completion operation and provider-custody mechanisms.
2. Prepare complete candidate strategies on the server. Core evaluates each
   candidate in isolation, including cross-domain costs and required follow-up
   choices. Return useful progress states while planning and repairing; allow
   a longer bounded operation rather than silently degrading to weak allocations.
3. Before saving or presenting the final completion preview, show an editable
   Quality-bundle decision. Show retained, added and explicitly removed Qualities,
   individual required choices, benefits, drawbacks and the resulting budgets.
   Offer accept, edit, skip and cancel. Negative Qualities require separate opt-in.
   Existing Qualities remain unless removal was deliberately requested.
4. Submit the entire intended Quality selection to the same server operation,
   bound to its candidate revision and digest. Core revalidates it and the server
   adjusts dependent allocations within the original brief and locks. Editing or
   skipping a bundle does not automatically start another paid provider request.
   If a genuinely new generation is needed, expose that as a distinct decision.
5. Only then produce the complete preview, with every changed domain, exact
   budgets, role rationale and any blockers. Explicit apply uses the existing
   Core completion transaction and stable operation identity; clients cannot
   silently substitute their local proposal or partially apply domain writes.

Preparation and bundle review may persist server operation state, but must not
mutate the character or turn an unaccepted bundle into a saved final preview.
Cancellation leaves the character unchanged. Changes to owner, character,
revision or frozen rules invalidate the review before display and before apply.
An uncertain response is reconciled using the original operation under current
authorization, including after process restart; it is not blindly dispatched again.

Manual editors and clearly labelled local suggestions remain separate capabilities.
They must not be presented as successful hosted AI completion when the backend is
unavailable. Server-side deterministic seeds and Core repairs are useful parts of
the shared planner, not a second Android or Windows completion engine.

### Delivery and focused acceptance

The controller owns the shared backend/contract and Android integration. The
existing Friday session owns the Windows consumer after its current assignment;
do not replace an active task or start another Windows worker. Extend the existing
completion transport and operation store after tracing their actual runtime
binding, rather than inventing a disconnected endpoint or another rules engine.

Acceptance includes the reported fresh mage case, a mundane role and a hybrid,
with role-specific effectiveness checked separately from legality. Exercise the
same prepared operation on both clients: equivalent selected inputs must show the
same server plan, bundle decision and Core-calculated budgets. Test accept/edit/
skip/cancel, preservation of existing Qualities, stale context, rejected account
eligibility and lost-response recovery without duplicate generation or apply.
Verify at least one genuine applied-amend dependency across domains. Keep other
offered archetypes subject to the existing broader qualification requirements.

Status: required design and implementation scope. Android Internal build 337 does
not deliver this change; local experimental role-template changes are unqualified.

## Linked-account requirement — 2026-11-04

**Finish with AI is available only to users with a linked Chummer account.**
This applies to Android, Windows, Linux and any Build Lab or other surface that
invokes the same AI completion workflow. A local profile, pending link attempt,
remembered email or provider credential does not establish a linked account.
Use the existing verified account binding and current owner authorization.

Account linking is an additional eligibility condition, not permission to expose
unfinished functionality. Keep the new-request action hidden until the existing
completion, legality, archetype and native recovery requirements are qualified.
Once released, use these states:

| State | User experience |
| --- | --- |
| No linked account, or linking still pending | Offer **Link account** in the completion entry; no enabled **Finish with AI** action and no AI request. |
| Linked account with valid authorization for this character | Offer **Finish with AI** when the feature and the selected workflow are otherwise eligible. |
| Authorization expired, revoked or unverifiable | Explain that the user must sign in or reconnect before the affected AI operation; preserve the draft and any pending operation. |
| Account or active character changes during loading | Discard the old context's UI result; do not show its proposal or dispatch its mutation in the new context. |

The inline **Link account** action uses the existing browser flow and returns to
the same draft with its selections and locks intact. Successful linking only
refreshes availability. The player must explicitly start Finish with AI; linking,
reopening the app or reconnecting must never start or replay a request. Linking
does not automatically upload or transfer ownership of a local character.

Enforce the requirement in both client entry points and the existing service
authorization boundary. A hidden button is insufficient: deep links, commands,
delayed callbacks and direct service requests must obey the same rule. Reject an
unlinked or unauthorized new request before provider dispatch, credit use or
character mutation. Bind preparation and review to the linked account, current
owner context, character revision and rule environment; recheck after asynchronous
work before displaying private results and before applying the proposal.

Unlinking or switching accounts invalidates the old context's access; it does not
erase the draft or the durable record of an uncertain operation. Reconcile an
existing operation under fresh authorization for its original account and
character, using its original identity. Never reuse a stale authorization stamp,
automatically regenerate, or blindly repeat an uncertain apply. Existing recovery
remains available through the appropriate account-link/sign-in route without
exposing another account's results.

Manual creation, local **Preview suggestions**, deterministic rules checks,
editing, save, import and export remain usable without an account. This restriction
is specific to Finish with AI, including its AI-workflow fallback; it does not
add a subscription requirement or make ordinary local character work depend on a
provider. Existing consent and provider-eligibility checks still apply.

Acceptance must cover an unlinked user blocked in both UI and service entry,
pending/failed linking, successful link-and-return without automatic generation,
a valid linked user deliberately starting a request, expiry/revocation and
account/character changes during asynchronous work. Verify zero new provider calls
or mutations for rejected requests, same-account uncertain-outcome recovery after
restart without replay, and continued unlinked manual creation/save/reopen. Use
the existing focused tests; this design update is not evidence of implementation.

## Implementation timing amendment — 2026-10-30

The user explicitly requested starting Finish Character AI now with workers.
Implementation proceeds in parallel with remaining Android SR5 work, with
separate ownership and serialized heavy builds. This supersedes the earlier
implementation deferral below. Release order remains SR5, verified complete AI
Finish, SR6, then Linux. The AI new-request action remains hidden until the
completion, legality, role effectiveness and native recovery criteria below are
proved; starting implementation is not a delivery claim.

## Redesign decision — 2026-10-28

The delivery order is full Android SR5, then complete SR5 Finish character with
AI, then SR6, then Linux. The user originally requested design before the SR5
stage; the 2026-10-30 amendment now permits parallel implementation. The new AI request action stays
hidden until this feature is verified and delivered. This section tightens the
existing intent/authority/evaluation design; it is not an implementation claim.
Reuse qualified Core rules, transactions and recovery. Redesign the planner around
observable completion rather than discarding sound rules for a second engine.

### Completion contract before generation

Take an immutable snapshot of the current owner, character revision, creation
method, exact rule environment and build brief. Obtain the required creation
checks from the same authority used by manual creation and Career admission.
Do not hardcode seven steps or maintain a parallel planner-only checklist. Each
requirement records its dependencies, unresolved selections, authoritative
costs and available operations. Re-evaluate after each staged coupled change:
selecting a quality or tradition can introduce another required selection.

A candidate can be recommended as finished only when every required check passes,
no required choice is silently deferred, and the final Core creation review agrees.
A user-selected deferral remains a partial draft. If a locked choice, unsupported
rule or missing player decision prevents completion, name the actual blocker.
Distinguish proven contradiction from failure to find a solution within the search
budget. Neither should be disguised as a finished runner.

### Complete feasible candidates first, then improve them

1. Interpret the brief and locks. Existing choices are protected by default.
   Separate **Finish my choices** from **Improve this build**, which may alter
   only categories the player explicitly unlocks. Negative qualities require
   permission; remaining Karma does not authorize unwanted drawbacks.
2. Construct a complete feasible baseline using deterministic completion
   operations, source-resolved role kits and constraint propagation. Reserve
   resources for essential dependencies before discretionary purchases. A kit
   is a seed, not proof of legality or a universal build template. When the
   input cannot be completed, preserve it and return a specific choice/blocker.
3. Ask the model for a small set of distinct strategies and coupled changes.
   For example, change attributes, relevant skills and power choices together.
   Resolve catalog identities/options through Core and evaluate in isolated
   candidate drafts. Incomplete intermediate states are allowed inside a
   branch; only fully revalidated complete candidates enter the result set.
4. Keep a bounded, diverse set of candidates. Use deterministic repairs for
   known missing dependencies and reserve model calls for actual strategy
   decisions. Deduplicate candidates, backtrack when a local choice blocks
   completion, and stop stagnant branches. Cache only exact rules/brief/
   candidate/evaluator/scenario identities. Retain the best verified complete
   candidate and the original draft separately.
5. Present up to three meaningfully different completed builds with explicit
   strengths, weaknesses and costs. Fewer good options are preferable to
   invented diversity. Do not claim global optimality from a bounded search.

Hard constraints and soft preferences stay separate. Legality, locks, budgets and
required completeness gate candidates before quality ranking. Role policies then
compare concept fit, useful capability, resilience, complexity and resource use.
Do not collapse everything into a sum of item bonuses or allow a high damage score
to compensate for an illegal or incomplete build. Source-derived combinatorial
subproblems may use a constraint solver if measured search cost justifies it;
full nonlinear rule effects remain Core's authority. A solver integration is not
a prerequisite for the first usable planner.

### Independent mechanical evaluation

Use versioned role/scenario policies chosen before generation. For each offered
archetype, define ordinary tasks, essential dependencies and relevant weaknesses;
representative hybrids must cover both roles and shared budgets. Optional strong
optimization changes targets, not game rules. Never hardcode a Willpower minimum
for every mage or require casting evidence from a mundane runner.

For the reported mystic adept, the assessment includes the actual tradition's
drain pool, intended spell/skill routines, usable selected powers and Power Point
allocation, defense, ordinary equipment and fallback actions. Paid Power Points
with no powers fail completeness when adept capability is requested. A low drain
pool gets an explicit role-specific trade-off; a locked concept is not silently
rewritten. Other archetypes use their own projections and dependencies.

Measure expected outcomes and risks from supported mechanics. Separate ordinary
readiness from preparation, consumables, Edge or outside assistance. Unknown
calculations remain unknown, not zero-cost penalties or successful tests. The
model may critique theme and explain trade-offs; it cannot mark its own output
legal, complete or effective. Quality targets cannot be relaxed during repair
merely to produce a passing result.

Qualities and contacts are first-class decisions with opportunity costs. Preserve
preselected qualities, use authoritative remaining Karma and caps, select fitting
positive qualities only when beneficial, and show retained/proposed choices and
costs. Friends in High Places must affect proposals through its actual active
contact rules. Do not substitute a fixed connection rating or a generic contact
list for rule-derived eligibility and the player's concept. Leaving an allowed
reserve is valid; exhausting every resource is not the objective.

### One proposal, one review, recoverable application

The visible workflow is brief/locks, staged progress, candidate comparison,
complete change preview, Apply, then refreshed creation review. Show the phase and
actual requirements satisfied; do not invent percent-complete or estimated time.
Cancellation retains the draft and any valid proposal without applying changes.
Local **Preview suggestions** remains a limited gap-preview action. AI **Finish**
plans a whole completed candidate; both use the same rules and review semantics.

Preview every changed attribute, skill, power, spell, quality, contact and item,
including costs, reserves and effects on required checks. Bind the selected
proposal to owner, revision, brief and rules, then obtain fresh Core review before
application. The user applies the whole proposal through one recoverable logical
transaction. Existing internal steps may be journalled, but partial writes must
not masquerade as a successful finish. Preserve the original until adoption and
recover the original operation after an uncertain result; do not rerun generation
or apply automatically. Career entry remains a distinct reviewed user action.

### Build and evaluate in this order

Starting now alongside SR5, first prove a deterministic end-to-end completion path with
an explicit coverage table for all offered archetypes and creation methods. Then
add candidate search and role evaluation, then model proposals/explanations, then
validate the integrated native review/apply/recovery route and restore the button.
Core-verified deterministic seeds and repairs may support the hosted planner.
When its admitted AI route is unavailable, preserve manual creation and separately
labelled local suggestions; do not present a deterministic starter or canned
build as successful Finish with AI. Uncertain provider work must be reconciled
under its original operation before any new request.

Use the existing test framework and focused synthetic fixtures. Retain the prior
failures (two-of-seven completion, mystic adept powers/drain, qualities/contacts)
and add meaningful held-out briefs across offered archetypes, hybrids, partial
manual selections, tight budgets, locks and supported amend environments. Compare
identical briefs, rules, locks and work budgets against the deterministic baseline
and curated playable builds. Record completion/legality rate, role outcomes,
invalid proposals, user-choice blocks, time and cost separately. Curated builds
are useful baselines, not universal optima. Preserve a held-out set and review
poor results instead of tuning only the known mystic adept fixture. Show source,
managed, emulator, physical-device and provider evidence separately.

Before unhide, every declared supported role must have completion and useful-role
evidence, and integrated apply/save/reopen/process restart must preserve the exact
selected build and environment. Failure, interruption and changed-owner/revision
checks remain required. This extends the existing requirement rather than adding
a new test platform or reducing the supported archetype list to obtain a pass.

Architecture rationale: constraint programming separates feasibility from a
large candidate space ([Google OR-Tools](https://developers.google.com/optimization/cp));
small composable workflows and explicit stopping conditions keep agent execution
inspectable ([Anthropic](https://www.anthropic.com/research/building-effective-agents)).
The Core-led completion gate and role policies above are this project's design
judgment, not capabilities supplied by those sources or evidence of delivery.

## Product decision

Finish Character should produce a coherent, usable runner for the player's
chosen role. Passing creation legality or exhausting a budget is insufficient.
Build Lab supplies the same evaluation and comparison for deeper optimization.
Both extend the existing CompletionOoda and Core planners; neither creates a
second rules engine or relies on an AI model to grade its own answer.

The immediate regression is an SR5 mystic adept completion with weak casting
resilience and no adept powers. Do not repair this by imposing one Willpower
value, buying the maximum Power Points on every character, or installing one
favorite build template. Evaluate the character's intended activities and the
opportunity cost of the complete allocation.

This contract extends [Build Lab](BUILD_LAB_PRODUCT_MODEL.md),
[Build Ghost](BUILD_GHOST_MVP_001.md), and the
[character rule environment](RULE_ENVIRONMENT_AND_AMEND_SYSTEM.md).
SR5 is the first implementation. User clarification, 2026-10-24: this must work
across all currently offered, supported Finish Character archetypes. Mystic adept
is the immediate regression case; completion of that case does not close the
smart-build requirement. SR6 needs its own rules and evaluation profiles; the
existing Android-then-Linux delivery sequence remains intact.
A missing authored role pack for a supported character type is an implementation
gap, not a reason to exclude that type from the shared feature.

## Start with an explicit build brief

Use the current draft and its existing choices as defaults. Ask only when an
unresolved preference materially changes the result. The brief contains:

- Primary role, optional secondary role, and a short concept in the player's words.
- Creation method, budgets, edition, enabled sources, errata/settings, and exact
  compiled rule-environment fingerprint, including ordered amend packages.
- Hard locks, flexible choices, spending reserves, and permitted drawbacks.
  Existing metatype, tradition, identity and manually selected choices remain
  protected unless the player enables rebalancing for those choices.
- Table expectations: ordinary play, stronger optimization, or a specialist;
  restrictions on rare combinations, consumables, external assistance and prep.
- Optional party gaps and preferred play routine. This does not require uploading
  other players' characters or account data.

Two actions express scope clearly: **Finish my choices** fills allowed gaps;
**Improve this build** permits changes within explicitly unlocked categories.
If locked choices prevent the requested strength, explain which constraint matters
and offer its smallest useful relaxation. Never silently change the brief.

## Three independent assessments

| Assessment | Meaning | Authority |
| --- | --- | --- |
| Legal | Costs, limits, prerequisites and rule effects are valid in this exact environment. | Core validation and mutation preview |
| Complete | All mandatory creation and requested-role selections and usable equipment are present; explicit player deferral remains a partial draft. | Typed Core completion findings |
| Effective | The build meets the agreed role's performance and reliability targets under stated conditions. | Core projections plus versioned role/scenario policy |

Quality targets are recommendations, not invented Shadowrun rules. Their origin,
version and assumptions must be inspectable. A low stat is not itself an illegal
or universally bad choice. A missing or unsupported calculation is **unknown**,
never a zero penalty or a successful quality check. Insufficient coverage prevents
an unqualified "strong build" claim.

Select evaluation requirements by role and actual capabilities. Street samurai,
adepts, mages, faces, infiltrators, deckers, technomancers, riggers and hybrids
share the same search and review contracts, with appropriate scenario profiles.
Casting and adept-power requirements must not block a mundane runner. Likewise,
passing a casting check says nothing about a decker's Matrix capabilities or a
rigger's usable vehicle/drone setup. Record supported, unsupported and unassessed
dimensions per archetype; missing coverage cannot silently become a quality pass.
For hybrids, assess both requested roles and their shared resource costs instead
of inheriting only the primary role's label.

The initial role coverage below describes required evaluation, not calculations
already implemented. Each value must come from the selected Core rules; until
available, show the affected dimension as unassessed.

| Role family | Ordinary activities and essential dependencies to evaluate |
| --- | --- |
| Street samurai / combat specialist | Intended attacks, initiative, defense and survival; usable weapons, ammunition and permitted augmentations. |
| Adept | Actual power budget, selected powers and ratings, and their contribution to the chosen combat, social or infiltration routine. |
| Mage / shaman / mystic adept | Intended casting and drain, relevant skills and spells, sustain/setup costs; mystic adepts also need useful power allocation. |
| Face / infiltrator | Requested conversation, negotiation or entry method, perception and escape; appropriate contacts, tools and identity support. |
| Decker | Actual hacking and Matrix perception/defense actions, access mode, and a usable deck/program setup; ordinary physical safety. |
| Technomancer | Applicable Matrix actions, Resonance/fading and chosen complex forms; sprite assistance must remain a separate condition when needed. |
| Rigger | Chosen manual, remote or jumped-in routines, sensor/vehicle/drone control, required hardware/software and a viable equipment budget. |
| Hybrid | Both requested roles, shared resources, conflicts and the cost of switching between their ordinary activities. |

For a mystic adept, report actual paid and available Power Points, selected powers
and ratings, unallocated points, tradition-specific drain pools, intended spells,
relevant skills and ordinary equipment. Missing powers must appear as an unresolved
completion finding when adept capability is part of the brief. A player may choose
to defer them, but the result remains visibly deferred rather than silently finished.

Assess low Willpower through the actual casting and survival consequences. A locked
low-Willpower concept can remain valid while failing a frequent-casting target.
Offer a different allocation or a narrower role with its explicit trade-off.
Purchased Power Points without useful power selections do not satisfy completeness.

## Search for coherent combinations

1. **Seed several strategies.** Use the current draft, authored role kits, and
   source-tagged community ideas. Seeds propose choices; they confer no legality.
   Distinct starts avoid converging immediately on the same familiar template.
2. **Generate coupled changes.** Vary allowed attribute allocation, skills,
   specializations, powers, spells, qualities and equipment together. Where the
   creation method and locks permit, compare priority/metatype allocations too.
   A cheap power that enables a useful routine may outperform a maximized rating.
3. **Preview through Core.** Resolve actual catalog IDs and selected options;
   apply candidates only to isolated draft previews. Charge every resource once,
   include prerequisite costs, enforce caps, and reject forbidden sources/effects.
4. **Evaluate the complete result.** Measure useful outcomes and lost alternatives,
   not the sum of unrelated bonuses. Detect redundant effects, unused skills,
   missing supporting gear, incompatible action sequences and excessive fragility.
5. **Keep a small diverse frontier.** Retain candidates that improve at least one
   relevant outcome without being worse in all others. Prefer reliability and
   concept fit before marginal peak gains; do not hide every trade-off inside one
   opaque score. Present fewer options if only one meaningfully distinct option exists.

Use bounded local/beam search over Core-supported mutations, with seeded randomness
only for reproducible exploration. Search width and evaluation budget are measured
implementation settings, not a new public API guarantee. Cache an evaluation only
under the exact candidate, rules, brief, evaluator version and scenario identity.
Always preserve the best previously verified candidate, including the input draft.

The model's useful jobs are interpreting intent, retrieving strategies, proposing
combinations and explaining verified deltas. Core owns arithmetic, effects and
candidate evaluation. Hub schedules work and stores resumable state; Android,
Windows and later Linux render the same typed findings. Model prose cannot
override a failed gate.

## Evaluate actual play routines

Compare under three explicit conditions: ordinary readiness, self-contained prep,
and exceptional expenditure. Keep their results separate. A borrowed spirit,
unowned focus, permanently sustained buff or unlimited Edge must never masquerade
as the ordinary result. Account for setup actions, sustain penalties, consumables,
availability, duration and resource recovery where the active rules support them.

Role profiles select relevant scenarios rather than requiring every runner to excel
at everything. A combat mystic adept might need repeatable casting, a reliable
non-casting action, defense and initiative; a social mystic adept may prioritize
conversation, subtle magic and escape instead. Explain unsupported scenarios.

Use engine-supported dice pools, limits, success probabilities and damage/drain
distributions where available. Include adverse outcomes, not just mean hits.
For repeated actions, track the cumulative state and penalties rather than assuming
identical independent rolls. Never display a simulated success percentage when only
a pool comparison is implemented. Label projections and heuristics accordingly.

Test the ordinary routine with one major dependency removed. Show whether the runner
still functions when prep is unavailable, a focus is inactive, or the preferred
approach is unsuitable. Optional advancement comparisons may show useful milestones,
but future purchases cannot satisfy today's requested starting capability.

## OODA with a meaningful stopping condition

```mermaid
flowchart LR
  A[Observe pinned draft and brief] --> B[Orient from typed weaknesses]
  B --> C[Decide distinct coupled changes]
  C --> D[Act on isolated Core previews]
  D --> E[Evaluate legality, completeness and role quality]
  E -->|Specific repair available| B
  E -->|Good candidates or bounded stop| F[Compare and explain]
  F --> G[Player selects; fresh review and commit]
```

Each round receives precise findings such as an unmet casting-reliability target,
unallocated Power Points, a missing prerequisite, or an action routine that cannot
be executed. Include the affected catalog IDs, resource deltas and allowed repairs.
Repeated prose requesting "make it better" is not a repair strategy.

Accept only candidates that preserve hard constraints. Compare improvements using
the same unchanged brief and scenarios; never lower a threshold merely to finish.
Deduplicate equivalent candidates, track explored choices and stop a branch after
measured stagnation. Use deterministic repairs before another provider round when
the correction is already known. A fresh candidate gets a fresh authoritative review.

Capture capability targets before choosing equipment or powers, including when the
draft has none. Keep the original criterion separate from its canonical realization:
the selected source, option, item and ammunition assignment. Resolve that realization
through Core within the original budgets and allowed preparation. Repairs retain
the criterion and the chosen item's identity; missing or unsupported evidence stays
unmet or unknown. A candidate cannot supply a replacement, easier objective.

Runtime searches have bounded work, cancellation and resumable best-so-far state.
Return distinct outcomes: qualifying candidates, needs a player choice, no qualifying
candidate found within this search, unsupported evaluation, cancelled, or operation
outcome unknown. A bounded unsuccessful search is not proof of mathematical
infeasibility or optimality. Resume uncertain paid operations by their original
durable identity before attempting new work; never blindly replay them.

The development loop can continue improving the implementation and benchmarks
until they demonstrate useful builds. That does not mean an app request runs forever
or keeps spending credits without progress.

## Review, ownership and recovery

Extend existing completion contracts with typed brief, candidate assessment,
findings, coverage and round progress as needed; these are conceptual fields until
the actual contract change is reviewed. Preserve compatibility with existing clients.
Do not label older legality-only responses as quality-assessed.

Bind the whole proposal and its review to character owner, revision, creation state,
brief revision and rule-environment identity. Account, runner, source, amend or
setting changes invalidate stale proposals. Recheck before applying through the
existing preview/review/commit flow. Commit selected changes together with the
existing recovery guarantees, or leave the original draft intact.

Normal save/reopen and process restart retain the original targets and their
correspondence to saved items as historical information. Private preview identifiers
must be mapped to the actual saved identities through Core's reviewed transaction.
History and serialized assessments grant no execution or Apply authority: obtain
fresh private evidence for the current inputs before another review or commit.

Research happens independently of private character processing. Fetch public build
ideas without sending the user's character to forums or search engines. Treat web
text as untrusted data. Provider requests use the authorized account boundary and
only the minimum consented character context. Diagnostic metrics exclude private
character text and credentials.

## Phone experience

The default action remains short: confirm the inferred role and locks, then see
progress such as "comparing power allocations" or "checking casting reliability."
Cancellation keeps the draft. Expert controls are optional.

Show up to three meaningful choices with plain labels such as reliable caster,
balanced hybrid and stronger specialist when those distinctions actually exist.
Each card shows what it does well, its main weakness, essential conditions, resource
use, and the important changes from the current draft. Values link to Core's reasons.
Never invent impressive looking numbers or fake variety between near-identical builds.

Selecting a candidate opens the existing review, with pins still visible and
unsupported/deferred choices explicit. "Why this power?", "What if I keep Willpower?"
and "Can I do this without the focus?" evaluate bounded counterfactuals against the
same snapshot. They are not fresh ungrounded chat answers.

## Research intake and evidence

Public build discussions are useful for strategies and failure cases, not rule
authority. Store a small source card with URL, accessed date, claimed edition,
creation method, relevant assumptions, house rules/disputes, and the idea being used.
Confirm mechanical facts against the selected Core content and errata profile.
Do not ingest an entire copyrighted book or assume every online character is legal.

Research on 2026-10-24 supports two immediate design choices:

- Power Point cost must come from the chosen rules profile. The publisher's SR5
  errata changes the creation purchase cost to five Karma per full Power Point;
  copying older examples can produce the wrong budget.
  [Publisher errata, mirrored PDF](https://ex.shadowrun.fr/images/e-cat2700e_sr5-errata.pdf).
- Evaluate synergy and assumptions. An original gun-and-magic build discussion
  compares paid powers, casting attributes, equipment and skill choices; replies
  question redundant effects and mismatches between drawbacks and the intended role.
  This is community advice, not a certified optimal or universally legal build.
  [Original SR5 mystic adept discussion](https://www.reddit.com/r/Shadowrun/comments/zcge0n/theorycrafting_a_wizard_with_a_shotgun_mystic/).

Derive synthetic regression cases from these lessons instead of copying a whole
character or treating a popular post as a golden answer. Mixed-edition advice and
community house rules must not cross into the active rules profile silently.

## Delivery slices and acceptance

1. **Fix the reported completion gap.** Trace the existing Finish Character to Core
   magic planner path; include useful adept-power selections and honest Power Point
   accounting. Add typed incompleteness/quality feedback for the reported mystic
   adept case. A wording change or prompt-only request is insufficient.
2. **Make repair effective.** Pass authoritative findings into bounded OODA repair,
   preserve locks and the best candidate, and compare coherent alternative allocations.
   Start with supported SR5 mystic adept roles; expose missing evaluation coverage.
3. **Cover the offered archetypes through the same contract.** Deliver appropriate
   candidate generation, completeness and effectiveness checks for every currently
   offered supported SR5 Finish archetype. Keep a mapping to the actual archetype
   catalog so additions cannot silently escape acceptance. SR6-specific profiles
   follow during its stage; Linux reuses the same engine. Advanced timelines and
   broad strategy catalogs do not block intermediate repairs.

Use the existing focused test and integration infrastructure. The first acceptance
set must cover a caster, combat hybrid and social/stealth variant under fixed budgets;
the low-Willpower/no-powers regression; locked weak choices; intentionally deferred
powers; no extra drawbacks; restricted books/amends; insufficient budgets; and a
candidate relying on unavailable buffs. Legal variants need not share one stat vector.

Cross-archetype acceptance also needs a representative synthetic runner for every
offered supported SR5 archetype, plus focused hybrid and missing-essential-capability
cases. Verify that caster-only gates do not reject mundane builds, and that missing
Matrix, vehicle, social, combat or stealth evidence remains explicitly unassessed.
Run these through the existing focused tests and completion flow. The first mystic
adept increment may ship while other rows remain open; it must not be presented as
completion of the shared smart-build feature.

Compare the new result with the same draft and the existing completion baseline.
Check actual resource accounting, required selections, Core-backed role outcomes,
preserved choices and an honest explanation of remaining weakness. Include provider
failure, stale revision/account and save/reopen recovery in the affected existing
tests. A few synthetic live provider cases validate orchestration after local tests;
one lucky response does not prove reliable generation.

Record deterministic evaluation results, provider/model version where relevant,
bounded work used, before/after findings and actual apply/reopen outcomes. Keep
source completion, managed qualification, device behavior and published version
separate. This document alone closes no implementation or delivery requirement.
