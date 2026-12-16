# ORIGIN BOOK STUDIO

Some older uploaded files are no longer available, so this design is self-contained and does not depend on them.

## Product decision

Chummer should keep origin canon, mechanics snapshots, approvals, validation, and export control internal.

First Book ai is the default authoring provider for Origin Dossier, including
the story that grows during the SR5 Life Modules wizard. This supersedes the
older premium-only First Book ai / default Subscribr split for this surface.
Provider selection does not make provider prose rules authority or imply that
the integration is already live.

The default Origin authoring lane covers:

* the real full-story manuscript drafted from the approved origin packet
* chapter-by-chapter scene writing and revision passes for that book
* important-scene and chapter-summary extraction after the book is approved
* narration scripts
* dossier intros
* video-ready scene plans
* creator-facing and player-facing explainer drafts

Subscribr can remain an explicitly selected editorial/script alternative and
the Runbook Press authoring lane. It is not a prerequisite for the Origin book.

External providers may help with structure, prose, layout, export, covers, narration, or optional editorial packaging, but they must never own the runner's history.

```text
Runner dossier and origin canon truth
-> approved source packet
-> First Book ai chapter or manuscript draft
-> Chummer validation and review
-> retained, player-approved book edition
-> chapter and export review
-> EPUB, PDF, DOCX, Markdown, audiobook
```

Internal components:

```text
OriginSourcePacketBuilder
OriginBookStudio
OriginCanonGraph
OriginContinuityAuditor
OriginBookPacketValidator
OriginPublicationRenderer
OriginManuscriptLane
OriginPublicationProviderRouter
```

Fundamental rule:

```text
Chummer owns facts, legality, lineage, approvals, and exports.
First Book ai narrates approved Origin packets and produces the default book.
Subscribr may assist with explicitly selected editorial or script work.
The player decides what becomes personal canon.
The GM approves anything that affects campaign canon.
```

Do not ship this as one button that sends a giant prompt to a model and accepts whatever comes back. Long-form runner fiction still needs explicit memory, source packets, continuity checks, chapter review, and packet-to-export validation before anything becomes player or campaign canon.

## One story per creation method

| Runner | Where the player writes |
|---|---|
| SR5 Life Modules | Continue the book in the Life Modules wizard. Retain the same runner, book and chapter history through each decision. |
| SR6 Life Path | Review, save and reopen the player's chapters inside Life Path. Check the original owner, workspace, revision and chapter at confirmation. Missing module content must be identified before the affected step. |
| Other supported creation methods | Offer the standalone Origin Dossier from the current runner, with the reviewed ALICE inputs where available. |

On Windows, including Classic, and on Android phones and tablets, disable the
standalone **Origin Dossier** action for the first two methods. Tell the player
where to continue. Recheck the method and runner on delayed navigation and
before committing an open editor. Preserve access to existing approved books.
Saving the player's own chapter never starts a paid generation.

### Keep the approved inputs intact

