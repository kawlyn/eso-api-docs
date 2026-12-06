+++
title = "GetNumRecipeTradeskillRequirements"
api_version = "101051"
category = "General"
+++

# GetNumRecipeTradeskillRequirements

Returns the number of tradeskill requirements for a specific recipe.

## Signature

```lua
GetNumRecipeTradeskillRequirements(luaindex recipeListIndex, luaindex recipeIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| recipeListIndex | luaindex | The index of the recipe list. |
| recipeIndex | luaindex | The index of the recipe within the list. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numTradeskillRequirements | integer | The number of tradeskill requirements for the specified recipe. |

## Example

```lua
for tradeskillIndex = 1, GetNumRecipeTradeskillRequirements(recipeListIndex, recipeIndex) do
    local tradeskill, levelReq = GetRecipeTradeskillRequirement(recipeListIndex, recipeIndex, tradeskillIndex)
end
