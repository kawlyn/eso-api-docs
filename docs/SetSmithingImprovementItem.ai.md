+++
title = "SetSmithingImprovementItem"
api_version = "101051"
category = "General"
+++

# SetSmithingImprovementItem

Sets the item to be improved on a tooltip for smithing.

## Signature

```lua
SetSmithingImprovementItem(*integer* _craftingSkillType_, *luaindex* _improvementItemIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| craftingSkillType | integer | The type of crafting skill. |
| improvementItemIndex | luaindex | The index of the improvement item. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ItemTooltip:SetSmithingImprovementItem(inventorySlot.craftingType, inventorySlot.index)
