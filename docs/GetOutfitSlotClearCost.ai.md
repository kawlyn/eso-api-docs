+++
title = "GetOutfitSlotClearCost"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetOutfitSlotClearCost

Returns the cost required to clear an outfit slot.

## Signature

```lua
GetOutfitSlotClearCost(*[OutfitSlot|#OutfitSlot]* _outfitSlot_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| outfitSlot | OutfitSlot|#OutfitSlot | The outfit slot to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| cost | integer | The cost to clear the outfit slot. |

## Example

```lua
local applyCost = GetOutfitSlotClearCost(preferredOutfitSlot)
