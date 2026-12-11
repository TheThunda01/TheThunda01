# Brandon J. Huynh, MPH

I’m a public health researcher and molecular laboratory scientist with a background in chemistry, epidemiology, and biostatistics. I study how missing records, measurement choices and model assumptions change what we can conclude from data.

[All projects](PROJECT_GUIDE.md) · [Public health writing](https://publichealthpost.org/disease/ais-least-glamorous-job/) · [LinkedIn](https://www.linkedin.com/in/brandon-huynh-mph-0326b7319/)

| Start here | Try it | Follow the evidence |
| --- | --- | --- |
| Public health | [Compare dengue reporting in Colombia](https://thethunda01.github.io/colombia-dengue-atlas/) | [See how three weeks change a CDC estimate](https://github.com/TheThunda01/surveillance-data-quality/blob/main/results_public/report.md) |
| Computational modeling | [Compare two fits to the same enzyme data](https://github.com/TheThunda01/enzyme-kinetics-workbench/blob/main/docs/profile-explorer.md) | [Explore four sampling rules for fluorescence data](https://thethunda01.github.io/gfp-active-learning/) |
| Research software | [Find the missing source in row 6 of the EvidenceTrail demo](https://thethunda01.github.io/evidencetrail/) | [Plan a review with Review Compass](https://github.com/TheThunda01/review-compass) |

## Why is Bogotá hatched on the dengue map?

In 2019, Colombia’s public surveillance data recorded **4,980 dengue cases in Antioquia**, with records in all 52 weeks. The same source has **no dengue records for Bogotá in any of those weeks**. Bogotá’s case count is unknown. I used hatching in the Colombia Dengue Surveillance Atlas so a reader could see that gap on the map.

[Explore Antioquia in 2019](https://thethunda01.github.io/colombia-dengue-atlas/explore.html?department=05&event=210&start=2019&end=2019&first=1&last=52&metric=rate) · [Compare Bogotá for the same weeks](https://thethunda01.github.io/colombia-dengue-atlas/explore.html?department=11&event=210&start=2019&end=2019&first=1&last=52&metric=rate) · [Guía en español](https://thethunda01.github.io/colombia-dengue-atlas/es.html)

![Weekly dengue counts in 2019. Antioquia recorded 4,980 cases across 52 weeks. Counts peaked at 155 in weeks 23 and 27. Hatching marks all 52 weeks for Bogotá, whose count is unknown.](docs/images/dengue-reporting-coverage.png)

Each bar sums one week of published counts from Colombia’s National Institute of Health. A week with records can still miss cases. The Atlas lets you inspect weekly coverage, the population denominator, and the values behind the map. [Weekly source data](https://github.com/TheThunda01/colombia-dengue-atlas/blob/v1.1.0/data/processed/surveillance_weekly.csv) · [Data attribution and terms](https://github.com/TheThunda01/colombia-dengue-atlas/blob/v1.1.0/DATA_LICENSE.md) · [Download the department totals](https://raw.githubusercontent.com/TheThunda01/colombia-dengue-atlas/v1.1.0/data/processed/map_comparison.csv)

## When a prediction fell short

I expected a rule that combined uncertainty and diversity to help most on the more distant green fluorescent protein (GFP) variants. I compared it with random selection using four starting samples from archived brightness measurements. Two comparisons favored my prediction and two went the other way. On average, the combined rule helped more on the local variants.

![Difference in the combined rule’s benefit on distant versus local variants, in root mean squared error units. Seed 11, +0.005. Seed 29, −0.079. Seed 47, +0.054. Seed 83, −0.097.](docs/images/gfp-distance-contrast.png)

All four comparisons reused the same evaluation measurements. I followed up with a narrower question. Did the first screening step exclude records the diversity-only rule would have chosen? Across the four runs, just **4 to 15 of its 64 choices** reached the shortlist. Even in the run that kept only four, the combined rule had slightly lower error on the more mutated examples than the diversity-only rule after the first batch. [Read the shortlist case study](https://github.com/TheThunda01/gfp-active-learning/tree/main/experiments/shortlist_review) · [Explore the four rules](https://thethunda01.github.io/gfp-active-learning/) · [Data for the figure above](https://github.com/TheThunda01/gfp-active-learning/blob/4b27c32047288e32a647e2e8b411f3b272d6113c/experiments/uncertainty_ablation/results/distance_benefit_contrast.csv)

## More of my work

In the first chapter of *Beyond the Bug*, I look at what happens to a global surveillance count when more countries take part. [Read “Who contributed to the count?”](https://thethunda01.github.io/beyond-the-bug/chapters/reporting.html)

[See how one sample changes an RNA-seq plot](https://github.com/TheThunda01/pasilla-expression-qc) · [Explore plant aroma chemistry](https://github.com/TheThunda01/natures-perfume-lab) · [Read about the next proposed simulation](PORTFOLIO_PLAN.md#next-direction-mapk-measurement-selection)

I use attributed public data and labeled simulations. Each repository describes its inputs, the checks I used, and the limits of its conclusions. [Methods and standards](PORTFOLIO_STANDARDS.md) · [Glossary](docs/glossary.md) · [Sources](REFERENCES.md) · [Maintenance](MAINTENANCE.md)
