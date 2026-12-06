+++
title = "ImproveSmithingItem"
api_version = "101051"
category = "General"
+++

# ImproveSmithingItem

Improves a smithing item using boosters.

## Signature

```lua
ImproveSmithingItem(*[Bag|#Bag]* _itemToImproveBagId_, *integer* _itemToImproveSlotIndex_, *integer* _numBoostersToUse_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemToImproveBagId | [Bag|#Bag] | Bag ID of the item to improve. |
| itemToImproveSlotIndex | integer | Slot index of the item to improve. |
| numBoostersToUse | integer | Number of boosters to use. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local data = { bagId = 0, slotIndex = 0, boostersToApply = 1 }
ImproveSmithingItem(data.bagId, data.slotIndex, data.boostersToApply)
