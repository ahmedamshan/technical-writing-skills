# PR #883: HWMS-2417 hold reasons

Merged to `release/26.4`.

Adds `HoldReason` entity and admin page, `RequireHoldReason` site setting, reason dropdown on the place-hold dialog, and a Hold reason column in Inventory Inquiry. Telemetry via `HoldTelemetry.Emit`. History changes will follow in the history service (separate repo, HWMS-2431).

## Changed files

```
src/Inventory/Domain/HoldReason.cs
src/Inventory/Domain/SiteSettings.cs
src/Inventory/Api/HoldReasonsController.cs
src/Inventory/Migrations/0412_AddHoldReason.cs
src/Inventory/Telemetry/HoldTelemetry.cs
web/src/settings/inventory/HoldReasonsPage.tsx
web/src/inventory/PlaceHoldDialog.tsx
web/src/inventory/ReasonDropdown.tsx
web/src/inquiry/InventoryInquiryColumns.ts
web/src/i18n/en/inventory.json
tests/Inventory/HoldReasonTests.cs
qa/test-plans/HWMS-2417.md
```
