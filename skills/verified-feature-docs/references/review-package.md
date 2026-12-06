# Review package

The review package is what the writer, PM or SME opens first. Its job is to make approval fast: everything a reviewer needs is on one page, and the questions that need a human are impossible to miss.

Use `assets/templates/review-package.md`. Keep this order:

1. **Header**: feature name, ticket ID, PR or commit, date, draft status ("Ready for review", never "Final").
2. **Summary**: 3 to 6 bullets on what changed for users and what was drafted.
3. **Rubric result**: one line, plus any fail called out at the top.
4. **Open items**: a numbered list, each with ledger ID, the question, suggested owner and what changes with each answer. Put these near the top; they are the only part that needs a decision.
5. **AC coverage**: table of AC ID, short text, documented in which topic, or excluded and why.
6. **Topics**: table of file, type, new or updated, one-line purpose.
7. **Changes to existing topics**: for each edit, the location, current text and proposed text.
8. **Term map**: the engineering-to-customer table.
9. **Ledger**: link to `ledger.md` or a copy of it.
10. **Not documented, on purpose**: excluded items with reasons.

## Writing the questions

A good open item can be answered in one reply.

- Weak: "Please confirm the limits."
- Strong: "L-02: The code limits reason text to 40 characters, but AC2 says 50. Which is right? If 50, the validation needs a fix; if 40, I'll keep the topic as drafted."

## Tone

Plain and factual. Don't oversell the draft or apologize for it. The reviewer's time is the scarce resource.
