+++
title = "GetCostToCraftProvisionerItem"
api_version = "101051"
category = "General"
+++

# GetCostToCraftProvisionerItem

Calculates the cost to craft a provisioner item based on the specified recipe list and index.

## Signature

```lua
GetCostToCraftProvisionerItem(luaindex recipeListIndex, luaindex recipeIndex, integer numIterations)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| recipeListIndex | luaindex | The index of the recipe list. |
| recipeIndex | luaindex | The index of the recipe within the list. |
| numIterations | integer | The number of iterations for the craft operation. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| cost | integer | The cost to craft the item. |

## Example

```lua
local cost = GetCostToCraftProvisionerItem(self:GetSelectedRecipeListIndex(), self:GetSelectedRecipeIndex())
