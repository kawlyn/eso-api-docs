+++
title = "GetSmithingImprovementChance"
api_version = "101051"
category = "General"
+++

# GetSmithingImprovementChance

Calculates the success chance for improving an item in Smithing based on the item, boosters, and crafting type.

## Signature

```lua
GetSmithingImprovementChance(itemToImproveBagId, itemToImproveSlotIndex, numBoostersToUse, craftingSkillType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemToImproveBagId | Bag | The bag ID containing the item to improve. |
| itemToImproveSlotIndex | integer | The slot index of the item to improve. |
| numBoostersToUse | integer | The number of boosters to use. |
| craftingSkillType | TradeskillType | The crafting skill type (e.g., Blacksmithing). |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| chance | number | The calculated improvement chance as a percentage. |

## Example

```lua
local itemToImproveBagId, itemToImproveSlotIndex, craftingType = self:GetCurrentImprovementParams()
local numBoostersToUse = 1
local chance = GetSmithingImprovementChance(itemToImproveBagId, itemToImproveSlotIndex, numBoostersToUse, craftingType)
chance = zo_roundToNearest(chance, .1)
