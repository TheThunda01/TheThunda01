# Keeping the projects useful

Use the [project guide](PROJECT_GUIDE.md) to find the relevant result. When checking a claim, record the source revision, the calculation and any limits on reproducing it.

## When a problem is reported

Capture the project revision, command, dependency versions, input schema, expected behavior, and actual behavior. Use a small shareable example where possible. Do not post confidential records or credentials in a public issue. Reproduce the problem before changing the analysis, add a regression check when it protects meaningful behavior, and document any effect on existing results.

## Before changing dependencies or data

Keep the previous reference outputs and source fingerprints. Rebuild in a clean environment, run the existing checks, and inspect differences in numerical results rather than assuming that a successful install proves equivalence. A source URL that now returns a different file is a new input revision, not a reason to silently replace the old checksum.

## Reproducing the archived model results

The standard Mac install and a source build of the same scikit-learn release gave different results. **All three projects reproduced their archived numerical summaries on this Mac with floating-point contraction disabled.** The solubility benchmark also reconstructs the original validation folds independently of the recorded rows. The original data, scores and tolerances are unchanged.

| Project | Standard install on Apple Silicon | Reproduction using the checked setup |
| --- | --- | --- |
| [GFP active learning](https://github.com/TheThunda01/gfp-active-learning/blob/main/README.md#quick-start) | The first curve error was 0.798732. The [shortlist audit](https://github.com/TheThunda01/gfp-active-learning/tree/main/experiments/shortlist_review) matched both archived orders for two of four seeds. | The first error was 0.798622. Six CSVs matched, the 9,600 final predictions passed the 16-row metric check and the first selection orders matched for all four seeds. |
| [Cell-feature model validation](https://github.com/TheThunda01/cell-feature-model-validation/blob/main/docs/verification.md#platform-comparison) | Sixteen values differed across three random forest tables. The six selected cutoffs and six holdout rows agreed. | Nine CSV tables and two JSON files matched within tolerance. The [cutoff comparison](https://github.com/TheThunda01/cell-feature-model-validation/blob/main/docs/cutoff-comparison.md) includes ties and a fixed 0.50 reference. |
| [Molecular solubility benchmark](https://github.com/TheThunda01/molecular-solubility-benchmark/blob/main/docs/verification.md#reconstructing-the-original-folds) | The folds and ridge results matched. The two forest test scores and forest validation scores differed. | Regenerating the folds and replaying the archived rows each recovered all 16 training candidates, all six test rows and the selected settings. |

### Tested Mac setup

These checks used macOS arm64, Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and scikit-learn 1.8.0. The machine had Apple Clang 21.0.0 and uv 0.13.14. Two isolated builds used the same [scikit-learn source release](https://pypi.org/project/scikit-learn/1.8.0/#files) with `-ffp-contract=on` or `-ffp-contract=off` for C and C++. The first reproduced the observed random forest differences. The second matched the archived forest results. A new installation with the setting disabled repeated the successful comparisons.

[Clang’s floating-point options](https://clang.llvm.org/docs/UsersManual.html) control whether arithmetic operations can be fused, which can change intermediate rounding. The comparison establishes sensitivity to this setting on the tested machine. It does not identify the original wheel’s compiler options, establish which rounding is preferable or guarantee results on other systems.

To repeat the check on a Mac with a working C and C++ toolchain and [uv](https://docs.astral.sh/uv/reference/cli/), start in a fresh checkout of the project with no existing `.venv`. The flags apply to the build command only. Using a prebuilt scikit-learn package skips this compilation step.

```sh
uv venv --python 3.12.16 .venv
CFLAGS="-ffp-contract=off" CXXFLAGS="-ffp-contract=off" \
  uv pip install --python .venv/bin/python --no-cache \
  --no-binary scikit-learn -Ccompile-args=-j3 -r requirements.txt
uv pip check --python .venv/bin/python
source .venv/bin/activate
python -m unittest discover -s tests -v
```

Use the full comparison commands in the [GFP](https://github.com/TheThunda01/gfp-active-learning#quick-start) or [cell-feature](https://github.com/TheThunda01/cell-feature-model-validation#quick-start) guide. For solubility, test whether the environment regenerates the original folds, then check the archived design separately.

```sh
python scripts/check_reproduction.py --require-regenerated-folds
python scripts/check_reproduction.py --recorded-folds
```

**Reconstructing the validation sets.** Before the [ordering change](https://github.com/TheThunda01/molecular-solubility-benchmark/commit/b4db19ce8c03ec761c59cdb0c5a12d37b1d4a78f), the Mac test changed all five identity-grouped validation sets and three of five scaffold-grouped sets. In the scaffold split, 67 of 902 training rows moved and ridge selected 100. The current implementation specifies how to order equal-sized groups before assigning them to folds. It reconstructs all 2,256 assignment rows byte for byte, including all ten validation fingerprints. The scaffold ridge penalty returned to 10, with test root mean squared error 1.250412. [Review the method and platform comparison](https://github.com/TheThunda01/molecular-solubility-benchmark/blob/main/docs/verification.md#reconstructing-the-original-folds)

**Replaying the recorded design.** The second command verifies and reuses the [original assignment rows](https://github.com/TheThunda01/molecular-solubility-benchmark/blob/main/audit/assignments.csv) before recomputing the search and fitting the models. Both commands passed with the controlled build. The [Ubuntu and Windows runs](https://github.com/TheThunda01/molecular-solubility-benchmark/actions/runs/50906465588) also passed. The distinction between compiler sensitivity in the forests and fold allocation in ridge matters when diagnosing differences.

The [separate test on 317 compounds without rings](https://github.com/TheThunda01/molecular-solubility-benchmark#how-well-do-models-trained-on-ring-structures-predict-acyclic-solubility) recovered the two partitions, selected settings and [nine saved scores](https://github.com/TheThunda01/molecular-solubility-benchmark/blob/main/examples/acyclic-holdout/scores.json). New runs save fingerprints for the five inner validation folds. The original example did not record them, so the earlier fold membership cannot be confirmed.

Fold membership also differed between GitHub runs of the original benchmark. One [Linux run](https://github.com/TheThunda01/molecular-solubility-benchmark/actions/runs/48938119086/job/150516280470) regenerated every fold. In later [Linux](https://github.com/TheThunda01/molecular-solubility-benchmark/actions/runs/48938431081/job/150517291178) and [Windows](https://github.com/TheThunda01/molecular-solubility-benchmark/actions/runs/48938431081/job/150517291060) jobs, all five identity-grouped validation sets changed but the selected settings and test scores still matched. Both jobs passed the complete recorded replay. These runs used the earlier allocation method. Use the [current regeneration test](https://github.com/TheThunda01/molecular-solubility-benchmark/blob/main/tests/test_group_order.py) to check the explicit ordering rules.

Keep any failed comparison alongside the successful one. Checking saved predictions, replaying a fixed validation design and reconstructing the design from scratch answer different questions.

## Verifying the Pasilla samples

Use the [sample comparison](https://github.com/TheThunda01/pasilla-expression-qc/blob/main/docs/sample-reconciliation.md) to distinguish the experiment, package and archive. The seven column links were checked against reprocessed gene counts before comparing totals. The three single-read totals agree. The [paired files](https://github.com/TheThunda01/pasilla-expression-qc/blob/main/docs/sample-reconciliation.md#verifying-the-paired-files) contain 47,536,551 pairs, 92,753 more than the package lists. The published package history gives no calculation that explains the difference.

Use the original annotation to reproduce package results and the recount to describe the archived runs. Keep the [profile and file checks](https://github.com/TheThunda01/pasilla-expression-qc/blob/main/docs/sample-reconciliation.md#reproduce-the-comparison) separate from tests of the normalization and plotting code.

## Automated checks and suggested manual reviews

The [published guide workflow](.github/workflows/portfolio.yml) is scheduled for Mondays at 09:23 UTC. It can also run manually or when the files listed in the workflow change on `main`. It follows local Markdown links and links to current project files across the profile and [all 16 projects](portfolio.json). It also checks the guide structure and source records of the 14 research demonstrations. Links to old revisions, workflow runs, external sources and live sites need separate checks. The [documentation tests](.github/workflows/docs-checker.yml) run on pushes and pull requests.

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

`portfolio/computational-biology-2026-10` preserves the early four-project layout. Those projects now have newer standalone repositories linked from the profile. Keep the branch as historical context; do not merge its older layout into the current profile. The [project guide](PROJECT_GUIDE.md) lists the current collection, including the Atlas and book listed as companions in the [shared manifest](portfolio.json).

## Platform checks

Use a fresh Windows checkout as well as Linux CI when changing byte-level input checks or report writers. Files protected by a checksum need an explicit Git line-ending policy. Write generated text as UTF-8. Tests that specifically require symbolic links should report a clear capability skip when Windows cannot create them, while ordinary file-protection assertions still run. Keep a CI job that exercises the link-specific tests.


## Portfolio navigation

Offer direct links to the Atlas comparison, the surveillance audit, the EvidenceTrail demo and the modeling studies. Link each featured result to its data. The complete inventory belongs in [PROJECT_GUIDE.md](PROJECT_GUIDE.md); implemented scope and future work belong in [PORTFOLIO_PLAN.md](PORTFOLIO_PLAN.md). Keep those pages and the profile pins aligned when a project's role changes.

The modeling studies can be read in order from enzyme kinetics to the completed GFP study and then MAPK. They use separate datasets. The [Review Compass examples](https://github.com/TheThunda01/review-compass#one-topic-four-review-questions) compare four ways to ask a review question.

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
