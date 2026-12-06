+++
title = "GetCurrentRecipeIngredientCount"
api_version = "101051"
category = "General"
+++

# GetCurrentRecipeIngredientCount

Returns the number of a specific ingredient currently available for a recipe.

## Signature

```lua
GetCurrentRecipeIngredientCount(*luaindex* _recipeListIndex_, *luaindex* _recipeIndex_, *luaindex* _ingredientIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| recipeListIndex | luaindex | The index of the recipe list. |
| recipeIndex | luaindex | The index of the recipe within the list. |
| ingredientIndex | luaindex | The index of the ingredient within the recipe. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| count | integer | The number of available ingredients. |

## Example

```lua
local count = GetCurrentRecipeIngredientCount(recipeListIndex, recipeIndex, ingredientIndex)
