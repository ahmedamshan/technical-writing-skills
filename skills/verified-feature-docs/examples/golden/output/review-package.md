# Review: Hold reasons

**Ticket:** HWMS-2417 · **Code:** PR #883 · **Release:** 26.4 · **Status:** Ready for review

## Summary

- Administrators can now keep a list of hold reasons, and each site can require a reason for every new hold.
- Drafted 3 new topics (1 concept, 2 tasks) and updated 1 existing task.
- 15 claims checked: 12 verified, 1 conflict, 1 unverified, 1 excluded on purpose.

**Rubric:** 11 pass, 1 minor (no screenshots yet), 0 fail.

## Open items

1. **L-03** The code limits a reason's description to 40 characters, but AC1 says 50. Which is right? Owner: engineer. If 40, the topic stands as drafted. If 50, the validation needs a fix and I'll change the topic to 50.
2. **L-09** AC4 says the reason appears in hold history, but that change isn't in PR #883 (it says HWMS-2431). Will it ship in 26.4? Owner: PM. If yes, I'll remove the draft comment. If no, I'll remove the sentence and add it when HWMS-2431 ships.

Worth a glance: **L-12** Turning on the setting with no active reasons blocks holds at that site. The draft warns admins in a prerequisite. Should the product prevent this instead?

## Acceptance criteria coverage

| AC | Criterion | Covered in | Notes |
| --- | --- | --- | --- |
| AC1 | Create, edit, deactivate reasons | define-hold-reasons.dita | Length conflict, L-03 |
| AC2 | Require hold reason setting, off by default | require-hold-reason.dita | |
| AC3 | Reason required on Place on hold | place-stock-on-hold.dita | |
| AC4 | Reason in Inventory Inquiry and hold history | place-stock-on-hold.dita, hold-reasons.dita | History unverified, L-09 |
| AC5 | Deactivated reasons | define-hold-reasons.dita, hold-reasons.dita | |
| AC6 | Held stock not allocated (unchanged) | hold-reasons.dita | |
| AC7 | Telemetry event | Not documented | Internal, L-15 |
| AC8 | Existing holds unaffected | require-hold-reason.dita, hold-reasons.dita | |

## Topics

| File | Type | New or updated | Purpose |
| --- | --- | --- | --- |
| hold-reasons.dita | Concept | New | What hold reasons are, where they appear, how they behave |
| define-hold-reasons.dita | Task | New | Create and deactivate reasons |
| require-hold-reason.dita | Task | New | Turn on the site setting |
| place-stock-on-hold.dita | Task | Updated | Add the reason step |

Map placement: `hold-reasons.ditamap`, proposed under Inventory > Holds.

## Changes to existing topics

**place-stock-on-hold.dita, steps**

- Current: 3 steps (find stock, enter quantity, place on hold).
- Proposed: new step 3, "In Reason, select why you're placing the stock on hold", with an info note on the required case and the exact message text.

**place-stock-on-hold.dita, result**

- Current: "The stock shows as held in Inventory Inquiry and isn't allocated to picks until the hold is released."
- Proposed: "The stock shows as held in Inventory Inquiry, with its reason in the Hold reason column. It isn't allocated to picks until the hold is released."

## Term map

| Engineering term | Customer term | Source |
| --- | --- | --- |
| quarantine, quarantine flag | hold, place on hold | Existing docs; UI label "Place on hold" |
| operator | warehouse user | Existing docs |
| reason master | hold reasons | UI label "Hold reasons" |
| Place on hold modal | Place on hold dialog | House style |

## Ledger

See `ledger.md`: 12 verified, 1 conflict, 1 unverified, 1 excluded.

## Not documented, on purpose

- AC7 telemetry event (L-15): internal, not visible to customers.
- API route for hold reasons: no public API change in this release.
