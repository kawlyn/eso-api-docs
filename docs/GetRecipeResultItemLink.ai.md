+++
title = "GetRecipeResultItemLink"
api_version = "101051"
category = "General"
+++

# GetRecipeResultItemLink

Returns the item link for the result of a specific recipe.

## Signature

```lua
GetRecipeResultItemLink(luaindex recipeListIndex, luaindex recipeIndex, [LinkStyle|#LinkStyle] linkStyle)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| recipeListIndex | luaindex | The index of the recipe list. |
| recipeIndex | luaindex | The index of the recipe within the list. |
| linkStyle | [LinkStyle|#LinkStyle] | The style of the link. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| link | string | The item link string. |

## Example

```lua
local itemLink = GetRecipeResultItemLink(recipeListIndex, recipeIndex)
