# Rancher Manager feature analysis

A product-level inventory of Rancher Manager, built from the backend (`rancher/`, Go) and the UI (`dashboard/`, Vue/TypeScript). It is meant for two uses: as the feature list for the product, and as the checklist for checking test coverage.

The analysis is static. Nothing in `rancher/` or `dashboard/` was modified, and no tests were run.

## Files

| File | Contents |
|---|---|
| [`feature-catalog.md`](feature-catalog.md) | The main document. 93 features in 14 categories. Each feature lists backend code, UI code, gating feature flags, dependencies, and the backend and UI e2e tests that exist today. It also has a flags table, a gaps list and an appendix of unmapped code. |
| [`diagrams.md`](diagrams.md) | Mermaid diagrams: system layers, category dependencies, one feature graph per category (coloured by e2e coverage), flags to features, and the login and cluster-provisioning flows. |
| [`category-map.svg`](category-map.svg) | Standalone graphic: dependencies between categories. |
| [`coverage-by-category.svg`](coverage-by-category.svg) | Standalone graphic: e2e coverage per category. |
| [`feature-catalog.json`](feature-catalog.json) | Machine-readable catalog for tooling and coverage checks. |
| `scripts/` | Generators: `catalog.py` holds the hand-written category and feature definitions, and `build.py` builds all the outputs. |

## Categories

Platform & Administration, Authentication & Identity, Authorization & Access Control, Multi-cluster Management, Cluster Provisioning, Cluster Day-2 Operations, Cluster Explorer & Kubernetes Resources, Projects Namespaces & Quotas, Apps Charts & Extensions, Continuous Delivery (Fleet), Observability & Security Add-ons, APIs & Developer Interfaces, Prime & Enterprise, and Install, Upgrade & Distribution.

## Coverage summary

| Coverage | Features |
|---|---|
| Backend e2e and UI e2e | 57 |
| Backend e2e only | 23 |
| UI e2e (Cypress) only | 7 |
| No e2e found | 6 |

The features with no e2e coverage are listed in the "Gaps" section of the catalog. Recommendations for closing gaps are in [`../test-analysis/recommendations.md`](../test-analysis/recommendations.md).

## How to read the catalog

- Backend paths are relative to `rancher/`. UI paths are relative to `dashboard/`. Cypress specs are relative to `dashboard/cypress/e2e/tests/`.
- Backend test areas (such as `provisioning-core`) refer to the classification in [`../test-analysis/tests-classification.md`](../test-analysis/tests-classification.md).
- Every code path in the catalog was checked against the filesystem. The `be_missing` and `ui_missing` fields in the JSON are empty.

## Method and limits

- Features, categories, dependencies and flag assignments were written by hand from reading the code. They are a judgment, not a derived fact.
- The links from features to tests are also hand-made, so verify a "covered" rating before relying on it. Coverage means an e2e test exercises the area, not that its behaviour is fully asserted.
- The appendix lists backend packages and UI entries that no feature references. Most are shared infrastructure, generated code or types. Check it if you suspect a missing feature.
- The catalog reads the test classification from `../test-analysis/`, so regenerate that first if the tests change.

## Regenerating

`build.py` takes the directory that contains the `rancher/` workspace folder, and the output directory. From the workspace folder:

```bash
python3 rancher-analysis/scripts/build.py .. rancher-analysis
```

It prints the number of missing paths and unmapped items, so check that `PROBLEMS` is 0.
