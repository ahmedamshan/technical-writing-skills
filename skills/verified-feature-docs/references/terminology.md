# Terminology mapping

Engineering and customers describe the same feature in different words. Tickets, code and PRs use the first; docs must use the second. Mismatched vocabulary is one of the fastest ways to make good docs feel wrong.

## Build a term map for each feature

Before drafting, list every term from the ticket and code that might reach the topic, and find the customer term:

| Engineering term | Where seen | Customer term | Source of customer term |
| --- | --- | --- | --- |
| quarantine flag | `StockRecord.IsQuarantined` | hold | Existing topic `place-hold.dita`, UI label "Place on hold" |
| operator | Ticket description | warehouse user | Existing docs use "warehouse user" throughout |
| reason master | PR title | hold reasons list | Settings page title "Hold reasons" |

Sources for the customer term, in order of preference:

1. The UI label itself (from code: resource files, templates, form designers).
2. The product's existing docs for the same area.
3. The team's terminology list or style guide.
4. If none exists: the plainest accurate word, flagged in the review package as a new term.

## Rules

- One concept, one term, everywhere. Pick the customer term and use it in every topic, the short description, the release note and index terms.
- Never expose internal names: class names, service names, database fields, third-party libraries the customer doesn't configure, internal codenames.
- Keep UI labels exactly as they appear, including capitalization, even if they break the style guide; note the conflict for the UI team rather than "fixing" it in the docs.
- When the feature introduces a new term, define it once in the concept topic and consider a glossary entry.

## Include the map in the review package

Reviewers catch vocabulary problems fastest when they can see the mapping. A short table is enough.
