+++
title = "GetItemLinkRecipeNumTradeskillRequirements"
api_version = "101051"
category = "General"
+++

# GetItemLinkRecipeNumTradeskillRequirements

Returns the number of tradeskill requirements for the specified item link.

## Signature

```lua
GetItemLinkRecipeNumTradeskillRequirements(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numTradeskillRequirements | integer | The number of tradeskill requirements for the item link. |

## Example

```lua
local itemLink = "itemLinkString"
for tradeskillIndex = 1, GetItemLinkRecipeNumTradeskillRequirements(itemLink) do
    local tradeskill, levelReq = GetItemLinkRecipeTradeskillRequirement(itemLink, tradeskillIndex)
end
