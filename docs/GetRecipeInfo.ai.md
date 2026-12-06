+++
title = "GetRecipeInfo"
api_version = "101051"
category = "General"
+++

# GetRecipeInfo

Retrieves information about a specific recipe, including its name, requirements, and the item it creates.

## Signature

```lua
GetRecipeInfo(luaindex recipeListIndex, luaindex recipeIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| recipeListIndex | luaindex | The index of the recipe list. |
| recipeIndex | luaindex | The index of the recipe within the list. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| known | bool | Whether the player knows the recipe. |
| name | string | The name of the recipe. |
| numIngredients | integer | The number of ingredients required. |
| provisionerLevelReq | integer | The required provisioning level. |
| qualityReq | integer | The required quality level. |
| specialIngredientType | [ProvisionerSpecialIngredientType|#ProvisionerSpecialIngredientType] | The type of special ingredient required. |
| requiredCraftingStationType | [TradeskillType|#TradeskillType] | The type of crafting station required. |
| resultItemId | integer | The ID of the item created by the recipe. |

## Example

```lua
local _, name = GetRecipeInfo(recipeListIndex, recipeIndex)
