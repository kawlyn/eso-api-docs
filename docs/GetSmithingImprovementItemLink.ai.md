+++
title = "GetSmithingImprovementItemLink"
api_version = "101051"
category = "General"
+++

# GetSmithingImprovementItemLink

Returns the item link for a specific smithing improvement item based on the crafting type, index, and link style.

## Signature

```lua
GetSmithingImprovementItemLink(craftingSkillType, improvementItemIndex, linkStyle)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| craftingSkillType | [TradeskillType|#TradeskillType] | The type of crafting skill. |
| improvementItemIndex | luaindex | The index of the improvement item. |
| linkStyle | [LinkStyle|#LinkStyle] | The style of the item link. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| link | string | The item link string. |

## Example

```lua
local link = GetSmithingImprovementItemLink(craftingType, index, linkStyle)
