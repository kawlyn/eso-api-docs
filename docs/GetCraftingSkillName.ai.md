+++
title = "GetCraftingSkillName"
api_version = "101051"
category = "General"
+++

# GetCraftingSkillName

Returns the localized name of the specified crafting skill type.

## Signature

```lua
GetCraftingSkillName(*[TradeskillType|#TradeskillType]* _craftingSkillType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| craftingSkillType | TradeskillType|#TradeskillType | The crafting skill type to get the localized name for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The localized name of the crafting skill. |

## Example

```lua
local craftingSkillType = CRAFTING_TYPE_ALCHEMY
local craftingSkillName = GetCraftingSkillName(craftingSkillType)
