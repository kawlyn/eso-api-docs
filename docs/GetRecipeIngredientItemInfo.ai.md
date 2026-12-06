+++
title = "GetRecipeIngredientItemInfo"
api_version = "101051"
category = "General"
+++

# GetRecipeIngredientItemInfo

Returns item information for a specific ingredient in a recipe.

## Signature

```lua
GetRecipeIngredientItemInfo(luaindex recipeListIndex, luaindex recipeIndex, luaindex ingredientIndex)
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
| name | string | The name of the ingredient item. |
| icon | textureName | The icon of the ingredient item. |
| requiredQuantity | integer | The quantity required. |
| sellPrice | integer | The sell price of the ingredient. |
| displayQuality | [ItemDisplayQuality|#ItemDisplayQuality] | The quality of the ingredient. |

## Example

```lua
local name, icon, requiredQuantity, _, displayQuality = GetRecipeIngredientItemInfo(recipeListIndex, recipeIndex, ingredientIndex)
