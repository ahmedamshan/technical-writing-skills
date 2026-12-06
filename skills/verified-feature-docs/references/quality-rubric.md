# Quality rubric

Score the draft before handing it over. Each criterion is **pass**, **minor** (fix before publishing, doesn't change meaning) or **fail** (wrong, missing or misleading). Report the scores in the review package; a draft with any fail must say so plainly at the top.

| # | Criterion | Pass looks like | Typical fail |
| --- | --- | --- | --- |
| 1 | Accuracy | Every claim in the topic has a `verified` ledger row, or a draft comment | A default, limit or label stated without evidence |
| 2 | AC coverage | Every customer-facing AC is documented; others are `excluded` with a reason | An AC silently missing |
| 3 | Scope | Who, where and how far a setting applies is stated and verified | "Applies to this site" when it's global |
| 4 | Completeness | Prerequisites, permissions, defaults, result and failure behavior are present | Steps with no result; missing permission |
| 5 | Topic type | One purpose per topic; correct type; valid DITA | A task that is mostly explanation |
| 6 | Short description | Stands alone; says what and why; 1-2 sentences | Repeats the title; "This topic describes" |
| 7 | Task structure | One action per step; conditions before actions; result present | Two actions in one `<cmd>` |
| 8 | Terminology | Customer terms from the term map; UI labels exact | Engineering names in customer text |
| 9 | Markup | Semantic elements (`uicontrol`, `menucascade`); no `<b>` for UI | Bold used for buttons |
| 10 | Retrieval-ready | Self-contained; no "see above"; feature named in each topic | Depends on the previous topic for context |
| 11 | Style | Follows house style or `dita-authoring.md` defaults | "Click", "e.g.", "simply" |
| 12 | Honesty | Uncertainty is visible: draft comments, open items, AC-based caveats | Confident wording over a guess |

## How to use the scores

- **Fail on 1, 2, 3 or 12**: the draft isn't ready for SME review; fix or turn into open items first.
- **Minor only**: ready for review; list the minor fixes.
- Track scores over time if the team runs this workflow often. Repeated failures on one criterion point to a gap in the skill, the prompts or the golden examples, not just in one draft.
