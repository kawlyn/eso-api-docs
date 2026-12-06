+++
title = "GetRecipeResultQuantity"
api_version = "101051"
category = "General"
+++

# GetRecipeResultQuantity

Returns the quantity of items produced by a recipe based on the provided recipe list index, recipe index, and number of iterations.

## Signature

```lua
GetRecipeResultQuantity(luaindex recipeListIndex, luaindex recipeIndex, integer numIterations)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| recipeListIndex | luaindex | The index of the recipe list. |
| recipeIndex | luaindex | The index of the specific recipe within the list. |
| numIterations | integer | The number of times to craft the recipe. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| quantity | integer | The resulting quantity of items. |

## Example

```lua
local recipeListIndex = 1
local recipeIndex = 2
local numIterations = 3
local quantity = GetRecipeResultQuantity(recipeListIndex, recipeIndex, numIterations)
