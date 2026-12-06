+++
title = "CanItemBeSmithingImproved"
api_version = "101051"
category = "General"
+++

# CanItemBeSmithingImproved

Checks if a specific item in a bag slot can be improved using the specified crafting skill type.

## Signature

```lua
CanItemBeSmithingImproved([Bag|#Bag] bagId, integer slotIndex, [TradeskillType|#TradeskillType] craftingSkillType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID containing the item. |
| slotIndex | integer | The slot index of the item. |
| craftingSkillType | [TradeskillType|#TradeskillType] | The type of crafting skill used to improve the item. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canBeImproved | bool | True if the item can be improved, false otherwise. |

## Example

```lua
local bagId = INVENTORY_BACKPACK
local slotIndex = 1
local craftingSkillType = CRAFTING_TYPE_SMITHING

if CanItemBeSmithingImproved(bagId, slotIndex, craftingSkillType) then
    print("Item can be improved.")
end
