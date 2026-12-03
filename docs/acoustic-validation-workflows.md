# Acoustic validation workflows

The acoustic workflows have two execution roles.

## Pull-request smoke validation

The pull-request path is deliberately bounded:

- `ob1-frequency-response.yml` builds the pinned acoustic environment, generates the reference and reduced-height OB-1 fixtures, audits their BEM source spaces, solves two representative frequencies (200 and 250 Hz) for each geometry, and compares the sampled complex fields.
- `pulsating-sphere.yml` remains a separate analytical calibration regression when its own source, environment or workflow inputs change.

The OB-1 smoke workflow watches Python source files in the geometry, BEM-import and pressure-field validation directories, the acoustic container inputs, and its own workflow definition. Documentation-only changes do not start acoustic solves.

## Deliberate full investigations

The following workflows are dispatched manually on the branch containing the investigation to be evaluated:

- `ob1-frequency-domain-probe.yml`: the 41-frequency reference-versus-height-perturbation comparison.
- `ob1-frequency-mesh-resolution.yml`: the six-sweep reference/reduced × 25/20/16 mm resolution study.
- `ob1-frequency-mesh-construction.yml`: the four-sweep reference/reduced × independent/paired construction study.
- `open-baffle-geometry.yml`: the extended geometry, topology, import, tolerance and mesh diagnostics.

These workflows retain their full matrices and artifact outputs. They are not routine pull-request checks. Dispatch them when the investigation requires that evidence, rather than running the entire numerical study for every code or documentation change.

## Trigger rationale

The full-investigation workflows use `workflow_dispatch` only. Removing feature-branch `push` triggers avoids running the same matrix once for a branch push and again for its pull request. Removing their `pull_request` triggers keeps routine review cost bounded. The full workflows remain available for deliberate runs on a selected branch.

This tiering does not claim that the smoke test validates the full frequency response, mesh sensitivity, mesh-construction sensitivity, or every comparator. Those remain the purpose of the manually dispatched investigations. A change affecting a full-study comparator or interpretation should receive the corresponding targeted full run when that evidence is needed for review.


## Adoption status

This execution arrangement is implemented on `main` by PR #38 (merged 2026-12-03). It is an operational CI-cost policy, not a claim that smoke validation substitutes for full investigative evidence.