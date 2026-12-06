# Evidence and the verification ledger

The ledger is the record of why each sentence in the draft is true. It turns review from "read everything and hope" into "check the rows that aren't green".

## Evidence types, strongest first

| Evidence type | Example source | Notes |
| --- | --- | --- |
| `code` | `HoldReasonSettings.cs`, `Strings.resx` | Behavior, labels, limits, defaults. Cite file and symbol. |
| `test` | QA test case TC-4, automated test name | Best for scope and edge cases |
| `ac` | AC3 | Intent; strong only when code agrees |
| `pr` | PR description, review comments | Context; weaker than the diff itself |
| `docs` | Existing topic `place-hold.dita` | Vocabulary and unchanged behavior |
| `sme` | Named person, date | Only when the person actually confirmed it |
| `search` | "No reference to X in allocation module" | Proves a negative; describe the search |

A claim can cite more than one source. When the ticket and code agree, cite both; it tells the reviewer the intent and the implementation match.

## Ledger format

Use a Markdown table with exactly these columns, so `scripts/check_ledger.py` can read it:

```markdown
| ID | Claim | Topic | Evidence | Source | Status | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| L-01 | Require hold reason is off by default | hold-reason-settings.dita | code | HoldSettings.cs: RequireReason = false | verified | |
| L-02 | Reason text is limited to 40 characters | define-hold-reasons.dita | code, ac | HoldReason.cs: MaxLength(40); AC2 says 50 | conflict | Code wins; confirm with engineering |
| L-03 | Hold events are logged to telemetry | none | ac | AC7 | excluded | Internal; not customer-visible |
```

Rules:

- **ID**: `L-` plus two or more digits, unique, in reading order.
- **Claim**: one checkable fact, phrased as it appears in the topic.
- **Topic**: the file name, or `none` for excluded claims.
- **Evidence**: one or more types from the table above, comma-separated.
- **Source**: specific enough that a reviewer can find it in a minute. Required unless status is `unverified`.
- **Status**: `verified`, `conflict`, `unverified` or `excluded`.
- **Notes**: required for `conflict`, `unverified` and `excluded`.

## Linking the topic to the ledger

Every `conflict` or `unverified` claim gets a draft comment in the topic, next to the sentence it concerns:

```xml
<p>Reason text can be up to 40 characters.
  <draft-comment author="verified-feature-docs" disposition="open">L-02: code allows 40, AC2 says 50. Confirm.</draft-comment>
</p>
```

`check_ledger.py --topics` confirms that every open ledger row has a matching draft comment and that every draft comment refers to a ledger row. That keeps the two from drifting apart during edits.

## What counts as a claim

Include anything a customer could act on or be misled by: labels, menu paths, defaults, limits, permissions, conditions, results, error messages, scope, and statements of what something does not do. You don't need rows for generic connecting prose ("This topic explains how to...").

## Open items

Every `conflict` and `unverified` row becomes an open item in the review package with:

- the ledger ID,
- the specific question, answerable in one reply ("Is the limit 40 or 50 characters?"),
- a suggested owner (PM, engineer, QA),
- what you'll change depending on the answer.
