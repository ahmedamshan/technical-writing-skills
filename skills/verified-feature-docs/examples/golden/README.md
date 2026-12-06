# Golden example: hold reasons in Harbor WMS

A complete worked example of the skill's input and expected output. **Harbor WMS and everything about it is fictional.** It's modeled on the kind of warehouse-management feature this workflow handles in production, with two deliberate traps:

- **A conflict.** The ticket says hold reason descriptions can be 50 characters; the code allows 40. The topic follows the code, and the conflict is an open item (L-03).
- **A gap.** The ticket says reasons appear in hold history, but that change isn't in the pull request. The claim is marked unverified, not stated as fact (L-09).
- **An exclusion.** AC7 (telemetry) is real but internal, so it's excluded on purpose (L-15).

## Input

| File | What it is |
| --- | --- |
| `input/ticket.md` | The work item with 8 acceptance criteria, in engineering language |
| `input/pr-summary.md` | Pull request description and changed files |
| `input/code-excerpts.md` | The parts of the code that prove labels, limits, defaults and scope |
| `input/existing-docs.md` | The current "Place stock on hold" topic and house vocabulary |

## Expected output

| File | What it is |
| --- | --- |
| `output/review-package.md` | Start here: what a reviewer reads first |
| `output/ledger.md` | 15 claims traced to evidence |
| `output/topics/*.dita` | 1 concept and 3 tasks (1 updated, 2 new) |
| `output/hold-reasons.ditamap` | Where the topics go |

Both checks pass on the output:

```bash
python3 ../../scripts/check_dita.py output/topics
python3 ../../scripts/check_ledger.py output/ledger.md --topics output/topics --review output/review-package.md
```
