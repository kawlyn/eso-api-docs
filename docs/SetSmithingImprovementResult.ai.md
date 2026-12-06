+++
title = "SetSmithingImprovementResult"
api_version = "101051"
category = "General"
+++

# SetSmithingImprovementResult

Sets the tooltip information for a smithing improvement result on a tooltip control.

## Signature

```lua
SetSmithingImprovementResult(*[Bag|#Bag]* _itemToImproveBagId_, *integer* _itemToImproveSlotIndex_, *integer* _craftingSkillType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemToImproveBagId | [Bag|#Bag] | The bag ID containing the item to improve. |
| itemToImproveSlotIndex | integer | The slot index of the item to improve. |
| craftingSkillType | integer | The crafting skill type associated with the improvement. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
resultTooltip:SetSmithingImprovementResult(BAG_BACKPACK, 1, CRAFTING_TYPE_BLACKSMITHING)
