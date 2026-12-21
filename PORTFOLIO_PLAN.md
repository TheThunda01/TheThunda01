# Portfolio roadmap

How much does a result depend on what we measured, what we left out and how we scored a prediction? Start with a fitted enzyme curve, compare the first decisions of two GFP sampling rules, then change the scoring window in a MAPK simulation. Each study uses its own data and assumptions.

The [project guide](PROJECT_GUIDE.md) links all 14 research demonstrations and two companion projects. The sections below separate the completed comparisons from the next question.

<a id="current-priority-depth-in-the-gfp-investigation"></a>

## Completed GFP shortlist investigation

The [four-policy ablation](https://github.com/TheThunda01/gfp-active-learning/blob/main/experiments/uncertainty_ablation/README.md) compares selection rules using matched starting sets and budgets. Across four seeds, diversity-only had the lowest mean distant error and uncertainty-only the lowest mean local error. The combined policy did not support the prediction that it would help most at distance. These are exploratory findings on reused public outcomes.

The [shortlist case study](https://github.com/TheThunda01/gfp-active-learning/tree/main/experiments/shortlist_review) asks a neutral question about the two rules’ first decisions from a shared starting sample. The Linux replay matched both archived selection orders in all four runs. The [Apple Silicon comparison](MAINTENANCE.md#reproducing-the-archived-model-results) matched both orders in two runs with the standard install and in all four with floating-point contraction disabled. In the archived results the shortlist kept 4 to 15 of the 64 diversity-only choices. The excluded choices alone cannot explain the later error differences because each rule then selected and learned from its own records. [Read the analysis plan](https://github.com/TheThunda01/gfp-active-learning/blob/main/experiments/shortlist_review/PLAN.md) · [Inspect the four-row result](https://github.com/TheThunda01/gfp-active-learning/blob/main/experiments/shortlist_review/results/seed_comparison.csv)

<a id="next-direction-mapk-measurement-selection"></a>

## Does the scoring window change which schedule wins?

In the [MAPK simulation](https://github.com/TheThunda01/mapk-dynamics-lab#when-did-the-fixed-schedule-do-better), three rules each chose 12 observations. The variance-guided rule had the lowest **mean** prediction error in all four comparisons. Some individual runs favored the fixed schedule, especially when the score included only the eight times after the last possible observation.

| Simulated setting | Fixed schedule had the lowest error across all 81 times | Fixed schedule had the lowest error at the last eight times |
| --- | ---: | ---: |
| [Answer among the candidate models](https://github.com/TheThunda01/mapk-dynamics-lab/blob/main/results/trials.csv) | 1 of 20 | 3 of 20 |
| [Answer between candidate values](https://github.com/TheThunda01/mapk-dynamics-lab/blob/main/results/stress_trials.csv) | 2 of 6 | 3 of 6 |

The six repeats use one off-grid setting. These counts describe the runs shown. They cannot establish how often a schedule will work in a laboratory.

### Next question

Would the same rule still have the lowest average error if the model structure or the way observations are generated changed? For a follow-up, change one assumption at a time, keep the observation budget fixed and choose the scoring window in advance. Preserve the current results for comparison.

## Implemented project inventory

Each project documents its own assumptions and limitations. Follow its title to inspect the inputs and results.

### Public health

| Project | Implemented scope |
| --- | --- |
| [Colombia Dengue Surveillance Atlas](https://github.com/TheThunda01/colombia-dengue-atlas) | Weekly counts, missing records, maps and a [bilingual study of 396 year comparisons](https://github.com/TheThunda01/colombia-dengue-atlas/tree/main/studies/common-weeks) |
| [Beyond the Bug](https://github.com/TheThunda01/beyond-the-bug) | [Two books on interpreting resistance data](https://thethunda01.github.io/beyond-the-bug/#books), a reporting overlap exercise and a [comparison of two resistance indicators across 36 year pairs](https://github.com/TheThunda01/beyond-the-bug/tree/main/studies/reporting-panel) |

<a id="mechanistic-and-systems-modeling"></a>

### Featured studies

| Project | Implemented scope |
| --- | --- |
| [Enzyme kinetics workbench](https://github.com/TheThunda01/enzyme-kinetics-workbench) | Puromycin reaction rates, Michaelis–Menten fits, concentration ranges and interval coverage under simulated responses |
| [GFP active learning](https://github.com/TheThunda01/gfp-active-learning) | Retrospective sampling comparisons, first-batch overlap and prediction errors at two checkpoints on nearby and distant variants |
| [MAPK dynamics lab](https://github.com/TheThunda01/mapk-dynamics-lab) | Simulated signaling curves, three observation schedules and comparisons across two scoring windows and two model settings |

<a id="measurements-and-statistical-validation"></a>

### Measurement foundations

| Project | Implemented scope |
| --- | --- |
| [Surveillance data quality](https://github.com/TheThunda01/surveillance-data-quality) | CDC snapshot comparisons, pooled test positivity, reporting coverage and checks for changes too small to show at four decimal places |
| [Sequence Quality Toolkit](https://github.com/TheThunda01/sequence-quality-toolkit) | FASTQ checks, read counts by cycle, paired-file consistency, input fingerprints and a summary-only reporting option |
| [Pasilla expression QC](https://github.com/TheThunda01/pasilla-expression-qc) | Normalization, sample omission, principal component plots and a [seven-library comparison against public gene profiles and files](https://github.com/TheThunda01/pasilla-expression-qc/blob/main/docs/sample-reconciliation.md) |

<a id="molecular-and-cellular-learning"></a>

### Testing models and assumptions

| Project | Implemented scope |
| --- | --- |
| [Cell-feature model validation](https://github.com/TheThunda01/cell-feature-model-validation) | Repeated nested cross-validation, calibration, tied cutoffs and comparisons with a fixed cutoff under the same error penalty |
| [Molecular solubility benchmark](https://github.com/TheThunda01/molecular-solubility-benchmark) | [Validation fold reconstruction](https://github.com/TheThunda01/molecular-solubility-benchmark/blob/main/docs/verification.md#reconstructing-the-original-folds), a separate holdout of compounds without rings and a [matched comparison across 71 scaffolds](https://github.com/TheThunda01/molecular-solubility-benchmark/tree/main/studies/scaffold-exchange) |
| [Morphology transfer benchmark](https://github.com/TheThunda01/morphology-transfer-benchmark) | Compound retrieval, class support and a comparison of classification from cell features and plate layout |
| [Protein structure evidence](https://github.com/TheThunda01/protein-structure-evidence) | Carbonic anhydrase II residue mapping, structural alignment, confidence and displacement, zinc-site geometry and verified coordinate exports |
| [Yeast flux workbench](https://github.com/TheThunda01/yeast-flux-workbench) | Six constraint scenarios, possible flux ranges and checks that relate requested bounds to the solver’s values |

### Evidence and research workflows

| Project | Implemented scope |
| --- | --- |
| [EvidenceTrail](https://github.com/TheThunda01/evidencetrail) | Table checks, searchable findings, reviewer comparisons, complete exports and archive verification |
| [Review Compass](https://github.com/TheThunda01/review-compass) | Four question formats, a sample review plan, search records, query checks and links between revisions |

### A visual introduction

| Project | Implemented scope |
| --- | --- |
| [Nature's Perfume Lab](https://github.com/TheThunda01/natures-perfume-lab) | Terpene graphs, carbon labels across structures, sequence comparisons and a molecular explorer with a key for each view |

## Later possibilities

The following are proposals. Each would need its own data, evaluation plan and criteria for interpreting the result.

- **How much did a published number change?** Compare the same 41 weeks in the October 20 CDC capture and a later compatible release. For each release, show pooled positivity for all 41 weeks and for the first 38. Separate changes in counts, availability and posting dates. The current capture alone supports only the within-release comparison.
- **Can reviewers trace a decision across tools?** Export a blank EvidenceTrail table from a Review Compass plan. Use a synthetic example to check that a disagreement can be traced back to a specific field and page after export.
- **How do readers interpret hatching?** In a small voluntary pilot with synthetic charts, compare hatching alone with direct labels. Record how often readers confuse a reported zero, a missing observation and an excluded week.
- **When does age adjustment change a ranking?** Create an interactive example with two synthetic populations and a common age distribution. Show the weights and arithmetic for one reversal and one stable ranking.
- **How well do results transfer?** Assess compatible independent conditions or data for the systems and morphology studies before changing model complexity. Consider a documented R/Bioconductor analysis, sequence-tool scaling, and an independent walkthrough of the review tools.
- **Which prediction could a new measurement test?** Develop a bounded question with suitable collaborators, a protocol, prospective measurements, and a validation plan. Current simulations and reanalyses do not supply that evidence.
- **Where could the methods be useful?** Explore host–pathogen research, drug discovery, and literature-support tools only with suitable endpoints, data governance, and validation. Structure, solubility, or morphology scores alone cannot establish therapeutic benefit.
- **Could other researchers use a check developed here?** Identify a shared need in an existing software project and review its methods, contribution guidance and tests before proposing a change.

A new repository should answer a question the existing projects cannot address. The [systems and cellular expansion](PROJECT_EXPANSION.md) preserves the scope of the earlier expansion. The [maintenance guide](MAINTENANCE.md) links review history and describes proposed manual upkeep.

## Evidence standard

Use original papers for study findings and official documentation for software behavior and dataset definitions. Keep project results separate from literature claims. Label synthetic examples and retrospective simulations, record source versions and reuse terms, and make failed checks understandable. A passing test does not establish biological correctness, clinical utility, or model generalization.

Document the input choices, assumptions, reasonable alternatives, and contributions to each extension. These practices are consistent with [Wilson et al. (2017), Good enough practices in scientific computing](https://doi.org/10.1371/journal.pcbi.1005510). The [shared standard](PORTFOLIO_STANDARDS.md), [assumption register](docs/assumptions.md), and [references](REFERENCES.md) provide the evidence framework.
