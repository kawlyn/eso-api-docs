+++
title = "GetRecipeListInfo"
api_version = "101051"
category = "General"
+++

# GetRecipeListInfo

Retrieves information about a specific recipe list, including its name, icon states, and sound effects.

## Signature

```lua
GetRecipeListInfo(recipeListIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| recipeListIndex | luaindex | The index of the recipe list to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the recipe list. |
| numRecipes | integer | The number of recipes in the list. |
| upIcon | textureName | The icon displayed when the list is expanded. |
| downIcon | textureName | The icon displayed when the list is collapsed. |
| overIcon | textureName | The icon displayed when the mouse hovers over the list. |
| deprecatedReturn | textureName | A deprecated return value. |
| createSound | string | The sound played when the list is created or expanded. |

## Example

```lua
local recipeListName, numRecipes, upIcon, downIcon, overIcon, _, recipeListCreateSound = GetRecipeListInfo(1)