The [group invitation](CAMPAIGN_AUTHORITY_AND_PERMISSIONS.md#runner-settings-for-each-invitation)
can supply a private starting brief. Show what the player is allowing into
their preview. Keep the GM's prompts and the player's own background distinct.
Opening or copying this preview grants no permission to send it to a provider.

For an approved ALICE project, persist the exact `GmConstraintIds` and
`GmRequirementsVerbatim` in the embedded packet in **both** `origin-canon.json`
and `origin-book-project.json`. Read the saved files back and compare the IDs
and original text with the reviewed inputs. Keep `gmAllowanceNotes` for display.
Never infer missing IDs from a translated summary or expand provider requests
just because these fields are stored locally.

### Group chronicles

Explain **New chronicle** beside the action in the existing Hub layout.
A GM can turn session notes into a recap, season chronicle or world guide.
Show who can read the finished copy before the GM shares it. Keep private
notes in GM-only work and check player-facing text for spoilers. Creating
a draft, approving external processing and making a finished copy available
to the group are separate decisions. Keep provider names, credits and
operator instructions out of the player guidance.

## SR5 Life Modules and the Origin book

The [Android and Windows scope](ANDROID_WIZARD_AND_DESKTOP_EDITING_BOUNDARY.md#one-character-complementary-clients)
supersedes the delivery order set on 21 September 2026. Windows SR6 proceeds
in parallel with Android SR5. The Android companion still needs to sync
characters amended on Windows.

SR5 Life Modules includes the Origin book within the creation wizard. Players
enter it through Life Modules. Keep it off the starter screen and out of the
list of separate New Runner actions. Full Editing, tablet parity, Rook and
optional media rewards remain outside the prerequisites for this flow.

The playable loop is: read to the decision → inspect Core's legal choices and
costs → explicitly choose → persist the rule decision once → append the next
story passage. Saved chapters remain readable after leaving the wizard or
restarting the app. Completing a stage must not delete the book checkpoint.

Core owns stage order, eligibility, effects, follow-up choices, remaining Karma
and finalization. Hub/EA own provider access, quota and resumable narrative jobs;
Android receives no provider credentials. First Book ai receives only approved
narrative facts and legal choice identifiers, not raw character files or
sourcebook text. A provider outage preserves the decision and existing chapters;
it may delay prose, never silently retry a character mutation.

Use the phone language for new stories (DE/EN/ES). Reading an existing edition
after a language change preserves its text and shows its recorded language.
Runner/player attribution is prominent; technical author metadata remains
`chummer.run`. Private reading or export never implies public sharing consent.

Completion requires all supported Life Modules stages and follow-ups, an honest
Core finalization into Career, save/reopen/process-restart of the affected route,
and a readable, downloadable book generated from the accepted decisions. A
Nationality-only draft or deterministic chapter reader is progress, not this
completion claim. Provider-generated output must be identified as such only
after an actual successful provider call and retained output.

## Product modes

The flagship release should start with a real full-ebook lane.
Preview material is useful for proofing and early review, but it is not the promised player handoff.

| Mode | Target length | Structure | Use |
| --- | ---: | ---: | --- |
| Origin Preview Packet | 1,500-3,000 words | 2-4 sections | proofing, early review, and table alignment |
| Origin Script Packet | 1,000-3,000 words | modular scenes | narration, video, and explainer drafts |
| Narrative Origin | 10,000-15,000 words | 8-10 chapters | default flagship full-ebook deliverable |
| Runner Memoir | 15,000-25,000 words | 10-14 chapters | deluxe personal edition |
| Intelligence Casefile | 5,000-10,000 words | modular dossier | in-universe file set |

The default flagship lane should be `Narrative Origin`.
`Origin Preview Packet` is not enough for the player-facing promise by itself and must never satisfy a flagship ebook gate.

`Runner Memoir` is the deluxe lane. It is not the default burden placed on every player.

## Narrative styles

```yaml
styles:
  cinematic_third_person:
  first_person_memoir:
  intelligence_dossier:
  oral_history:
  noir_confession:
  mixed_archive:
```

The style changes presentation, not canon truth.

## Canon-first data model

The prose is not the source of truth.

```yaml
OriginBookProject:
  id:
  runner_id:
  campaign_id:
  owner_user_id:
  source_snapshot_id:
  book_spec:
  canon_graph:
  narrative_bible:
  outline:
  chapter_versions:
  continuity_findings:
  approvals:
  publication_artifacts:
  status:
  created_at:
  updated_at:
```

```yaml
OriginCanonGraph:
  identity:
  life_stages:
  events:
  people:
  organizations:
  places:
  possessions:
  augmentations:
  beliefs:
  promises:
  fears:
  secrets:
  debts:
  enemies:
  unresolved_threads:
  game_impact_proposals:
```

```yaml
OriginEvent:
  id:
  title:
  summary:
  start_age:
  end_age:
  start_date:
  end_date:
  location_id:
  participant_ids:
  event_type:
  emotional_valence:
  severity:
  runner_agency:
  immediate_consequence:
  long_term_consequence:
  belief_created_or_changed:
  skill_learned:
  relationship_change:
  secret_created:
  unresolved_thread_id:
  canon_status:
  secrecy:
  narrative_permission:
  source_reference:
```

Critical separation:

```yaml
GameImpactProposal:
  id:
  type: contact | enemy | debt | quality | secret | hook | resource
  narrative_source:
  proposed_value:
  player_approval:
  gm_approval:
  applied_to_character: false
```

A model may suggest that someone from the story should become a contact. It may not add that contact automatically.

## Player experience

Add a dedicated runner workspace:

```text
Runner
└── Origin
    ├── Life Map
    ├── Book Studio
    ├── Canon
    ├── Review
    └── Editions
```

Core flow:

1. Book setup
2. explicit source selection
3. Life Map timeline
4. story-arc proposals
5. hierarchical outline
6. incremental drafting and review
7. ebook packaging with fitted cover art
8. full ebook handoff
9. three-portrait shortlist
10. voice choice for optional audiobook
11. important-scene summary board
12. one chosen cinematic scene request

The player must see exactly what source material is being processed, what is excluded, and what still needs approval.

## Flagship player handoff contract

The player-facing promise is explicit:

1. Chummer freezes the approved origin packet and source snapshot.
2. Subscribr drafts the real full story manuscript from that approved packet.
3. Chummer runs continuity, humanization, and chapter review until the manuscript is accepted.
4. Magicfit renders the fitting cover art for that accepted story.
5. Chummer packages and hands over the finished ebook with that cover embedded.
6. Only after ebook handoff, Chummer unlocks exactly three story-fit portrait options.
7. The player chooses one portrait as the edition face.
8. The player can request the audiobook in the voice they choose.
9. Chummer presents important chapter or scene summaries from the approved book.
10. The player chooses one summarized scene for one bounded cinematic render with the selected character visible in it.

The player must receive the finished ebook before portraits, audio, or cinema unlock.
The cover belongs to the ebook handoff itself.
The portrait choice, voice choice, and scene choice all stay downstream from the same approved manuscript.

Implementation gate:

```text
FullStoryVerified
  requires Subscribr full-story manuscript receipt plus an ebook-length chaptered manuscript artifact.

EbookHandoffReady
  requires the accepted manuscript, fitted cover, packaged ebook, scoped read/share handoff, and import receipt.

Portrait, audiobook voice, and cinematic scene controls
  must bind to EbookHandoffReady, not merely to BookArtifactVerified or fitted-cover booleans.
```

If the ebook handoff receipt is missing, the user may see that the story is in progress, but they must not be allowed to choose portraits, request an audiobook voice, or request a cinematic render.

## Media follow-through

After the manuscript is approved:

* `Magicfit` is the preferred visual lane for the cover art that ships with the ebook
* `Magicfit` is the preferred visual lane for the three portrait options
* the player chooses one portrait after reading the story
* audiobook request happens after ebook handoff and includes explicit voice choice
* Chummer presents the important scenes or chapters as summaries from the approved book
* the player chooses one scene for the bounded cinematic render with the character visible in it

The full story remains the anchor artifact.
The cover belongs to the ebook handoff, not a detached later asset. Portraits, audio, and cinema are downstream packages from that same approved book.

## Generation pipeline

```text
Snapshot
-> narrative bible
-> hierarchical outline
-> scene writing packets
-> incremental drafting
-> continuity audit
-> revision passes
-> publication
```

Recommended units:

```yaml
scene_length: 400-900 words
chapter_length: 1200-2200 words
```

Every scene should checkpoint memory, update timeline state, and run local consistency checks before the chapter continues.

Every chapter should run:

```yaml
audits:
  - canon
  - temporal
  - relationship
  - repetition
  - memory summary
```

Run an additional mid-book audit because long narrative systems commonly drift in the middle if continuity is not checked explicitly.

## Continuity system

Memory layers:

```yaml
memory:
  immutable_canon:
  timeline:
  entity_state:
  chapter_summary:
  unresolved_threads:
  style_memory:
```

Continuity findings:

```yaml
ContinuityFinding:
  category:
    - identity
    - temporal
    - spatial
    - causal
    - relationship
    - physical_state
    - knowledge
    - object_inventory
    - augmentation
    - secrecy
    - terminology
    - game_mechanics
  severity:
    - hard
    - probable
    - stylistic
  evidence:
  conflicting_evidence:
  suggested_resolution:
  requires_user_decision:
```

No published edition may ship with a hard continuity finding.

## Provider architecture

Provider-neutral interface:

```csharp
public interface IOriginBookModelProvider
{
    Task<NarrativeBible> CreateBibleAsync(...);
    Task<BookOutline> CreateOutlineAsync(...);
    Task<SceneDraft> DraftSceneAsync(...);
    Task<MemoryDelta> ExtractMemoryAsync(...);
    Task<IReadOnlyList<ContinuityFinding>> AuditAsync(...);
    Task<SceneDraft> ReviseAsync(...);
    Task<string> TranslateAsync(...);
}
```

Long books need resumable background jobs, scene checkpoints, retries, provider failover, pause, cancel, and partial-edit survival after restart.

## Privacy and campaign safety

Default posture:

```yaml
visibility: private_player
external_processing: disabled_until_consent
public_sharing: false
```

Never send GM-only notes, other players' private data, payment data, credentials, or copied sourcebook prose to an external provider.

Generate different editions from the canon graph itself:

```yaml
editions:
  player_private:
  player_and_gm:
  table_safe:
  public_safe:
```

Do not redact final prose by brittle string replacement.

## Publishing pipeline

Required exports:

```yaml
outputs:
  - Markdown
  - DOCX
  - PDF
  - EPUB
  - JSON project archive
```

Later deluxe outputs:

```yaml
deluxe_outputs:
  - MP3 chapters
  - M4B audiobook
  - cover variants
  - chapter illustrations
  - optional media-overlay EPUB
```

## Existing tool posture

Chummer still owns the book.

```yaml
First_Book_AI:
  role: default Origin Dossier and Life Modules chapter and manuscript authoring
  not_runtime_truth: true

Syllabbles:
  role:
    - ebook packaging
    - audiobook packaging
    - MP3/M4B export
    - cover experiments

Unmixr:
  role:
    - narration
    - pronunciation workflow

FlipLink:
  role:
    - private and public-safe browser presentation

Prompt_Architects:
  role:
    - prompt-template development

Poppy:
  role:
    - operator ideation

BrowserAct_manual_export:
  role:
    - browser fallback for export capture when direct provider APIs are weak or absent
    - bounded secondary output, never canon truth
```

## Premium posture

First Book ai is the default narrative provider, not a premium-only unlock and
never the canonical rules source. Premium and voting incentives can fund deluxe
editions, audiobook or rendered scenes without gating the base growing story.

```yaml
free:
  included:
    - Origin Dossier
    - default chaptered Origin story and book
    - Origin Script Packet
    - Markdown

premium:
  adds:
    - optional Runner Memoir render
    - bounded editorial packaging experiments
    - DOCX
    - PDF
    - EPUB
```

Rules:

* First Book ai drafts the default Origin book and may render optional deluxe editions from approved Chummer canon.
* First Book ai must not become the source of runner history.
* First Book ai output remains optional and rejectable.
* No First Book ai prose invention may mutate the runner, campaign canon, or game state automatically.
* BrowserAct fallback export capture may assist when needed, but it does not become provider truth or publication truth.

## Repo ownership

```yaml
chummer6_core:
  owns:
    - OriginCanonGraph
    - timeline
    - approvals
    - game-impact proposals
    - continuity constraints

chummer6_ui:
  owns:
    - Life Map
    - Book Studio
    - outline editor
    - manuscript editor
    - canon inspector
    - diff and review UI

chummer6_hub:
  owns:
    - generation jobs
    - cloud sync
    - edition sharing
    - GM approval workflow

chummer6_media_factory:
  owns:
    - cover assets
    - chapter art
    - audiobook
    - trailer generation
    - publication packaging
```

## Implementation phases

1. Canon and Life Map
2. Planning
3. Drafting
4. Continuity and revision
5. Publication
6. Audiobook and deluxe editions
7. Living editions

Required first release:

* Origin Dossier
* Narrative Origin
* Life Map
* sample chapter approval
* chapter-by-chapter generation
* canon inspector
* continuity audit
* Markdown, DOCX, PDF, and EPUB export

## Quality gate

Must pass:

```yaml
must_pass:
  - zero hard canon contradictions
  - zero GM-secret leaks
  - zero unapproved game-state changes
  - every chapter advances the arc
  - every act contains runner agency
  - voice remains stable
  - all locked text preserved
  - all unresolved threads intentional
  - EPUB validates
  - accessibility metadata present
  - PDF navigation works
  - player approval complete
```

Final verdict:

```text
ORIGIN_BOOK_STUDIO_READY
```

Not ready if the product is merely:

```text
send runner data to model
-> receive long text
-> export PDF
```

## Developer directive

Implement Origin Book Studio as a canon-first, provider-neutral, hierarchical long-form generation system.

The model may propose arcs, outlines, scene drafts, memory deltas, critique, and revisions.

The model may not:

* alter runner statistics
* create canonical contacts or enemies automatically
* expose GM-only material
* reproduce sourcebook prose
* publish without approval

Chummer must own canon, permissions, secrets, continuity findings, editions, and publication state.

## References

This document is the canonical long-form design for Chummer's book-generation lane.

Related product documents:

* `products/chummer/horizons/origin-dossier.md`
* `products/chummer/horizons/alice.md`
* `products/chummer/public-guide/HORIZONS/origin-dossier.md`
