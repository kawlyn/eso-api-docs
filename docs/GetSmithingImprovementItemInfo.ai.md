+++
title = "GetSmithingImprovementItemInfo"
api_version = "101051"
category = "General"
+++

# GetSmithingImprovementItemInfo

Retrieves information about the item used for smithing improvement at the specified index for the given crafting skill type.

## Signature

```lua
GetSmithingImprovementItemInfo(*[TradeskillType|#TradeskillType]* _craftingSkillType_, *luaindex* _improvementItemIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| craftingSkillType | TradeskillType | The type of crafting interaction. |
| improvementItemIndex | luaindex | The index of the improvement item. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemName | string | The name of the item. |
| icon | textureName | The texture name of the item icon. |
| currentStack | integer | The current stack count. |
| sellPrice | integer | The sell price of the item. |
| meetsUsageRequirement | bool | Whether the player meets the usage requirement. |
| equipType | EquipType | The equip type of the item. |
| itemStyleId | integer | The ID of the item style. |
| functionalQuality | ItemQuality | The functional quality of the item. |
| displayQuality | ItemDisplayQuality | The display quality of the item. |

## Example

```lua
local craftingType = GetCraftingInteractionType()
local index = 1
local itemName, icon, currentStack, sellPrice, meetsUsageRequirement, equipType, itemStyleId, functionalQuality, displayQuality = GetSmithingImprovementItemInfo(craftingType, index)
