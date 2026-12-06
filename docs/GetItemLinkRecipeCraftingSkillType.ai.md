+++
title = "GetItemLinkRecipeCraftingSkillType"
api_version = "101051"
category = "General"
+++

# GetItemLinkRecipeCraftingSkillType

Returns the crafting skill type associated with the specified recipe item link.

## Signature

```lua
GetItemLinkRecipeCraftingSkillType(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link of the recipe. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| craftingSkillType | [TradeskillType] | The crafting skill type associated with the recipe. |

## Example

```lua
local craftingSkillType = GetItemLinkRecipeCraftingSkillType(itemLink)
local skillName = GetCraftingSkillName(craftingSkillType)
