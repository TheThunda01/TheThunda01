# Keeping the projects useful

Use the [project guide](PROJECT_GUIDE.md) to find the relevant result. When checking a claim, record the source revision, the calculation and any limits on reproducing it.

## When a problem is reported

Capture the project revision, command, dependency versions, input schema, expected behavior, and actual behavior. Use a small shareable example where possible. Do not post confidential records or credentials in a public issue. Reproduce the problem before changing the analysis, add a regression check when it protects meaningful behavior, and document any effect on existing results.

## Before changing dependencies or data

Keep the previous reference outputs and source fingerprints. Rebuild in a clean environment, run the existing checks, and inspect differences in numerical results rather than assuming that a successful install proves equivalence. A source URL that now returns a different file is a new input revision, not a reason to silently replace the old checksum.

## Reproducing the archived model results

The three comparisons below used Python 3.12.16, NumPy 2.3.5 and scikit-learn 1.8.0 on macOS arm64. Each repository keeps the archived values and the original comparison tolerances. The cause of the platform differences remains unresolved.

| Project | Passing workflow | What changed in the Apple Silicon rerun |
| --- | --- | --- |
| [GFP active learning](https://github.com/TheThunda01/gfp-active-learning/blob/main/README.md#quick-start) | [Linux](https://github.com/TheThunda01/gfp-active-learning/actions/runs/48928238949) | The first recorded error was 0.798622. The rerun gave 0.798732. The [first-batch replay](https://github.com/TheThunda01/gfp-active-learning/tree/main/experiments/shortlist_review) matched both selection orders for two of four seeds. |
| [Cell-feature model validation](https://github.com/TheThunda01/cell-feature-model-validation/blob/main/docs/verification.md#platform-comparison) | [Linux](https://github.com/TheThunda01/cell-feature-model-validation/actions/runs/48930342603) | Sixteen values differed across three random forest tables. The six selected cutoffs and six holdout rows agreed. |
| [Molecular solubility benchmark](https://github.com/TheThunda01/molecular-solubility-benchmark/blob/main/docs/verification.md#platform-comparison) | [Linux and Windows](https://github.com/TheThunda01/molecular-solubility-benchmark/actions/runs/48929847281) | The saved predictions passed the score checks. A fresh fit produced different results for three of the six model and partition combinations. |

When a comparison fails, keep the new output separate and report the differing rows. Checking the arithmetic in an existing file and reproducing it from a new fit answer different questions.

## Automated checks and suggested manual reviews

The [published guide workflow](.github/workflows/portfolio.yml) is scheduled for Mondays at 09:23 UTC. It can also run manually or when the files listed in the workflow change on `main`. It checks the [14 projects in the manifest](portfolio.json). The [documentation tests](.github/workflows/docs-checker.yml) run on pushes and pull requests.

The following reviews are manual suggestions.

| Trigger | Work to do | Record to keep |
| --- | --- | --- |
| Before sharing or using a project | Run its quick start and tests; read the practical-use boundary | Revision, environment, outcome, unresolved issues |
| Monthly while actively developing | Triage reported problems and review the next improvement | Priority, acceptance criteria, owner if one is assigned |
| Quarterly, or when the scientific question changes | Rerun the saved literature queries, check important source updates and corrections, and assess whether they change a claim or method | Search date, exact query, retrieved records, screening decisions, change rationale |
| Before a proposed research pilot | Test representative inputs and an independent operator walkthrough; decide what would invalidate a result | Pilot scope, evidence, approval responsibilities, stop conditions |

## Updating a literature review

Preserve the earlier search record. Append a new dated run with the source, exact query, filters, sort order, page limits, returned identifiers, and screening rationale. Record an inaccessible paper as inaccessible; do not infer its findings from the title. Deduplicate publication identifiers when summarizing coverage, and keep supplementary software/documentation lookups separate from publication counts.

If a later result was used to choose a model or threshold, that result is now part of development. A fresh claim about generalization needs an appropriate new evaluation. If a paper changes the interpretation without requiring a code change, update the explanation and cite the reason.

The [project-specific practical-use guides](RESEARCH_REVIEW.md) contain the next improvements and acceptance criteria. They are a working backlog, not evidence that those improvements have been implemented.

## Historical portfolio branch

`portfolio/computational-biology-2026-10` preserves the early four-project layout. Those projects now have newer standalone repositories linked from the profile. Keep the branch as historical context; do not merge its older layout into the current profile. The [project guide](PROJECT_GUIDE.md) lists the current collection, including the Atlas and book outside the [shared manifest](portfolio.json).

## Platform checks

Use a fresh Windows checkout as well as Linux CI when changing byte-level input checks or report writers. Files protected by a checksum need an explicit Git line-ending policy. Write generated text as UTF-8. Tests that specifically require symbolic links should report a clear capability skip when Windows cannot create them, while ordinary file-protection assertions still run. Keep a CI job that exercises the link-specific tests.


## Portfolio navigation

Offer direct links to the Atlas comparison, the surveillance audit, the reviewer demo and the enzyme workbench. Link each featured result to its data. The complete inventory belongs in [PROJECT_GUIDE.md](PROJECT_GUIDE.md); implemented scope and future work belong in [PORTFOLIO_PLAN.md](PORTFOLIO_PLAN.md). Keep those pages and the profile pins aligned when a project's role changes.

The modeling studies can be read in order from enzyme kinetics to the completed GFP study and then MAPK. They use separate datasets. Review Compass has a sample plan linked from the profile’s research software section.

### Repository descriptions, demo links, and topics

Keep each About description focused on what a visitor can use today. When a public demo exists, put it in the Website field and test the link from a signed-out browser. Use specific topics for the subject and methods. GitHub stores these fields separately from the README. [Repository settings](https://cli.github.com/manual/gh_repo_edit) · [Profile pins](https://docs.github.com/en/account-and-profile/how-tos/profile-customization/pinning-items-to-your-profile)

### Rebuild the dengue chart

The figure uses weekly counts for event 210 in 2019 from the [Atlas v1.1.0 weekly table](https://github.com/TheThunda01/colombia-dengue-atlas/blob/v1.1.0/data/processed/surveillance_weekly.csv). It shows missing weeks explicitly. To regenerate it, use the Atlas checkout alongside the profile repository and run the following command with Matplotlib installed.

```bash
python scripts/plot_dengue_coverage.py ../colombia-dengue-atlas/data/processed/surveillance_weekly.csv docs/images/dengue-reporting-coverage.png
```

### Rebuild the GFP chart

The chart shows the four recorded contrasts in the [GFP study at the figure’s source revision](https://github.com/TheThunda01/gfp-active-learning/blob/4b27c32047288e32a647e2e8b411f3b272d6113c/experiments/uncertainty_ablation/results/distance_benefit_contrast.csv). Each contrast measures the combined rule’s improvement over random selection on the distant examples minus its improvement on the local examples. The unit is root mean squared error (RMSE) on the study’s fluorescence scale.

With Matplotlib installed and the study checked out alongside this repository at that revision, run the following command from the profile repository. If the study changes, update the source revision, figure, alt text, and interpretation together.

```bash
python scripts/plot_gfp_contrast.py ../gfp-active-learning/experiments/uncertainty_ablation/results/distance_benefit_contrast.csv docs/images/gfp-distance-contrast.png
```

## Review records

These records describe their stated revisions and dates. They are historical evidence, not live status dashboards.

| Record | Scope |
| --- | --- |
| [Portfolio story, 27 October](docs/review-2026-10-27-story.md) | Profile hierarchy, complete project guide, roadmap, and project navigation |
| [Toolkit update, 27 October](docs/toolkit-strengthening-2026-10-27.md) | Model comparisons, interactive explorers, and editable workflows |
| [Maintenance review, 26 October](docs/review-2026-10-26.md) | Accuracy and reproducibility checks |
| [Writing review, 26 October](docs/writing-review-2026-10-26.md) | Editorial revisions based on Writing in the Sciences |
| [Scientific and editorial review, 21 October](docs/review-2026-10-21.md) | Dated scientific and documentation checks |
| [Earlier review, 20 October](docs/review-2026-10-20.md) | Earlier collection-wide review |
| [Research review](RESEARCH_REVIEW.md) and [verification update](VERIFICATION_REVIEW.md) | Original ten-project review history |
| [Systems and cellular expansion](PROJECT_EXPANSION.md) | Dated thirteen-project collection and three-project expansion |

The [references](REFERENCES.md), [source audit](docs/reference-audit.json), and [formula-rendering record](docs/math-rendering-checks.json) retain their detailed evidence and access limits.
