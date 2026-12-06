+++
title = "GetMaxIterationsPossibleForRecipe"
api_version = "101051"
category = "General"
+++

# GetMaxIterationsPossibleForRecipe

Calculates the maximum number of times a recipe can be crafted with the currently available ingredients and returns the result code explaining why the count is limited.

## Signature

```lua
GetMaxIterationsPossibleForRecipe(luaindex recipeListIndex, luaindex recipeIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| recipeListIndex | luaindex | The index of the recipe list. |
| recipeIndex | luaindex | The index of the specific recipe. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| maxIterations | integer | The maximum number of times the recipe can be crafted. |
| limitReason | [TradeskillResult|#TradeskillResult] | The result code explaining why the iteration count is limited. |

## Example

```lua
local maxIterations, craftingResult = GetMaxIterationsPossibleForRecipe(recipeListIndex, recipeIndex)
