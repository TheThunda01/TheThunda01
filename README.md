# Brandon J. Huynh, MPH

I’m a public health researcher and molecular laboratory scientist. I study how missing records, measurement choices and model assumptions change what we can conclude from data.

[Guide to all 16 projects](PROJECT_GUIDE.md) · [My writing in Public Health Post](https://publichealthpost.org/disease/ais-least-glamorous-job/) · [LinkedIn](https://www.linkedin.com/in/brandon-huynh-mph-0326b7319/)

## Explore the work

| Question | Where to start |
| --- | --- |
| What does a gap on a map mean? | [Compare Antioquia and Bogotá on the dengue map](#why-is-bogotá-hatched-on-the-dengue-map) or [try the reporting exercise in *Beyond the Bug*](https://thethunda01.github.io/beyond-the-bug/chapters/reporting.html#reporting-overlap). |
| Can you trace a claim to its source? | [Open EvidenceTrail](https://thethunda01.github.io/evidencetrail/), select **Run demo audit** and search for `R005`. Row 6 needs a source location. |
| When does a model miss the mark? | [Compare four GFP runs](#when-a-prediction-fell-short) or [see how the scoring window changes a simulated result](https://github.com/TheThunda01/mapk-dynamics-lab#when-did-the-fixed-schedule-do-better). |

## Why is Bogotá hatched on the dengue map?

For dengue event 210, Colombia’s [weekly surveillance table](https://github.com/TheThunda01/colombia-dengue-atlas/blob/v1.1.0/data/processed/surveillance_weekly.csv) records **4,980 cases in Antioquia** across all 52 weeks of 2019. It contains no source rows for Bogotá in those weeks. I used hatching to show that Bogotá’s count is unknown. A zero would mean the source recorded zero cases.

[View Antioquia](https://thethunda01.github.io/colombia-dengue-atlas/explore.html?department=05&event=210&start=2019&end=2019&first=1&last=52&metric=cases) · [Compare Bogotá](https://thethunda01.github.io/colombia-dengue-atlas/explore.html?department=11&event=210&start=2019&end=2019&first=1&last=52&metric=cases) · [Guía en español](https://thethunda01.github.io/colombia-dengue-atlas/es.html)

![Antioquia recorded 4,980 dengue cases in 2019. The weekly count peaked at 155 in weeks 23 and 27. Hatching marks all 52 weeks with no records for Bogotá.](docs/images/dengue-reporting-coverage.png)

Each bar sums the published municipal counts for one week. Even a week with records can miss cases. [Download the department totals](https://raw.githubusercontent.com/TheThunda01/colombia-dengue-atlas/v1.1.0/data/processed/map_comparison.csv) · [Source and reuse terms](https://github.com/TheThunda01/colombia-dengue-atlas/blob/v1.1.0/DATA_LICENSE.md)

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

## More of my work

- [Surveillance data quality](https://github.com/TheThunda01/surveillance-data-quality#why-the-percentage-went-up) shows why removing three weeks of observations raised an overall percentage.
- [Review Compass](https://github.com/TheThunda01/review-compass/blob/main/examples/sample-plan.md) walks through a review question, eligibility criteria and a draft search.
- [Pasilla expression QC](https://github.com/TheThunda01/pasilla-expression-qc) shows how leaving out one sample changes an RNA sequencing plot.
- [Nature's Perfume Lab](https://github.com/TheThunda01/natures-perfume-lab#try-the-explorer) follows ten carbon labels through three molecular drawings.

[Methods and standards](PORTFOLIO_STANDARDS.md) · [Sources](REFERENCES.md) · [Maintenance](MAINTENANCE.md) · [Current work and next question](PORTFOLIO_PLAN.md#next-direction-mapk-measurement-selection)
