+++
title = "GetItemLinkCraftingSkillType"
api_version = "101051"
category = "General"
+++

# GetItemLinkCraftingSkillType

Returns the crafting skill type associated with the provided item link.

## Signature

```lua
GetItemLinkCraftingSkillType(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| tradeskillType | [TradeskillType] | The crafting skill type of the item, or an invalid type if the item is not crafted. |

## Example

```lua
local craftingSkillType = GetItemLinkCraftingSkillType(itemLink)
if craftingSkillType ~= CRAFTING_TYPE_INVALID then
    local craftingSkillName = GetCraftingSkillName(craftingSkillType)
end
