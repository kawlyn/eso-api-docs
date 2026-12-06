+++
title = "GetItemLinkRequiredCraftingSkillRank"
api_version = "101051"
category = "General"
+++

# GetItemLinkRequiredCraftingSkillRank

Retrieves the required crafting skill rank from an item link.

## Signature

```lua
GetItemLinkRequiredCraftingSkillRank(*string* _itemLink_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| requiredRank | integer | The required skill rank. |

## Example

```lua
local itemLink = "someItemLinkString"
local requiredRank = GetItemLinkRequiredCraftingSkillRank(itemLink)
