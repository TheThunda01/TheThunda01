# Brandon J. Huynh, MPH

I’m a public health researcher and molecular laboratory scientist. I study how missing records, measurement choices and model assumptions change what we can conclude from data.

[Research website](https://thethunda01.github.io/beyond-the-bug/) · [All 16 projects](PROJECT_GUIDE.md) · [Writing](https://publichealthpost.org/authors/brandon-huynh/)

## Beyond the Bug

Two books on antimicrobial resistance surveillance.\
[Read the APE](https://thethunda01.github.io/beyond-the-bug/ape/) · [Read the ILE](https://thethunda01.github.io/beyond-the-bug/ile/) · [Library](https://thethunda01.github.io/beyond-the-bug/#books)

<p align="center">
  <a href="https://thethunda01.github.io/beyond-the-bug/ape/"><img src="https://raw.githubusercontent.com/TheThunda01/beyond-the-bug/main/books/ape/cover.jpg" width="36%" alt="Read Beyond the Bug — Applied Practice Experience (APE) on data integration"></a>&nbsp;&nbsp;&nbsp;&nbsp;
  <a href="https://thethunda01.github.io/beyond-the-bug/ile/"><img src="https://raw.githubusercontent.com/TheThunda01/beyond-the-bug/main/books/ile/cover.jpg" width="36%" alt="Read Beyond the Bug — Integrative Learning Experience (ILE) on genomic epidemiology"></a>
</p>

**[Applied Practice Experience (APE)](https://thethunda01.github.io/beyond-the-bug/ape/)**\
Three synthetic exercises on selecting, linking and displaying records. [See how two rules can keep different records but give the same totals](https://thethunda01.github.io/beyond-the-bug/ape/selection.html#table-groups).\
[APE PDF](https://thethunda01.github.io/beyond-the-bug/ape/beyond-the-bug-ape.pdf) · [APE EPUB](https://thethunda01.github.io/beyond-the-bug/ape/beyond-the-bug-ape.epub)

**[Integrative Learning Experience (ILE)](https://thethunda01.github.io/beyond-the-bug/ile/)**\
A fictional hospital team investigates seven isolates. Compare the [distance matrix](https://thethunda01.github.io/beyond-the-bug/ile/relationships.html#table-matrix) with the [timeline](https://thethunda01.github.io/beyond-the-bug/ile/response.html#diagram-timeline) to decide which exposures warrant a closer look.\
[ILE PDF](https://thethunda01.github.io/beyond-the-bug/ile/beyond-the-bug-ile.pdf) · [ILE EPUB](https://thethunda01.github.io/beyond-the-bug/ile/beyond-the-bug-ile.epub)

[Try the interactive studies](https://thethunda01.github.io/beyond-the-bug/#studies) · [Teaching data and calculations](https://github.com/TheThunda01/beyond-the-bug#build-the-books)

## Explore the work

| Selected research | Evidence to explore |
| --- | --- |
| [Colombia Dengue Atlas](https://github.com/TheThunda01/colombia-dengue-atlas) | In Putumayo, [compare the 2020 and 2021 counts](https://thethunda01.github.io/colombia-dengue-atlas/weeks.html). How does one extra week change the result? [En español](https://thethunda01.github.io/colombia-dengue-atlas/semanas.html) |
| [Surveillance data quality](https://github.com/TheThunda01/surveillance-data-quality) | [Check the test counts](https://github.com/TheThunda01/surveillance-data-quality/blob/main/docs/denominator-visualization.md#check-the-hmpv-calculation) behind two estimates of respiratory virus positivity. |
| [Molecular solubility](https://github.com/TheThunda01/molecular-solubility-benchmark) | [Test the same 604 structures](https://github.com/TheThunda01/molecular-solubility-benchmark/tree/main/studies/scaffold-exchange) with and without related compounds in training. |
| [GFP active learning](https://github.com/TheThunda01/gfp-active-learning) | Did a narrower shortlist help predict brightness? [Compare four runs](https://thethunda01.github.io/gfp-active-learning/#evaluation=distant_test&sample=11). |
| [Pasilla expression QC](https://github.com/TheThunda01/pasilla-expression-qc) | [Match seven RNA sequencing libraries](https://github.com/TheThunda01/pasilla-expression-qc/blob/main/docs/sample-reconciliation.md) and compare the archive and package totals. |

<details>
<summary><strong>Dengue case study</strong> · Missing weeks and reported zeros</summary>

## Why is Bogotá hatched on the dengue map?

For dengue event 210, Colombia’s [weekly surveillance table](https://github.com/TheThunda01/colombia-dengue-atlas/blob/v1.1.0/data/processed/surveillance_weekly.csv) records **4,980 cases in Antioquia** across all 52 weeks of 2019. It contains no source rows for Bogotá in those weeks. I used hatching to show that Bogotá’s count is unknown. A zero would mean the source recorded zero cases.

[View Antioquia](https://thethunda01.github.io/colombia-dengue-atlas/explore.html?department=05&event=210&start=2019&end=2019&first=1&last=52&metric=cases) · [Compare Bogotá](https://thethunda01.github.io/colombia-dengue-atlas/explore.html?department=11&event=210&start=2019&end=2019&first=1&last=52&metric=cases) · [Guía en español](https://thethunda01.github.io/colombia-dengue-atlas/es.html)

![Antioquia recorded 4,980 dengue cases in 2019. The weekly count peaked at 155 in weeks 23 and 27. Hatching marks all 52 weeks with no records for Bogotá.](docs/images/dengue-reporting-coverage.png)

Each bar sums the published municipal counts for one week. Even a week with records can miss cases. [Download the department totals](https://raw.githubusercontent.com/TheThunda01/colombia-dengue-atlas/v1.1.0/data/processed/map_comparison.csv) · [Source and reuse terms](https://github.com/TheThunda01/colombia-dengue-atlas/blob/v1.1.0/DATA_LICENSE.md)

</details>

<details>
<summary><strong>GFP case study</strong> · What changed between 128 and 384 labels?</summary>

## When a prediction fell short

I expected a rule combining uncertainty and diversity to help most on more distant green fluorescent protein (GFP) variants. The [four-rule comparison](https://github.com/TheThunda01/gfp-active-learning/blob/main/experiments/uncertainty_ablation/README.md) used archived observations. After 384 labels, I checked how much the combined rule reduced prediction error relative to random selection. Two starting samples favored distant variants and two favored nearby ones. **The average favored nearby variants.**

![Difference in error reduction on distant versus nearby variants, in root mean squared error units. Seed 11, +0.005. Seed 29, −0.079. Seed 47, +0.054. Seed 83, −0.097.](docs/images/gfp-distance-contrast.png)

Values to the right of zero favor distant variants. The [four runs](https://github.com/TheThunda01/gfp-active-learning/blob/4b27c32047288e32a647e2e8b411f3b272d6113c/experiments/uncertainty_ablation/results/distance_benefit_contrast.csv) reused the same evaluation records. Their mean difference was −0.0293 in root mean squared error units.

What if we compare the combined rule with **diversity alone**? At each checkpoint the combined rule had lower error on the distant set in just one of the four runs. The run changed between checkpoints.

| Checkpoint | Run with lower combined error | Difference in RMSE for that run |
| --- | --- | ---: |
| First batch, 128 labels | [Seed 47](https://thethunda01.github.io/gfp-active-learning/#evaluation=distant_test&sample=47) | −0.0033 |
| Final round, 384 labels | [Seed 11](https://thethunda01.github.io/gfp-active-learning/#evaluation=distant_test&sample=11) | −0.0171 |

I subtracted the diversity-only rule’s root mean squared error (RMSE) from the combined rule’s RMSE. A negative difference favors the combined rule. The rules learned from different records, so their overlap alone cannot explain the error gap. [All four starting samples](https://github.com/TheThunda01/gfp-active-learning/blob/main/experiments/shortlist_review/results/seed_comparison.csv) · [Replay limits](https://github.com/TheThunda01/gfp-active-learning/tree/main/experiments/shortlist_review)

</details>

## More of my work

[Compare resistance indicators](https://thethunda01.github.io/beyond-the-bug/chapters/comparison.html#reporting-panel) · [Audit sources in EvidenceTrail](https://thethunda01.github.io/evidencetrail/) · [Plan a review](https://github.com/TheThunda01/review-compass/blob/main/examples/sample-plan.md) · [Fit enzyme curves](https://github.com/TheThunda01/enzyme-kinetics-workbench) · [Compare MAPK simulations](https://github.com/TheThunda01/mapk-dynamics-lab#when-did-the-fixed-schedule-do-better) · [Explore plant aromas](https://github.com/TheThunda01/natures-perfume-lab)

[Public Health Post essays](https://thethunda01.github.io/beyond-the-bug/#writing) · [ORCID](https://orcid.org/0009-0005-5558-6621) · [LinkedIn](https://www.linkedin.com/in/brandon-huynh-mph-0326b7319/)

[Methods and standards](PORTFOLIO_STANDARDS.md) · [Sources](REFERENCES.md) · [Maintenance](MAINTENANCE.md) · [Current work and next question](PORTFOLIO_PLAN.md#next-direction-mapk-measurement-selection)
