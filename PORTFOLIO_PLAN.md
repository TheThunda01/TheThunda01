# Portfolio roadmap

The direction is **from biological measurements to better experiments**: examine the inputs, test what a model can support, and investigate which observation would help next. The GFP shortlist follow-up is complete. The next proposed investigation examines when simulated MAPK measurement selection loses its advantage.

The [project guide](PROJECT_GUIDE.md) covers the fourteen demonstrations in this roadmap and the companion public-health atlas and book. Enzyme kinetics is the introduction, GFP is the completed sampling study, and MAPK is the next research direction. The supporting projects supply measurement checks, evaluation methods, evidence workflows, and an accessible visual example. They use different systems and do not form an integrated discovery pipeline.

<a id="current-priority-depth-in-the-gfp-investigation"></a>

## Completed GFP shortlist investigation

The [four-policy ablation](https://github.com/TheThunda01/gfp-active-learning/blob/main/experiments/uncertainty_ablation/README.md) compares selection rules using matched starting sets and budgets. Across four seeds, diversity-only had the lowest mean distant error and uncertainty-only the lowest mean local error. The combined policy did not support the prediction that it would help most at distance. These are exploratory findings on reused public outcomes.

The [shortlist case study](https://github.com/TheThunda01/gfp-active-learning/tree/main/experiments/shortlist_review) asks a neutral question about the two rules’ first decisions from a shared starting sample. The Linux replay matched both archived selection orders in all four runs. The [Apple Silicon comparison](MAINTENANCE.md#reproducing-the-archived-model-results) matched both orders in two runs with the standard install and in all four with floating-point contraction disabled. In the archived results the shortlist kept 4 to 15 of the 64 diversity-only choices. The excluded choices alone cannot explain the later error differences because each rule then selected and learned from its own records. [Read the analysis plan](https://github.com/TheThunda01/gfp-active-learning/blob/main/experiments/shortlist_review/PLAN.md) · [Inspect the four-row result](https://github.com/TheThunda01/gfp-active-learning/blob/main/experiments/shortlist_review/results/seed_comparison.csv)

## Next direction: MAPK measurement selection

The [current simulation](https://github.com/TheThunda01/mapk-dynamics-lab#example-results) compares three observation schedules. The fixed schedule had the lowest error in one of 20 runs on the grid and two of six repeats at a single point between grid values.

**Proposed question** — Under which model or observation assumptions does the apparent advantage of measurement selection disappear?

Extend one declared failure case with matched budgets and an appropriate baseline. Distinguish errors caused by a finite parameter grid from changes to the model structure or observation process. The current simulation has not established how the method performs in a laboratory.

For that follow-up, specify the question and comparison before running the study. Preserve the baseline outputs and report where the selection rule helps, where it fails and how sensitive the findings are to the assumptions.

## Implemented project inventory

The groups below describe each project's role in the story, not a ranking of scientific validity. Each project's practical-use guide retains its detailed limitations and improvement criteria.

<a id="mechanistic-and-systems-modeling"></a>

### Featured studies

| Project | Implemented scope |
| --- | --- |
| [Enzyme kinetics workbench](https://github.com/TheThunda01/enzyme-kinetics-workbench) | archived Puromycin data, Michaelis–Menten fits, apparent-parameter profiles, concentration-range sensitivity, and conditional mathematical information scenarios |
| [GFP active learning](https://github.com/TheThunda01/gfp-active-learning) | provenance-documented fluorescence subset, retrospective acquisition comparisons, separate sequence-shifted evaluation, and final-budget prediction checks |
| [MAPK dynamics lab](https://github.com/TheThunda01/mapk-dynamics-lab) | pinned MAPK model, numerical checks, finite-grid Bayesian updating, three virtual selection policies, and an off-grid stress case |

<a id="measurements-and-statistical-validation"></a>

### Measurement foundations

| Project | Implemented scope |
| --- | --- |
| [Surveillance data quality](https://github.com/TheThunda01/surveillance-data-quality) | Real CDC snapshot, denominator diagnostics, snapshot comparison, synthetic as-of tests, and typed preflight findings |
| [Sequence Quality Toolkit](https://github.com/TheThunda01/sequence-quality-toolkit) | Streaming FASTQ checks, paired-file consistency, per-cycle denominators, a public yeast prefix, FASTA/manifest reconciliation, and optional input-lock enforcement |
| [Pasilla expression QC](https://github.com/TheThunda01/pasilla-expression-qc) | Input fingerprints, normalization/PCA sensitivity, condition/read-type diagnostics, numeric output comparison, and an unresolved source-label caveat |

<a id="molecular-and-cellular-learning"></a>

### Testing models and assumptions

| Project | Implemented scope |
| --- | --- |
| [Cell-feature model validation](https://github.com/TheThunda01/cell-feature-model-validation) | Repeated nested CV, calibration, cross-fitted thresholds, preserved historical holdout results, and candidate-input/feature-declaration checks |
| [Molecular solubility benchmark](https://github.com/TheThunda01/molecular-solubility-benchmark) | attributed solubility data, descriptors, identity/scaffold grouping, training-only model selection, and held-out prediction/error checks |
| [Morphology transfer benchmark](https://github.com/TheThunda01/morphology-transfer-benchmark) | raw LINCS profile subset, control normalization, explicit class-support exclusions, compound-held-out retrieval, and simple classification baselines |
| [Protein structure evidence](https://github.com/TheThunda01/protein-structure-evidence) | carbonic anhydrase II residue mapping, structure superposition, separate confidence and displacement summaries, zinc-site geometry, and checked coordinate exports |
| [Yeast flux workbench](https://github.com/TheThunda01/yeast-flux-workbench) | pinned Yeast-GEM model, six bound scenarios, selected flux variability, numerical diagnostics, and alternative-solver verification |

### Evidence and research workflows

| Project | Implemented scope |
| --- | --- |
| [EvidenceTrail](https://github.com/TheThunda01/evidencetrail) | Table checks, comparison coverage, missingness, review decisions, bounded archive verification, and optional comparison with a supplied expected digest |
| [Review Compass](https://github.com/TheThunda01/review-compass) | Review planning, literal keyword cues, query checks, exact-text search records, and explicit predecessor links for revisions |

### A visual introduction

| Project | Implemented scope |
| --- | --- |
| [Nature's Perfume Lab](https://github.com/TheThunda01/natures-perfume-lab) | attributed terpene graphs, curated carbon correspondence, enzyme sequence comparison, structural coverage, and a reproducible molecular explorer |

## Later possibilities

These options extend beyond the completed GFP comparison and the proposed MAPK study.

- **How much did a published number change?** Compare the same 41 weeks in the October 20 CDC capture and a later compatible release. For each release, show pooled positivity for all 41 weeks and for the first 38. Separate changes in counts, availability and posting dates. The current capture alone supports only the within-release comparison.
- **Can reviewers trace a decision across tools?** Export a blank EvidenceTrail table from a Review Compass plan. Use a synthetic example to check that a disagreement can be traced back to a specific field and page after export.
- **How do readers interpret hatching?** In a small voluntary pilot with synthetic charts, compare hatching alone with direct labels. Record how often readers confuse a reported zero, a missing observation and an excluded week.
- **When does age adjustment change a ranking?** Create an interactive example with two synthetic populations and a common age distribution. Show the weights and arithmetic for one reversal and one stable ranking.
- **Stronger external evaluation:** assess compatible independent conditions or data for the systems and morphology studies before changing model complexity. Consider a documented R/Bioconductor analysis, sequence-tool scaling, and an independent walkthrough of the review tools.
- **An experiment–model feedback loop:** develop a bounded question with suitable collaborators, a protocol, prospective measurements, and a validation plan. Current simulations and reanalyses do not supply that evidence.
- **Longer-term applications:** explore host–pathogen research, drug discovery, and literature-support tools only with suitable endpoints, data governance, and validation. Structure, solubility, or morphology scores alone cannot establish therapeutic benefit; the current collection is not a completed host–pathogen investigation or a validated autonomous research system.
- **Research-software contribution:** contribute a useful change to established software after reviewing its methods, contribution guidance, and tests.

A new repository should answer a question the existing projects cannot address. The [systems and cellular expansion](PROJECT_EXPANSION.md) preserves the scope of the earlier expansion; the [maintenance guide](MAINTENANCE.md) links review history and describes proposed manual upkeep.

## Evidence standard

Use original papers for study findings and official documentation for software behavior and dataset definitions. Keep project results separate from literature claims. Label synthetic examples and retrospective simulations, record source versions and reuse terms, and make failed checks understandable. A passing test does not establish biological correctness, clinical utility, or model generalization.

Document the input choices, assumptions, reasonable alternatives, and contributions to each extension. These practices are consistent with [Wilson et al. (2017), Good enough practices in scientific computing](https://doi.org/10.1371/journal.pcbi.1005510). The [shared standard](PORTFOLIO_STANDARDS.md), [assumption register](docs/assumptions.md), and [references](REFERENCES.md) provide the evidence framework.
