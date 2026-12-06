# HWMS-2417: Hold reason master and mandatory reason on quarantine

**Type:** Feature · **Area:** Inventory · **Release:** 26.4 · **Docs impact:** Yes

## Description

Operators can quarantine stock today but there's no way to record why. Clients want reporting on why stock is held (damage, QA, count discrepancy, recall). Add a reason master that admins maintain, and an optional site-level switch that makes a reason mandatory when an operator sets the quarantine flag.

## Acceptance criteria

1. Admin can create, edit and deactivate hold reasons under Settings > Inventory > Hold reasons. Each reason has a code and a description (max 50 chars).
2. New site setting "Require hold reason", default off.
3. When the setting is on, the Place on hold modal shows a Reason dropdown that is required. The Place on hold button stays disabled until a reason is chosen.
4. The reason shows in Inventory Inquiry (new column) and in hold history.
5. Deactivated reasons are not offered in the dropdown but stay on holds that already use them.
6. Held stock continues to be excluded from pick allocation (no change).
7. Emit a HoldPlaced telemetry event with the reason code to App Insights.
8. Existing holds created before the setting is turned on are not affected.
