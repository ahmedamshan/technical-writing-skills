# Code excerpts (PR #883)

## src/Inventory/Domain/HoldReason.cs

```csharp
public class HoldReason
{
    public int Id { get; set; }

    [Required, MaxLength(10)]
    public string Code { get; set; }

    [Required, MaxLength(40)]
    public string Description { get; set; }

    public bool IsActive { get; set; } = true;
}
```

## src/Inventory/Domain/SiteSettings.cs

```csharp
public class SiteSettings
{
    public int SiteId { get; set; }          // settings are stored per site
    // ...
    public bool RequireHoldReason { get; set; } = false;
}
```

## src/Inventory/Api/HoldReasonsController.cs

```csharp
[Authorize(Policy = "InventorySettings.Manage")]
[Route("api/settings/inventory/hold-reasons")]
public class HoldReasonsController : ControllerBase { /* create, update, deactivate */ }
```

## src/Inventory/Migrations/0412_AddHoldReason.cs

```csharp
// Adds nullable ReasonId to StockHold. Existing holds keep ReasonId = NULL.
migrationBuilder.AddColumn<int?>("ReasonId", "StockHold", nullable: true);
```

## web/src/inventory/PlaceHoldDialog.tsx

```tsx
const canSubmit = quantity > 0 && (!settings.requireHoldReason || reasonId != null);
// ...
<Button disabled={!canSubmit}>{t("inventory.placeOnHold")}</Button>
{settings.requireHoldReason && !reasonId && <Hint>{t("inventory.reasonRequired")}</Hint>}
```

## web/src/inventory/ReasonDropdown.tsx

```tsx
const options = reasons.filter(r => r.isActive);
```

## web/src/inquiry/InventoryInquiryColumns.ts

```ts
{ key: "holdReason", header: t("inquiry.holdReason"), value: row => row.hold?.reason?.description ?? "" },
```

## web/src/i18n/en/inventory.json

```json
{
  "settings.holdReasons": "Hold reasons",
  "settings.requireHoldReason": "Require hold reason",
  "holdReasons.new": "New reason",
  "holdReasons.code": "Code",
  "holdReasons.description": "Description",
  "holdReasons.deactivate": "Deactivate",
  "inventory.placeOnHold": "Place on hold",
  "inventory.reason": "Reason",
  "inventory.reasonRequired": "Select a reason to place this stock on hold.",
  "inquiry.holdReason": "Hold reason"
}
```

## src/Inventory/Telemetry/HoldTelemetry.cs

```csharp
public static void Emit(StockHold hold) =>
    _client.TrackEvent("HoldPlaced", new() { ["reasonCode"] = hold.Reason?.Code });
```

## Search notes

- `src/Allocation/**`: no files changed; `AllocationQuery` already filters `StockHold.IsActive`.
- QA test plan HWMS-2417: TC-3 confirms the setting on site A doesn't affect site B. TC-5 confirms deactivated reasons stay on existing holds. TC-6 confirms holds created before the setting was turned on are unchanged.
