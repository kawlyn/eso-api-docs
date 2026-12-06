+++
title = "GetRecipeIngredientRequiredQuantity"
api_version = "101051"
category = "General"
+++

# GetRecipeIngredientRequiredQuantity

Retrieves the required quantity of a specific ingredient for a recipe.

## Signature

```lua
GetRecipeIngredientRequiredQuantity(luaindex recipeListIndex, luaindex recipeIndex, luaindex ingredientIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| recipeListIndex | luaindex | Index of the recipe list. |
| recipeIndex | luaindex | Index of the recipe within the list. |
| ingredientIndex | luaindex | Index of the ingredient within the recipe. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| requiredQuantity | integer | The amount of the ingredient required to craft the recipe. |

## Example

```lua
local requiredQuantity = GetRecipeIngredientRequiredQuantity(recipeListIndex, recipeIndex, ingredientIndex)
