---
name: verified-feature-docs
description: Turn a feature ticket (Jira issue or Azure DevOps work item), its acceptance criteria and the code change behind it into review-ready DITA topics, with a verification ledger that traces every claim to evidence and an open-items list for the writer and product manager. Use this skill whenever someone asks to document a feature, write or update help topics, knowledge base articles or release notes from a ticket, user story, pull request or diff, check a documentation draft against acceptance criteria or code, or prepare docs for SME or PM review, even if they don't mention DITA or verification.
---

# Verified feature docs

Draft customer documentation for a feature from the evidence engineering already produced, and prove every sentence before a human reviews it.

The draft is not the deliverable. The deliverable is a draft **plus the evidence for it**: a reviewer should be able to see, for any sentence, where it came from and how sure we are. A fluent topic that hides one invented setting is worse than a rough topic with an honest open item, because the invented setting reaches customers and, through AI answers built on the docs, keeps reaching them.

## Principles

1. **Evidence over fluency.** Every factual claim (a label, default, limit, permission, behavior, error) must trace to a source: code, acceptance criteria, test cases, the PR, the existing docs or a named SME. If it can't, it is not stated as fact.
2. **Never invent; mark instead.** When evidence is missing or conflicts, write the best neutral wording, add a DITA `<draft-comment>` with the ledger ID, and list it as an open item. Publishing pipelines drop draft comments, so a marker can't leak to customers.
3. **Code wins over the ticket, then gets confirmed.** Tickets describe intent; merged code describes behavior. When they disagree, document the code's behavior and raise the conflict.
4. **Customer vocabulary, not engineering vocabulary.** Use the terms the product's existing docs and UI use. Engineering names (class names, internal services, "operator", "modal") stay out unless customers see them.
5. **Document what customers can see or act on.** Internal logging, telemetry, refactors and feature flags customers can't set are excluded on purpose and recorded as `excluded` in the ledger, so the omission is visibly a decision, not an oversight.
6. **The writer is the quality gate.** Prepare everything a human needs to approve fast; never present the output as published or final.

## Inputs

Gather what exists before drafting. Ask for anything essential that's missing; work with what you have otherwise and say what you lacked.

| Input | Why it matters | If missing |
| --- | --- | --- |
| Ticket: title, description, acceptance criteria (ACs) | Intent and the checklist to verify against | Required. Ask for it. |
| Code change: PR, diff, or changed files | Ground truth for behavior, labels, defaults, limits | Draft from ACs; mark behavior claims `unverified` |
| Test cases or QA notes | Best source for scope and edge cases | Note in the review package |
| Existing docs for the area | Vocabulary, structure, reuse, what to update | Search the docs repo; else ask where docs live |
| Style guide and terms list | House rules | Use `references/dita-authoring.md` defaults |
| Audience and output format | DITA (default), Markdown, or another format | Default to DITA 1.3 topics |

Tool access helps: if connectors or MCP servers give you the issue tracker, repositories or the docs project, read sources directly rather than relying on pasted summaries.

## Workflow

Follow these steps in order. Each step's detail is in the reference file named; read it when you reach that step.

1. **Scope the change.** Summarize what changed for users in 3 to 6 bullets, who it affects, and where it surfaces. List each AC with an ID (AC1, AC2...). Decide doc impact: new topics, updates to existing topics, release note only, or none. Details: `references/workflow.md`.
2. **Collect evidence.** For each AC and each user-visible behavior, find the code, test or doc that proves it. Record exact UI labels from code (resource files, form designers, templates), not from the ticket. Details: `references/evidence-and-ledger.md`.
3. **Map terminology.** Build a short engineering-to-customer term map from the existing docs and UI. Details: `references/terminology.md`.
4. **Plan topics.** Choose topic types (concept, task, reference) with one purpose each, decide what to update versus create, and where each topic sits in the map. Details: `references/dita-authoring.md`.
5. **Draft.** Start from `assets/templates/`. Write short descriptions that answer "what can I do and why" on their own, since search and AI answers often show only that. Put a `<draft-comment>` on any claim whose ledger status isn't `verified`.
6. **Build the ledger.** One row per claim, with evidence type, source and status. Use `assets/templates/ledger.md`. Details: `references/evidence-and-ledger.md`.
7. **Self-check.** Run the scripts and score the draft against `references/quality-rubric.md`. Fix what you can; anything you can't becomes an open item.
   ```bash
   python3 scripts/check_dita.py <topics-dir-or-files>
   python3 scripts/check_ledger.py <ledger.md> --topics <topics-dir>
   ```
8. **Prepare the review package.** Summary, topic list, AC coverage, ledger, open items with a named owner and question, and what was deliberately excluded. Use `assets/templates/review-package.md`. Details: `references/review-package.md`.

## Output contract

Produce these files unless the user asks for less:

```
<feature-slug>/
├── topics/             # .dita files (or .md if Markdown was requested)
├── <feature-slug>.ditamap   # or a note on where topics go in the existing map
├── ledger.md           # verification ledger
└── review-package.md   # what the human reviewer reads first
```

Ledger statuses (use exactly these):

| Status | Meaning | In the topic |
| --- | --- | --- |
| `verified` | Evidence confirms the claim | Stated plainly |
| `conflict` | Sources disagree | Neutral wording + `<draft-comment>`; open item |
| `unverified` | No evidence found yet | Neutral wording + `<draft-comment>`; open item |
| `excluded` | True but intentionally not documented | Not in the topic; reason in ledger |

## When to stop and ask

Stop before drafting and ask the user when the ticket has no acceptance criteria and no code to read, when the audience is unclear and changes the content (admin versus end user), or when the feature appears to change existing documented behavior in a way that could break customer workflows. Otherwise, draft and let the open items carry the questions.

## Final message to the user

Keep it short and useful for a busy writer:

- One line: what was drafted (topic count, new versus updated).
- AC coverage: for example, "7 of 8 ACs documented, 1 excluded (internal logging)".
- Open items: count, with the single most important question.
- Check results: both scripts' pass/fail.
- Where the files are.

Never call the output published, approved or final. It is ready for review.

## Example

`examples/golden/` holds a complete worked example for a fictional warehouse product: the input ticket, PR summary and code excerpts, and the expected topics, ledger and review package. Read it before your first run to calibrate the level of detail, especially how a ticket-versus-code conflict and an excluded AC are handled.
