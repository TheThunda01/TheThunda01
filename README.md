# Brandon J. Huynh, MPH

I’m a public health researcher and molecular laboratory scientist with a background in chemistry, epidemiology, and biostatistics. I’m interested in the choices that shape a result, from how we show missing weeks on a dengue map to which measurements we use to fit an enzyme curve.

[Explore the dengue atlas](https://thethunda01.github.io/colombia-dengue-atlas/) · [Browse my projects](PROJECT_GUIDE.md) · [Read my public health writing](https://publichealthpost.org/disease/ais-least-glamorous-job/) · [Connect on LinkedIn](https://www.linkedin.com/in/brandon-huynh-mph-0326b7319/)

## Why is Bogotá hatched on the dengue map?

In 2019, Colombia’s public surveillance data recorded **4,980 dengue cases in Antioquia**, with records in all 52 weeks. The same source has **no dengue records for Bogotá in any of those weeks**. Bogotá’s case count is unknown. I used hatching in the Colombia Dengue Surveillance Atlas so a reader could see that gap on the map.

[Explore Antioquia in 2019](https://thethunda01.github.io/colombia-dengue-atlas/explore.html?department=05&event=210&start=2019&end=2019&first=1&last=52&metric=rate) · [Compare Bogotá for the same weeks](https://thethunda01.github.io/colombia-dengue-atlas/explore.html?department=11&event=210&start=2019&end=2019&first=1&last=52&metric=rate) · [Guía en español](https://thethunda01.github.io/colombia-dengue-atlas/es.html)

![Weekly dengue counts in 2019. Antioquia recorded 4,980 cases across 52 weeks. Counts peaked at 155 in weeks 23 and 27. Hatching marks all 52 weeks for Bogotá, whose count is unknown.](docs/images/dengue-reporting-coverage.png)

Each bar sums one week of published counts from Colombia’s National Institute of Health. A week with records can still miss cases. The Atlas lets you inspect weekly coverage, the population denominator, and the values behind the map. [Weekly source data](https://github.com/TheThunda01/colombia-dengue-atlas/blob/v1.1.0/data/processed/surveillance_weekly.csv) · [Data attribution and terms](https://github.com/TheThunda01/colombia-dengue-atlas/blob/v1.1.0/DATA_LICENSE.md) · [Download the department totals](https://raw.githubusercontent.com/TheThunda01/colombia-dengue-atlas/v1.1.0/data/processed/map_comparison.csv)

## Explore another question

| Question | Where to start |
| --- | --- |
| How does a surveillance trend change when you leave out the most recent weeks? | [Inspect the CDC data audit](https://github.com/TheThunda01/surveillance-data-quality/blob/main/results_public/report.md) |
| Can two reviewers trace a disagreement to its source? | [Compare two synthetic extraction tables in EvidenceTrail](https://thethunda01.github.io/evidencetrail/) |
| Did a more selective sampling rule improve GFP predictions? | [Read how four selection rules compared](https://github.com/TheThunda01/gfp-active-learning/blob/main/experiments/uncertainty_ablation/results/report.md) |
| How much can one RNA-seq sample change the picture? | [See what changed when each sample was left out](https://github.com/TheThunda01/pasilla-expression-qc/blob/main/results/leave_one_out_stability.csv) |
| How well does a fitted curve pin down an enzyme’s parameters? | [Compare the full and reduced concentration ranges](https://github.com/TheThunda01/enzyme-kinetics-workbench/blob/main/docs/profile-explorer.md) |

## When a prediction fell short

I expected a rule that combined uncertainty and diversity to help most on the more distant green fluorescent protein (GFP) variants. I compared it with random selection using four starting samples from archived brightness measurements. Two comparisons favored my prediction and two went the other way. On average, the combined rule helped more on the local variants.

![Difference in the combined rule’s benefit on distant versus local variants, in RMSE units. Seed 11, +0.005. Seed 29, −0.079. Seed 47, +0.054. Seed 83, −0.097.](docs/images/gfp-distance-contrast.png)

All four comparisons reused the same evaluation measurements. I followed up with a narrower question. Did the first screening step exclude records the diversity-only rule would have chosen? Across the four runs, just **4 to 15 of its 64 choices** reached the shortlist. The run that kept only four still gave the combined rule slightly lower error on the more mutated examples after the first batch. [Read the shortlist case study](https://github.com/TheThunda01/gfp-active-learning/tree/main/experiments/shortlist_review) · [Explore the four rules](https://thethunda01.github.io/gfp-active-learning/) · [Data for the figure above](https://github.com/TheThunda01/gfp-active-learning/blob/4b27c32047288e32a647e2e8b411f3b272d6113c/experiments/uncertainty_ablation/results/distance_benefit_contrast.csv)

## More of my work

In the first chapter of *Beyond the Bug*, I look at what happens to a global surveillance count when more countries take part. [Read “Who contributed to the count?”](https://thethunda01.github.io/beyond-the-bug/chapters/reporting.html)

The [project guide](PROJECT_GUIDE.md) also covers my MAPK signaling simulation and Nature’s Perfume Lab, a visual introduction to plant aroma chemistry. [See what I’m investigating next](PORTFOLIO_PLAN.md)

I developed these projects with AI assistance. I use attributed public data and labeled simulations. Each repository describes its inputs, the checks I used, and the limits of its conclusions. [Methods and standards](PORTFOLIO_STANDARDS.md) · [Glossary](docs/glossary.md) · [Sources](REFERENCES.md) · [Maintenance](MAINTENANCE.md)
