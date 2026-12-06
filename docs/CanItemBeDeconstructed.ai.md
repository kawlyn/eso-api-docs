+++
title = "CanItemBeDeconstructed"
api_version = "101051"
category = "General"
+++

# CanItemBeDeconstructed

Determines if an item in a specified bag and slot can be deconstructed.

## Signature

```lua
CanItemBeDeconstructed([Bag|#Bag] bagId, integer slotIndex, [TradeskillType|#TradeskillType]:nilable craftingSkillType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID containing the item. |
| slotIndex | integer | The slot index within the bag. |
| craftingSkillType | [TradeskillType|#TradeskillType]:nilable | The specific crafting skill type to check for deconstruction eligibility. If nil, the function checks if the item is deconstructable for any crafting type. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canItemBeDeconstructed | bool | True if the item can be deconstructed, false otherwise. |

## Example

```lua
local bagId = INVENTORY_BACKPACK
local slotIndex = 1
local canDeconstruct = CanItemBeDeconstructed(bagId, slotIndex)
