+++
title = "GetRecipeResultItemInfo"
api_version = "101051"
category = "General"
+++

# GetRecipeResultItemInfo

Retrieves information about the item created by a specific recipe.

## Signature

```lua
GetRecipeResultItemInfo(luaindex recipeListIndex, luaindex recipeIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| recipeListIndex | luaindex | The index of the recipe list. |
| recipeIndex | luaindex | The index of the recipe within the list. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the resulting item. |
| icon | textureName | The icon texture name of the resulting item. |
| stack | integer | The stack size of the resulting item. |
| sellPrice | integer | The sell price of the resulting item. |
| displayQuality | [ItemDisplayQuality|#ItemDisplayQuality] | The display quality of the resulting item. |

## Example

```lua
local _, icon = GetRecipeResultItemInfo(recipeListIndex, recipeIndex)
