# Project guide

Find a project by the question you want to answer. Each of the 16 titles opens its repository. The links under each title lead to the data, calculations or interactive example.

[Research website](https://thethunda01.github.io/beyond-the-bug/) · [Featured studies](https://thethunda01.github.io/beyond-the-bug/#research) · [Public Health Post essays](https://thethunda01.github.io/beyond-the-bug/#writing)

## Choose a starting point

- **Public health** · [Read a dengue map](#colombia-dengue-surveillance-atlas), then [check the test counts behind a percentage](#surveillance-data-quality).
- **Modeling** · [Compare enzyme curves](#enzyme-kinetics-workbench), [inspect a prediction](#gfp-active-learning) or [check a simulation](#mapk-dynamics-lab).
- **Research software** · [Plan an evidence review](#review-compass) and [find a missing source](#evidencetrail).
- **Data quality** · [Read a sample quality report](#sequence-quality-toolkit) or [find the sample that changes a plot most](#pasilla-expression-qc).
- **Model validation** · [Inspect tied cutoffs](#cell-feature-model-validation), [hold out a chemical group](#molecular-solubility-benchmark) or [check what plate layout predicts](#morphology-transfer-benchmark).
- **Visual explanations** · [Explore plant aromas](#natures-perfume-lab) or [compare two protein structures](#protein-structure-evidence).

The [14 research demonstrations](portfolio.json) share a [documentation standard](PORTFOLIO_STANDARDS.md). The Atlas and book are companion projects. [Roadmap](PORTFOLIO_PLAN.md) · [Glossary](docs/glossary.md) · [Reproduction notes](MAINTENANCE.md#reproducing-the-archived-model-results)

## Public-health atlas and book

### [Colombia Dengue Surveillance Atlas](https://github.com/TheThunda01/colombia-dengue-atlas)

The [weekly table](https://github.com/TheThunda01/colombia-dengue-atlas/blob/v1.1.0/data/processed/surveillance_weekly.csv) records 4,980 dengue cases for event 210 in Antioquia across 52 weeks in 2019. Bogotá has no source rows for those weeks. Hatching marks its count as unknown. Choose **Copy link to this view** to keep the department, event, dates and map measure together. [View Antioquia](https://thethunda01.github.io/colombia-dengue-atlas/explore.html?department=05&event=210&start=2019&end=2019&first=1&last=52&metric=cases) · [Compare Bogotá](https://thethunda01.github.io/colombia-dengue-atlas/explore.html?department=11&event=210&start=2019&end=2019&first=1&last=52&metric=cases) · [Guía en español](https://thethunda01.github.io/colombia-dengue-atlas/es.html)

Which weeks count? In [Putumayo](https://thethunda01.github.io/colombia-dengue-atlas/weeks.html), the full-year difference from 2020 to 2021 was −21 recorded cases. Week 53 contributed 28 in 2020. Using weeks 1–52 in both years gives +7. The [study of 396 comparisons](https://github.com/TheThunda01/colombia-dengue-atlas/tree/main/studies/common-weeks) separates calendar length from missing records. [Comparar semanas en español](https://thethunda01.github.io/colombia-dengue-atlas/semanas.html)

### [Beyond the Bug](https://github.com/TheThunda01/beyond-the-bug)

[Read both books or download the PDF and EPUB editions](https://thethunda01.github.io/beyond-the-bug/#books)

- The **[Applied Practice Experience (APE)](https://thethunda01.github.io/beyond-the-bug/ape/)** uses three synthetic exercises. Try [choosing one record per person and month](https://thethunda01.github.io/beyond-the-bug/ape/selection.html#table-groups), then compare the choices under two rules. [Exercise data](https://github.com/TheThunda01/beyond-the-bug/tree/main/books/ape/data)
- The **[Integrative Learning Experience (ILE)](https://thethunda01.github.io/beyond-the-bug/ile/)** follows a fictional hospital investigation. Two isolates have zero measured differences, but their specimens were collected six days apart. [What evidence is missing?](https://thethunda01.github.io/beyond-the-bug/ile/response.html#diagram-timeline) · [Case data and sources](https://github.com/TheThunda01/beyond-the-bug/tree/main/books/ile/data)

**Companion studies**

The [World Health Organization](https://www.who.int/news/item/13-10-2025-who-warns-of-widespread-resistance-to-common-antibiotics-worldwide) reported that 25 countries contributed antimicrobial resistance surveillance data in 2016 and 104 in 2023. The [report overview](https://www.who.int/publications/i/item/9789240116337) also counts countries across the full period. [Try the seven hypothetical overlaps](https://thethunda01.github.io/beyond-the-bug/chapters/reporting.html#reporting-overlap) to see what the totals leave open. [Read the opening chapter](https://thethunda01.github.io/beyond-the-bug/chapters/reporting.html) · [Download the counts](https://thethunda01.github.io/beyond-the-bug/data/glass-participation.csv)

[Chapter 2](https://thethunda01.github.io/beyond-the-bug/chapters/comparison.html#reporting-panel) covers two bloodstream resistance indicators over 2016–2024. For methicillin-resistant *Staphylococcus aureus* (MRSA), the mean rose by 15.177 percentage points across available reporters and fell by 0.469 points among the same 18 reporters. The [study](https://github.com/TheThunda01/beyond-the-bug/tree/main/studies/reporting-panel) tests whether the result holds under different reporting requirements. Each country or territory carries equal weight.

<a id="current-learning-investigation-gfp"></a>
<a id="current-investigation-gfp"></a>

## Featured reading path

These studies ask what measurements can tell us about a fitted curve, a prediction and a simulated system. Each uses its own data.

### [Enzyme kinetics workbench](https://github.com/TheThunda01/enzyme-kinetics-workbench)

Using six observations at lower concentrations instead of all twelve lowered the treated group’s [estimated maximum rate](https://github.com/TheThunda01/enzyme-kinetics-workbench/blob/main/results/parameter_estimates.csv) from 212.68 to 174.50 counts/min/min. Those are the units in [R’s Puromycin data](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/Puromycin.html). [Compare the fitted curves](https://github.com/TheThunda01/enzyme-kinetics-workbench/blob/main/docs/profile-explorer.md)

A separate [coverage study](https://github.com/TheThunda01/enzyme-kinetics-workbench/blob/main/examples/interval-coverage/report.md) used simulated responses. For the untreated concentration grid, the interval for the Michaelis constant (Kₘ) included its known value in 183 of 200 full-range simulations and 166 of 200 low-range simulations.

### [GFP active learning](https://github.com/TheThunda01/gfp-active-learning)

On the [four archived runs](https://github.com/TheThunda01/gfp-active-learning/blob/4b27c32047288e32a647e2e8b411f3b272d6113c/experiments/uncertainty_ablation/results/distance_benefit_contrast.csv), the combined sampling rule reduced error more on nearby green fluorescent protein (GFP) variants on average, relative to random sampling. A separate [comparison with diversity alone](https://github.com/TheThunda01/gfp-active-learning/blob/main/experiments/shortlist_review/results/seed_comparison.csv) shows why it helps to follow each run. On the distant set, the combined rule had lower error in just one run at each checkpoint. That was [seed 47 at 128 labels](https://thethunda01.github.io/gfp-active-learning/#evaluation=distant_test&sample=47) and [seed 11 at 384](https://thethunda01.github.io/gfp-active-learning/#evaluation=distant_test&sample=11). [Read the replay limits](https://github.com/TheThunda01/gfp-active-learning/tree/main/experiments/shortlist_review)

### [MAPK dynamics lab](https://github.com/TheThunda01/mapk-dynamics-lab)

Three schedules predict a simulated signaling curve from 12 observations. The fixed schedule had the lowest error in one of 20 runs on the model grid when scored on the full curve. Scoring only the eight later times raised that count to three. In the six off-grid repeats, the corresponding counts were two and three. [Inspect the runs](https://github.com/TheThunda01/mapk-dynamics-lab#when-did-the-fixed-schedule-do-better) · [Proposed follow-up](PORTFOLIO_PLAN.md#next-direction-mapk-measurement-selection)

## Measurement foundations

### [Surveillance data quality](https://github.com/TheThunda01/surveillance-data-quality)

Excluding the last three weeks of one CDC extract raised pooled test positivity for human metapneumovirus from 3.078% to 3.265%. The comparison uses one release, so it cannot establish which reports arrived late. [Check the counts](https://github.com/TheThunda01/surveillance-data-quality#why-the-percentage-went-up)

### [Sequence Quality Toolkit](https://github.com/TheThunda01/sequence-quality-toolkit)

The [public example](https://github.com/TheThunda01/sequence-quality-toolkit/blob/main/reports/fastq_public/report.md) has two `N` symbols in 51,000 positions. The [synthetic example](https://github.com/TheThunda01/sequence-quality-toolkit/blob/main/docs/quality-visualization.md) shows why the number of reads contributing to a score can vary by position. The [summary-only option](https://github.com/TheThunda01/sequence-quality-toolkit#quick-start) keeps the tables and omits the per-read file.

### [Pasilla expression QC](https://github.com/TheThunda01/pasilla-expression-qc)

Omitting `treated1` changed the sample plot most under both normalization methods. The [gene profiles](https://github.com/TheThunda01/pasilla-expression-qc/blob/main/docs/sample-reconciliation.md#column-links) link it to GSM461179. The three single-read totals agree exactly. The four paired libraries contain 92,753 more pairs in the [archive recount](https://github.com/TheThunda01/pasilla-expression-qc/blob/main/docs/sample-reconciliation.md#verifying-the-paired-files) than the package lists. The original calculation remains undocumented. [See the seven omission results](https://github.com/TheThunda01/pasilla-expression-qc/blob/main/results/leave_one_out_stability.csv)

<a id="mechanistic-and-systems-modeling"></a>
<a id="molecular-and-cellular-learning"></a>

## Testing models and assumptions

### [Cell-feature model validation](https://github.com/TheThunda01/cell-feature-model-validation)

In the [archived logistic regression comparison](https://github.com/TheThunda01/cell-feature-model-validation/blob/main/results/holdout_thresholds.csv), a cutoff of 0.35 flagged one more benign record than 0.50. Both cutoffs detected 41 of 42 malignant records in the same 114 previously examined cases. [Compare all six cutoff choices and ties](https://github.com/TheThunda01/cell-feature-model-validation/blob/main/docs/cutoff-comparison.md) · [Evaluation limits](https://github.com/TheThunda01/cell-feature-model-validation#why-this-project)

### [Molecular solubility benchmark](https://github.com/TheThunda01/molecular-solubility-benchmark)

All three models had higher error when related molecular structures stayed together. The test records also changed, so the split alone cannot explain the difference. The [separate acyclic holdout](https://github.com/TheThunda01/molecular-solubility-benchmark#how-well-do-models-trained-on-ring-structures-predict-acyclic-solubility) tests all 317 records without rings together. [Inspect the two original partitions](https://github.com/TheThunda01/molecular-solubility-benchmark/blob/main/README.md#example-results) · [Check the reconstructed folds](https://github.com/TheThunda01/molecular-solubility-benchmark/blob/main/docs/verification.md#reconstructing-the-original-folds)

The [follow-up experiment](https://github.com/TheThunda01/molecular-solubility-benchmark/tree/main/studies/scaffold-exchange) holds each of 604 target structures fixed and uses 600 training structures per fit. Replacing other training examples with members of the target’s structural group lowered the mean absolute error from 0.844 to 0.818 log units when each of the 71 groups had equal weight. A training-mean baseline also improved.

### [Morphology transfer benchmark](https://github.com/TheThunda01/morphology-transfer-benchmark)

The closest eligible match shared the annotated mechanism for 8 of 14 queries. The comparison excluded shared identities and plate maps. Similarity alone cannot establish a mechanism. [Explore individual queries](https://github.com/TheThunda01/morphology-transfer-benchmark/blob/main/docs/query-explorer.md)

The [layout-only comparison](https://github.com/TheThunda01/morphology-transfer-benchmark#how-much-can-plate-layout-predict-on-its-own) shows a different issue. A model using plate map and well position classified 1 of 14 groups correctly, compared with 3 for the baseline. The layout model still had a higher macro F1 score. That score weights each class equally.

### [Protein structure evidence](https://github.com/TheThunda01/protein-structure-evidence)

Position 3 accounts for 58% of the sum of squared distances across 258 matched positions. The root-mean-square deviation over all pairs is 0.531 Å. [Trace the calculation](https://github.com/TheThunda01/protein-structure-evidence/blob/main/docs/methods.md#how-much-does-position-3-contribute)

### [Yeast flux workbench](https://github.com/TheThunda01/yeast-flux-workbench)

Five scenarios have numerical optima. The sixth is infeasible. Its growth value is blank. The [verification example](https://github.com/TheThunda01/yeast-flux-workbench/blob/main/docs/methods.md#three-fields-for-one-constraint) shows how to distinguish a requested constraint from the value applied by the solver. [Compare a zero input, a blank result and a range that was never requested](https://github.com/TheThunda01/yeast-flux-workbench#how-to-read-a-zero-a-blank-and-an-omitted-range).

## Evidence and research workflows

The two tools address different stages of a review. They currently work independently.

### [EvidenceTrail](https://github.com/TheThunda01/evidencetrail)

[Open the demo](https://thethunda01.github.io/evidencetrail/) and choose **Run demo audit**. Enter `R005` in **Search findings** to find the missing source location in row 6. Filters affect the display, and downloads keep all findings. The [20 synthetic rows](https://github.com/TheThunda01/evidencetrail/blob/main/examples/demo_records.csv) include five planted issues. Separate reviewer tables let you trace disagreements.

### [Review Compass](https://github.com/TheThunda01/review-compass)

The [review types guide](https://github.com/TheThunda01/review-compass#one-topic-four-review-questions) uses appointment reminders to compare four question formats. The sample plan asks about food insecurity among college students. Compare the eligibility criteria with a draft search, then decide whether a keyword match answers the question. [Read the sample plan](https://github.com/TheThunda01/review-compass/blob/main/examples/sample-plan.md) · [Open the planner locally](https://github.com/TheThunda01/review-compass#quick-start)

## A visual introduction

### [Nature's Perfume Lab](https://github.com/TheThunda01/natures-perfume-lab)

Follow one carbon label as the explorer switches between a ring and an open chain. The labels illustrate a curated correspondence between molecular drawings. [Open the guided tour](https://github.com/TheThunda01/natures-perfume-lab/blob/main/README.md#try-the-explorer)

<a id="biology-and-concepts"></a>

## Sources and review history

The [maintenance guide](MAINTENANCE.md#review-records) links to dated reviews. The [references](REFERENCES.md) and [source audit](docs/reference-audit.json) document the evidence behind the shared standards. Each study describes its own inputs and limitations.
