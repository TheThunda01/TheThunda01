# Find your way through the portfolio

Choose a question below. Each project title opens the repository with its quick start, sources and limitations. The link beside each finding takes you straight to the evidence.

## Choose a starting point

| Interest | Start with | Then try |
| --- | --- | --- |
| Public health | [Read a dengue map](#colombia-dengue-surveillance-atlas) | [Check a CDC denominator](#surveillance-data-quality) |
| Modeling | [Compare enzyme curves](#enzyme-kinetics-workbench) | [Inspect a prediction](#gfp-active-learning) and [a simulation](#mapk-dynamics-lab) |
| Research software | [Find a missing source](#evidencetrail) | [Read a sample review plan](#review-compass) |
| Data quality | [Inspect a file check](#sequence-quality-toolkit) | [See which sample changes a plot](#pasilla-expression-qc) |
| Visual explanations | [Explore plant aromas](#natures-perfume-lab) | [Compare two structures](#protein-structure-evidence) |

The fourteen research demonstrations share a [documentation standard](PORTFOLIO_STANDARDS.md). The Atlas and book are companion projects. [Roadmap](PORTFOLIO_PLAN.md) · [Glossary](docs/glossary.md) · [Assumptions](docs/assumptions.md)

## Public-health atlas and book

### [Colombia Dengue Surveillance Atlas](https://github.com/TheThunda01/colombia-dengue-atlas)

Antioquia recorded 4,980 dengue cases across all 52 weeks of 2019. The same source contains no records for Bogotá. The map uses hatching to show that Bogotá’s count is unknown. [View Antioquia](https://thethunda01.github.io/colombia-dengue-atlas/explore.html?department=05&event=210&start=2019&end=2019&first=1&last=52&metric=rate) · [Compare Bogotá](https://thethunda01.github.io/colombia-dengue-atlas/explore.html?department=11&event=210&start=2019&end=2019&first=1&last=52&metric=rate) · [Guía en español](https://thethunda01.github.io/colombia-dengue-atlas/es.html)

### [Beyond the Bug](https://github.com/TheThunda01/beyond-the-bug)

The number of countries reporting to the World Health Organization’s antimicrobial resistance surveillance system rose from 25 to 104 between 2016 and 2023. What can participation tell us about resistance itself? This preview contains the first chapter. [Read “Who contributed to the count?”](https://thethunda01.github.io/beyond-the-bug/chapters/reporting.html)

<a id="current-learning-investigation-gfp"></a>
<a id="current-investigation-gfp"></a>

## Featured reading path

These studies ask what measurements can tell us about a fitted curve, a prediction and a simulated system. Each uses its own data.

### [Enzyme kinetics workbench](https://github.com/TheThunda01/enzyme-kinetics-workbench)

The estimated maximum rate for the treated group fell from 212.68 to 174.50 counts/min/min when the fit used only the lower concentrations. The archived observations show how much the measured range matters. [Compare the fitted curves](https://github.com/TheThunda01/enzyme-kinetics-workbench/blob/main/docs/profile-explorer.md)

### [GFP active learning](https://github.com/TheThunda01/gfp-active-learning)

In the completed green fluorescent protein study, the combined selection rule helped more on nearby variants on average, contrary to my prediction. Four runs reused the same evaluation data. The [shortlist follow-up](https://github.com/TheThunda01/gfp-active-learning/tree/main/experiments/shortlist_review) shows which choices survived the first screen. [Compare the four rules](https://thethunda01.github.io/gfp-active-learning/)

### [MAPK dynamics lab](https://github.com/TheThunda01/mapk-dynamics-lab)

Which simulated observations help distinguish possible explanations for a signaling pattern? Compare three schedules, then see what happens when the true setting lies between the model’s candidate values. The [next proposed study](PORTFOLIO_PLAN.md#next-direction-mapk-measurement-selection) asks when the advantage disappears. [See the simulation results](https://github.com/TheThunda01/mapk-dynamics-lab/blob/main/README.md#example-results)

## Measurement foundations

### [Surveillance data quality](https://github.com/TheThunda01/surveillance-data-quality)

Leaving out three weeks changed pooled positivity by 0.187 percentage points. Both estimates use the same CDC release. Comparing revisions would take another release. [Inspect the denominators](https://github.com/TheThunda01/surveillance-data-quality/blob/main/results_public/report.md)

### [Sequence Quality Toolkit](https://github.com/TheThunda01/sequence-quality-toolkit)

How many records contribute to a quality score at each position? The synthetic example shows how unequal lengths affect the denominator. [Read the sample report](https://github.com/TheThunda01/sequence-quality-toolkit/blob/main/reports/fastq_synthetic/report.md)

### [Pasilla expression QC](https://github.com/TheThunda01/pasilla-expression-qc)

Using the package labels, omitting the only treated single-read library changed the plot most under both normalization methods. A source-label discrepancy remains unresolved. [See the seven comparisons](https://github.com/TheThunda01/pasilla-expression-qc/blob/main/README.md)

<a id="mechanistic-and-systems-modeling"></a>
<a id="molecular-and-cellular-learning"></a>

## Testing models and assumptions

### [Cell-feature model validation](https://github.com/TheThunda01/cell-feature-model-validation)

Lowering a classifier’s cutoff added one false alarm and caught no additional malignant record in 114 previously examined cases. This is an educational example of the tradeoff. [Compare the cutoffs](https://github.com/TheThunda01/cell-feature-model-validation/blob/main/results/holdout_thresholds.csv)

### [Molecular solubility benchmark](https://github.com/TheThunda01/molecular-solubility-benchmark)

All three models had higher error when related molecular structures stayed together. The test records also changed, so the split alone cannot explain the difference. [Inspect the two partitions](https://github.com/TheThunda01/molecular-solubility-benchmark/blob/main/README.md#example-results)

### [Morphology transfer benchmark](https://github.com/TheThunda01/morphology-transfer-benchmark)

The closest eligible match shared the annotated mechanism for 8 of 14 queries. The comparison excluded shared identities and plate maps. Similarity alone cannot establish a mechanism. [Explore individual queries](https://github.com/TheThunda01/morphology-transfer-benchmark/blob/main/docs/query-explorer.md)

### [Protein structure evidence](https://github.com/TheThunda01/protein-structure-evidence)

An overall deviation of 0.531 Å coexists with a 6.499 Å difference at one position. The measurements describe different levels of structural agreement. [Inspect position 3](https://github.com/TheThunda01/protein-structure-evidence/blob/main/results/residue_comparison.csv)

### [Yeast flux workbench](https://github.com/TheThunda01/yeast-flux-workbench)

One of six scenarios has no feasible solution. Its blank growth estimate means that the model could not meet all the constraints. [Compare the six statuses](https://github.com/TheThunda01/yeast-flux-workbench/blob/main/results/scenarios.csv)

## Evidence and research workflows

The two tools address different stages of a review. They currently work independently.

### [EvidenceTrail](https://github.com/TheThunda01/evidencetrail)

Choose **Load demo** under **Audit a table** and inspect row 6. The 20 synthetic rows contain five planted issues. Two reviewer tables let you trace disagreements separately. [Try the browser demo](https://thethunda01.github.io/evidencetrail/)

### [Review Compass](https://github.com/TheThunda01/review-compass)

Inspect a review question, eligibility rules and a draft search together. Keyword cues help readers check a record, while the reviewer decides whether it belongs. [Read a synthetic plan](https://github.com/TheThunda01/review-compass/blob/main/examples/sample-plan.md)

## A visual introduction

### [Nature's Perfume Lab](https://github.com/TheThunda01/natures-perfume-lab)

Follow one carbon label as the explorer switches between a ring and an open chain. The labels illustrate a curated correspondence between molecular drawings. [Open the guided tour](https://github.com/TheThunda01/natures-perfume-lab/blob/main/README.md#try-the-explorer)

<a id="biology-and-concepts"></a>

## Sources and review history

Each core project links to its biology and concepts guide in the README. The [maintenance guide](MAINTENANCE.md#review-records) links dated reviews. See the [references](REFERENCES.md) and [source audit](docs/reference-audit.json) for the evidence behind the shared standards.
