+++
title = "SetProvisionerResultItem"
api_version = "101051"
category = "General"
+++

# SetProvisionerResultItem

Sets tooltip lines for a provisioner result item based on the specified recipe list and recipe indices.

## Signature

```lua
SetProvisionerResultItem(luaindex recipeListIndex, luaindex recipeIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| recipeListIndex | luaindex | The index of the recipe list. |
| recipeIndex | luaindex | The index of the recipe within the list. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local recipeListIndex, recipeIndex = 1, 1
self.resultTooltip:SetProvisionerResultItem(recipeListIndex, recipeIndex)
