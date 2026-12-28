# Technical writing skills for Claude

Claude skills for documentation teams that use AI to draft and humans to guarantee quality.

The first skill, **verified-feature-docs**, turns a feature ticket, its acceptance criteria and the code change behind it into review-ready DITA topics, together with a **verification ledger** that traces every claim to evidence and an **open-items list** for the writer and product manager.

It packages the workflow I used in production to document two enterprise products, an ERP system and a warehouse-management system: ground the AI in the ticket, acceptance criteria, pull request and code; make every draft prove its claims; and give the reviewer everything needed to approve quickly.

## Why this exists

AI makes drafting fast. It also makes it easy to publish a fluent topic with one invented setting in it. When docs feed AI answers for customers, that one wrong sentence keeps getting repeated.

This skill treats the draft as only half the deliverable. The other half is the evidence:

- **Every claim is traced.** A label, default, limit, permission or behavior links to the code, test, acceptance criterion or SME that proves it.
- **Uncertainty stays visible.** Conflicts and gaps become DITA `<draft-comment>` markers and open items, never confident guesses. Publishing pipelines drop draft comments, so they can't leak.
- **Omissions are decisions.** Internal details such as telemetry are recorded as `excluded`, with a reason, so reviewers can tell a choice from an oversight.
- **The writer stays the quality gate.** The output is "ready for review", never "final".

## How it works

```mermaid
flowchart LR
    A[Ticket + ACs] --> C[Scope and evidence]
    B[PR, code, tests] --> C
    D[Existing docs] --> E[Term map]
    C --> F[Draft DITA topics]
    E --> F
    F --> G[Verification ledger]
    G --> H{Automated checks}
    H -->|pass| I[Review package]
    H -->|fail| F
    I --> J[Writer and PM review]
    J -->|corrections| K[Golden examples and rubric]
```

| Step | Output |
| --- | --- |
| 1. Scope the change | User-facing summary; numbered ACs; doc impact |
| 2. Collect evidence | Labels, defaults, limits and scope from code and tests |
| 3. Map terminology | Engineering terms to customer terms |
| 4. Plan topics | Concept, task and reference topics; new versus updated |
| 5. Draft | DITA topics with draft comments on anything unproven |
| 6. Build the ledger | One row per claim, with evidence and status |
| 7. Self-check | `check_dita.py`, `check_ledger.py`, 12-point rubric |
| 8. Review package | Open items first, AC coverage, before-and-after edits |

## What's in the repository

```
skills/verified-feature-docs/
├── SKILL.md                    # Workflow, principles, output contract
├── references/                 # Loaded only when a step needs them
│   ├── workflow.md             # Scoping, reading code as a writer, update vs create
│   ├── evidence-and-ledger.md  # Evidence types, ledger format, open items
│   ├── dita-authoring.md       # Topic types, short descriptions, markup, AI-ready writing
│   ├── terminology.md          # Engineering-to-customer term maps
│   ├── quality-rubric.md       # 12 criteria, pass / minor / fail
│   └── review-package.md       # What reviewers read first
├── assets/templates/           # Concept, task, reference, ledger, review package
├── scripts/
│   ├── check_dita.py           # Structure, task rules, markup, style, retrieval, draft comments
│   └── check_ledger.py         # Ledger validity; links to topics and review package
├── examples/golden/            # Complete fictional worked example, input and output
└── evals/                      # Test cases: conflict handling, ticket-only drafts, reviewing a draft
scripts/validate_skills.py      # Front matter, size and link checks for every skill
tests/test_checkers.py          # Unit tests for both checkers
site/                           # Styles and build script for the example's website and PDF
.github/workflows/validate.yml  # CI: runs the checks, and builds and publishes the example
```

## The golden example

`skills/verified-feature-docs/examples/golden/` documents a fictional warehouse feature, "hold reasons", end to end. It includes three deliberate traps:

| Trap | What the skill does |
| --- | --- |
| The ticket says 50 characters; the code says 40 | Topic follows the code; conflict becomes open item L-03 |
| The ticket promises hold history; the PR doesn't include it | Claim marked unverified with a draft comment (L-09) |
| An acceptance criterion is internal telemetry | Excluded on purpose with a reason (L-15) |

**Read the topics:** [website](https://ahmedamshan.github.io/technical-writing-skills/) or [PDF](https://ahmedamshan.github.io/technical-writing-skills/hold-reasons.pdf). Both are built from the same DITA source, and the open questions are highlighted.

To see what a reviewer gets, start with `output/review-package.md`.

## Install

**Claude Code:** copy the skill folder into your personal or project skills folder.

```bash
cp -R skills/verified-feature-docs ~/.claude/skills/          # personal
cp -R skills/verified-feature-docs .claude/skills/            # project
```

**Claude apps:** zip the `verified-feature-docs` folder and upload it in Claude's skills settings, where your plan allows custom skills.

Then ask for what you need, for example: "Document PROJ-1234 for the next release. The PR is #567." Connecting your issue tracker, repositories and docs project through MCP lets the skill read sources directly.

## Run the checks

Python 3.9 or later, standard library only.

```bash
python3 scripts/validate_skills.py
python3 -m unittest discover -s tests -v

cd skills/verified-feature-docs
python3 scripts/check_dita.py examples/golden/output/topics
python3 scripts/check_ledger.py examples/golden/output/ledger.md \
  --topics examples/golden/output/topics --review examples/golden/output/review-package.md
```

Use `check_dita.py --strict` as a pre-publish gate: it fails while any draft comment is still open.

## Design decisions

- **DITA `<draft-comment>` for open items.** It's standard DITA, survives editing in Oxygen and is excluded from output by default, so open questions sit in the source next to the sentence they concern.
- **Code over ticket.** Tickets describe intent; merged code describes behavior. The skill documents behavior and raises the conflict.
- **Scope is checked explicitly.** "Who and where does this apply?" is the most common way a plausible draft goes wrong, so it has its own rubric item.
- **Progressive disclosure.** SKILL.md holds the workflow; detailed guidance loads only at the step that needs it.
- **Skills as code.** Versioned, reviewed through pull requests, tested in CI and calibrated with golden examples.

## Roadmap

- Markdown and MadCap Flare output profiles
- Release-note skill that reuses the ledger
- Golden examples for API reference topics

## About

Built by [Ahmed Amshan](https://github.com/ahmedamshan), senior technical writer (DITA, API documentation, AI-assisted and agentic documentation workflows). Developed with Claude Code.

Licensed under the [MIT License](LICENSE).
