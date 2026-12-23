# Roadmap

## Table of Contents
- [Purpose](#purpose)
- [CAG to GABM refactor track](#cag-to-gabm-refactor-track)
- [Documentation and data organisation](#documentation-and-data-organisation)
- [Research validation backlog](#research-validation-backlog)
- [Operational validation backlog](#operational-validation-backlog)
- [Longer-term goals toward 1.0](#longer-term-goals-toward-10)

## Purpose

This is the forward-looking record of priorities, intended outcomes, and
unfinished work. It is not a release log or a promise that every candidate will
ship in 1.0. Detailed implementation plans hold acceptance gates and progress
evidence; link to them rather than duplicating their contents here.

Delivered changes and historical release milestones belong in
[CHANGE_LOG.md](../../CHANGE_LOG.md). Dated development context belongs in
[DEVELOPMENT_HISTORY.md](../history/DEVELOPMENT_HISTORY.md). See the documentation
ownership rules in [DEV_GUIDE.md](../../DEV_GUIDE.md#root-documents).

For current model behaviour, consult the
[configuration guide](../../documentation/guides/Simulation_Configuration_Guide.md),
[code tour](../../documentation/guides/Code_Tour.md), and source code. The
[model design log](../../documentation/research/Model_Design.md) is a historical reference, not an
authoritative current specification. Experiment evidence is maintained in
[docs/result_report.md](../../documentation/research/result_report.md).

## CAG to GABM refactor track

**Immediate priority:** move reusable mechanisms into GABM while retaining CAG's
climate-policy research logic and existing behaviour. Follow the sequence and
validation gates in [GABM_Refactor_Plan.md](GABM_Refactor_Plan.md).

- Retain the original golden integration reference to guard subsequent
  behaviour; change it only for an explicitly approved behaviour change.
- Generic seeded graph generation, diagnostics, and component repair were
  released in GABM 0.4.0. The optional two-stage survey executor is now
  released in GABM 0.5.0; both CAG adapters are merged. CAG pins GABM 0.6.0.
  Survey-population and ingestion work has also been merged; consider further
  framework extraction only where a clear reusable boundary exists.
- Review existing GABM LLM services before adapting CAG transport. Preserve
  prompt roles, request options, cache policy, and explicit failure behaviour.
- Isolate runtime survey helpers from `agent.py` into a CAG-owned
  `src/cag/abm/survey.py` module as a behaviour-preserving refactor.
  Keep `src/cag/io/survey.py` focused on survey-data ingestion, and treat
  generic runtime helpers (for example response normalization/mapping) as
  potential future GABM extraction candidates only after this boundary is
  validated.
- Resume plan for the next bounded refactor slice:
  1. Reassess module placement for survey-runtime concerns currently under
     `cag.abm.attributes` (notably opinion survey/metrics responsibilities),
     while preserving policy identity boundaries.
  2. Reconsider naming/structure around `trait.py` so survey-derived
     values/worldview constructs are not conflated with GABM "trait" semantics.
  3. Treat each move as behaviour-preserving unless separately approved:
     preserve survey conversions, custom descriptions, persona wording/order,
     and affinity scoring behaviour.
  4. Gate each step with the focused parity suite plus affinity tests, and
     record whether evidence was gathered from clean or dirty checkouts.
- Evaluate reusable memory, checkpoint, and experiment infrastructure only
  after the preceding bounded slices demonstrate a useful API boundary.
- Checkpoint continuation now persists offline message-pool cursors and
  Python random state; sampled prompt history can be retained explicitly.
  Complete generations are published through an atomic pointer. Remaining
  limitations and legacy compatibility are described in the
  [checkpoint guide](../../documentation/guides/Run_Output_Guide.md#14-checkpointing--resume).
  Candidate follow-up work includes validating HPC filesystem behaviour,
  evaluating power-loss durability and concurrent access requirements, and
  considering typed citizen-ID provenance. These are separate design
  decisions, not approved implementation work. Mocked continuation tests do
  not establish live-model reproducibility.

## Documentation and data organisation

- Author new prose outside `docs/`; use `docs/` for staged documentation and
  intentional Sphinx configuration/navigation inputs.
- Migrate existing authored guides incrementally, updating source links,
  copy/cleanup registration, and rendered navigation together.
  Use `documentation/guides/`, `research/`, `archive/`, and `presentations/`
  for authored material, retaining root project entry points. Continue with
  ownership of the remaining tracked generated API stubs deliberately;
  authored guides, research/archive material, index, and presentation sources
  now follow the agreed structure.
- Reconcile archived issue-planning snapshots against actual delivered work
  and open issues before consolidating unfinished items into the roadmap.
  Verify supplementary research citations and preserve historical evidence;
  relocation alone does not validate their claims.
- Review and consolidate the Aire quickstart, generic primer, and older
  operational notes as deployment evidence evolves. Next, validate a scheduled
  smoke job on the current cluster with approved data, cached model/image
  compatibility, service binding/access advice, and captured provenance.
  Separately evaluate shared caches, flash staging/copy-back, distributed
  inference, and energy monitoring; the archived article is not a supported
  launcher recipe.
- Reduce legacy Sphinx warnings in bounded slices: unresolved guide/source
  links, duplicate API descriptions and docstring formatting, missing
  navigation entries, and historical code-block highlighting. Preserve
  historical content and validate each slice with a fresh build rather than
  globally suppressing warnings.
- Inventory data embedded in source files. Extract one coherent resource at
  a time into versioned data, with documented schema/provenance, validated
  loading, packaging coverage where required, and characterization tests.
  Keep algorithms, types, and structural constants in code.
- Reconcile the output/configuration guides against the implemented schemas
  and settings, including persona mapping, prompt capture, reached flags, and
  timeline sampling. Earlier releases carried deep guide rewrites forward;
  inspect the current guides before deciding which gaps remain.

## Research validation backlog

These items were carried forward from earlier development cycles. Verify the
existing notebooks and result reports before scheduling runs or treating an
old task as still open.

- Reconcile Tier-P persona-null production sweep evidence (real/shuffled/
  neutral, three seeds per arm) and provide or update its demonstration
  notebook once the corresponding Aire run directories are available.
- Re-measure Condition B bias on the unified first-person debias chain
  (partial rerun of [NB 13](../../notebooks/13_bias_mitigation_experiment.ipynb);
  historical estimate: about 120 API calls).
- Run or reconcile 30-50-agent Qwen3 and seed-sweep evidence for per-agent
  Spearman correlation stability, following the persona-signal question from
  NB 24/25.
- Re-run or update [NB 27](../../notebooks/27_affinity_exposure_demo.ipynb) against
  the shipped affinity-weight ladder; its original agreement percentages are
  historical.
- Author bespoke package-level political messages for message set v2 rather
  than relying on concatenated single-policy placeholders.
- Evaluate larger-N, multi-seed reach-asymmetry experiments and longer
  campaigns (10+ days) for equilibrium and oscillation.

## Operational validation backlog

- Reconcile real-LLM Aire evidence for the v2 memory architecture over a
  multi-day horizon (earlier proposed smoke population: 30-100 agents).
- Reconcile production validation of output bundles, network repair, and
  bucket-asymmetric persuasion at 50-100 agents. Existing Run-14 results may
  cover part of this; do not repeat work without reviewing the evidence.
- Extend model comparison where useful, including the earlier Qwen3
  14B 4-bit / 4B 2507 / 32B HPC candidates.
- Implement async/parallel dispatch only after defining ordering, random-state,
  checkpoint, and request-provenance contracts. The historical design proposal
  is in [docs/Model_Design.md](../../documentation/research/Model_Design.md), section 16.

Earlier backlog entries for source-version alignment, release-tag cleanup,
README status updates, and an end-to-end committed-minority run were followed
by recorded work in later releases. Reconcile any residual gaps against the
change log rather than carrying those original tasks forward unchanged.

## Longer-term goals toward 1.0

These are candidates beyond the immediate compatibility/refactor work, not an
approved implementation sequence:

- True peer-to-peer dialogue rather than one-way message exchange.
- Dynamic network rewiring based on opinion distance.
- Calibration against longitudinal survey panel data.
- Additional LLM providers and scientifically useful model comparisons.
- Publication-ready analysis and visualisation, building on the existing
  per-exposure-group tooling rather than treating it as a new feature.

When work lands, update or remove its planned item and record delivery in the
change log. Keep unfinished acceptance criteria visible without copying release
tables back into this document.
