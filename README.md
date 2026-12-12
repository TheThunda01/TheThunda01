# Brandon J. Huynh, MPH

I’m a public health researcher and molecular laboratory scientist. I study how missing records, measurement choices and model assumptions change what we can conclude from data.

[Project guide](PROJECT_GUIDE.md) · [My writing in Public Health Post](https://publichealthpost.org/disease/ais-least-glamorous-job/) · [LinkedIn](https://www.linkedin.com/in/brandon-huynh-mph-0326b7319/)

## Explore the work

- **Public health** · [Compare dengue reporting in Colombia](https://thethunda01.github.io/colombia-dengue-atlas/) or [see how three weeks change a calculation from CDC data](https://github.com/TheThunda01/surveillance-data-quality#why-the-percentage-went-up).
- **Research software** · [Open EvidenceTrail](https://thethunda01.github.io/evidencetrail/) and choose **Run demo audit**. Row 6 is missing a source location. [Review Compass](https://github.com/TheThunda01/review-compass/blob/main/examples/sample-plan.md) shows how to plan a review before extraction.
- **Modeling** · [Compare two fits to the same enzyme data](https://github.com/TheThunda01/enzyme-kinetics-workbench/blob/main/docs/profile-explorer.md) or [inspect four sampling rules](https://thethunda01.github.io/gfp-active-learning/#evaluation=distant_test&sample=47) on archived fluorescence measurements.

## Why is Bogotá hatched on the dengue map?

For dengue event 210, Colombia’s [weekly surveillance table](https://github.com/TheThunda01/colombia-dengue-atlas/blob/v1.1.0/data/processed/surveillance_weekly.csv) records **4,980 cases in Antioquia** across all 52 weeks of 2019. It contains no source rows for Bogotá in those weeks. I used hatching to show that Bogotá’s count is unknown. A zero would mean the source recorded zero cases.

[View Antioquia](https://thethunda01.github.io/colombia-dengue-atlas/explore.html?department=05&event=210&start=2019&end=2019&first=1&last=52&metric=cases) · [Compare Bogotá](https://thethunda01.github.io/colombia-dengue-atlas/explore.html?department=11&event=210&start=2019&end=2019&first=1&last=52&metric=cases) · [Guía en español](https://thethunda01.github.io/colombia-dengue-atlas/es.html)

![Antioquia recorded 4,980 dengue cases in 2019. The weekly count peaked at 155 in weeks 23 and 27. Hatching marks all 52 weeks with no records for Bogotá.](docs/images/dengue-reporting-coverage.png)

Each bar sums the published municipal counts for one week. Even a week with records can miss cases. [Download the department totals](https://raw.githubusercontent.com/TheThunda01/colombia-dengue-atlas/v1.1.0/data/processed/map_comparison.csv) · [Source and reuse terms](https://github.com/TheThunda01/colombia-dengue-atlas/blob/v1.1.0/DATA_LICENSE.md)

## When a prediction fell short

I expected a rule combining uncertainty and diversity to help most on more distant green fluorescent protein (GFP) variants. I recorded that [prediction before the comparison](https://github.com/TheThunda01/gfp-active-learning/blob/main/experiments/uncertainty_ablation/PLAN.md). I compared its prediction error with random selection after 384 labels. Two starting samples favored distant variants and two favored nearby ones. **The average favored nearby variants.**

![Difference in error reduction on distant versus nearby variants, in root-mean-square error units. Seed 11, +0.005. Seed 29, −0.079. Seed 47, +0.054. Seed 83, −0.097.](docs/images/gfp-distance-contrast.png)

Values to the right of zero favor distant variants. The [four runs](https://github.com/TheThunda01/gfp-active-learning/blob/4b27c32047288e32a647e2e8b411f3b272d6113c/experiments/uncertainty_ablation/results/distance_benefit_contrast.csv) reused the same evaluation records. Their mean difference was −0.0293 in root-mean-square error units.

I then looked at **the first batch**. In [run 47](https://thethunda01.github.io/gfp-active-learning/#evaluation=distant_test&sample=47), just four of the 64 choices made by the diversity rule reached the combined rule’s shortlist. The two rules learned from different records, so the overlap alone cannot explain the difference in error. [Compare the four shortlists](https://github.com/TheThunda01/gfp-active-learning/blob/main/experiments/shortlist_review/results/seed_comparison.csv) · [Replay limits](https://github.com/TheThunda01/gfp-active-learning/tree/main/experiments/shortlist_review)

## More of my work

- [Beyond the Bug](https://thethunda01.github.io/beyond-the-bug/chapters/reporting.html) asks what a rise in the number of reporting countries can tell us about antibiotic resistance.
- [Pasilla expression QC](https://github.com/TheThunda01/pasilla-expression-qc) shows how leaving out one sample changes an RNA sequencing plot.
- [Nature’s Perfume Lab](https://github.com/TheThunda01/natures-perfume-lab#try-the-explorer) follows ten carbon labels through three molecular drawings.

[Methods and standards](PORTFOLIO_STANDARDS.md) · [Sources](REFERENCES.md) · [Maintenance](MAINTENANCE.md) · [Next proposed study](PORTFOLIO_PLAN.md#next-direction-mapk-measurement-selection)
