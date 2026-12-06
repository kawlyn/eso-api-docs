+++
title = "GetRecipeTradeskillRequirement"
api_version = "101051"
category = "General"
+++

# GetRecipeTradeskillRequirement

Returns the tradeskill type and level requirement for a specific recipe.

## Signature

```lua
GetRecipeTradeskillRequirement(luaindex recipeListIndex, luaindex recipeIndex, luaindex tradeskillIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| recipeListIndex | luaindex | Index of the recipe list. |
| recipeIndex | luaindex | Index of the recipe within the list. |
| tradeskillIndex | luaindex | Index of the tradeskill requirement. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| tradeskill | [TradeskillType|#TradeskillType] | The tradeskill type required. |
| levelRequirement | integer | The required level for the tradeskill. |

## Example

```lua
local tradeskill, levelReq = GetRecipeTradeskillRequirement(recipeListIndex, recipeIndex, tradeskillIndex)
