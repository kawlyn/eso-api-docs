+++
title = "GetRecipeIngredientItemLink"
api_version = "101051"
category = "General"
+++

# GetRecipeIngredientItemLink

Returns the item link for a specific ingredient in a recipe, optionally formatted with a specified link style.

## Signature

```lua
GetRecipeIngredientItemLink(luaindex recipeListIndex, luaindex recipeIndex, luaindex ingredientIndex, [LinkStyle|#LinkStyle] linkStyle)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| recipeListIndex | luaindex | Index of the recipe list. |
| recipeIndex | luaindex | Index of the specific recipe within the list. |
| ingredientIndex | luaindex | Index of the ingredient within the recipe. |
| linkStyle | [LinkStyle|#LinkStyle] | Optional style for the link. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| link | string | The item link string. |

## Example

No examples found in call sites.
