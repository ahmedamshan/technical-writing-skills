# Changelog

All notable changes to the skills in this repository. Versions follow [Semantic Versioning](https://semver.org/): a change to a skill's output contract or ledger format is a major version.

## [Unreleased]

### Added

- Website and PDF versions of the golden example, built from its DITA topics with DITA Open Toolkit and published with GitHub Actions. The skill itself hasn't changed.

## [1.0.0] - 2026-12-06

### Added

- `verified-feature-docs` skill: eight-step workflow from ticket, acceptance criteria and code to DITA topics, verification ledger and review package.
- References for scoping, evidence and the ledger, DITA authoring, terminology, the quality rubric and the review package.
- Concept, task, reference, ledger and review-package templates.
- `check_dita.py` and `check_ledger.py`, standard library only.
- Fictional golden example (Harbor WMS hold reasons) with a ticket-versus-code conflict, an unverified claim and an excluded criterion.
- Three test cases in the `claude plugin eval` layout.
- Repository validator, unit tests and GitHub Actions workflow.
