# Verification ledger: Hold reasons

Ticket: HWMS-2417 · Code: PR #883 (merged to release/26.4) · Drafted for review

| ID | Claim | Topic | Evidence | Source | Status | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| L-01 | Administrators create, edit and deactivate hold reasons under Settings > Inventory > Hold reasons | define-hold-reasons.dita | code, ac | HoldReasonsPage.tsx; inventory.json "settings.holdReasons"; AC1 | verified | |
| L-02 | A reason's code can be up to 10 characters | define-hold-reasons.dita | code | HoldReason.cs: Code [MaxLength(10)] | verified | |
| L-03 | A reason's description can be up to 40 characters | define-hold-reasons.dita | code, ac | HoldReason.cs: Description [MaxLength(40)]; AC1 says 50 | conflict | Ticket and code disagree. Topic follows the code. |
| L-04 | Hold reasons apply to the whole account and are offered at every site | define-hold-reasons.dita | code | HoldReason.cs has no SiteId; ReasonDropdown.tsx has no site filter | verified | |
| L-05 | Deactivated reasons aren't offered for new holds but stay on existing holds | define-hold-reasons.dita | code, test, ac | ReasonDropdown.tsx filters isActive; TC-5; AC5 | verified | |
| L-06 | Require hold reason is off by default | require-hold-reason.dita | code, ac | SiteSettings.cs: RequireHoldReason = false; AC2 | verified | |
| L-07 | Require hold reason applies only to the site where it's turned on | require-hold-reason.dita | code, test | SiteSettings.cs keyed by SiteId; TC-3 | verified | |
| L-08 | When required, Place on hold is unavailable until a reason is selected, and the dialog shows "Select a reason to place this stock on hold." | place-stock-on-hold.dita | code, ac | PlaceHoldDialog.tsx canSubmit; inventory.json "inventory.reasonRequired"; AC3 | verified | |
| L-09 | The reason shows in the stock's hold history | hold-reasons.dita | ac | AC4; PR #883 says history changes follow in HWMS-2431 | unverified | Not in this PR. Confirm it ships in the same release. |
| L-10 | The reason shows in the Hold reason column in Inventory Inquiry | place-stock-on-hold.dita | code, ac | InventoryInquiryColumns.ts; inventory.json "inquiry.holdReason"; AC4 | verified | Also stated in hold-reasons.dita |
| L-11 | Holds placed before the setting is turned on keep no reason and aren't changed | require-hold-reason.dita | code, test, ac | 0412_AddHoldReason.cs: ReasonId nullable; TC-6; AC8 | verified | Also stated in hold-reasons.dita |
| L-12 | If a site requires a reason and no active reasons exist, users there can't place stock on hold | require-hold-reason.dita | code | PlaceHoldDialog.tsx canSubmit requires reasonId; ReasonDropdown.tsx offers active reasons only | verified | Derived from code logic; worth a PM glance in review |
| L-13 | Managing hold reasons and site inventory settings needs permission to manage inventory settings | define-hold-reasons.dita | code, docs | HoldReasonsController.cs [Authorize(Policy = "InventorySettings.Manage")]; existing site settings docs | verified | Also stated in require-hold-reason.dita |
| L-14 | Stock on hold is still not allocated to picks, whatever its reason | hold-reasons.dita | search, docs | No changes under src/Allocation; AllocationQuery filters active holds; existing place-stock-on-hold.dita | verified | AC6: unchanged behavior |
| L-15 | A HoldPlaced telemetry event with the reason code is sent to App Insights | none | ac, code | AC7; HoldTelemetry.cs | excluded | Internal telemetry; not visible to customers |
