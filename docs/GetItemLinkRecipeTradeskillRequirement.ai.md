+++
title = "GetItemLinkRecipeTradeskillRequirement"
api_version = "101051"
category = "General"
+++

# GetItemLinkRecipeTradeskillRequirement

Retrieves the tradeskill type and required level for a specific index of a recipe item link.

## Signature

```lua
* GetItemLinkRecipeTradeskillRequirement(*string* _itemLink_, *luaindex* _tradeskillIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link of the recipe. |
| tradeskillIndex | luaindex | The index of the tradeskill requirement to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| tradeskill | [TradeskillType|#TradeskillType] | The type of tradeskill required. |
| requiredLevel | integer | The required level for the tradeskill. |

## Example

```lua
local itemLink = "someItemLinkString"
for tradeskillIndex = 1, GetItemLinkRecipeNumTradeskillRequirements(itemLink) do
    local tradeskill, requiredLevel = GetItemLinkRecipeTradeskillRequirement(itemLink, tradeskillIndex)
    print("Tradeskill: " .. tradeskill .. ", Level: " .. requiredLevel)
end
