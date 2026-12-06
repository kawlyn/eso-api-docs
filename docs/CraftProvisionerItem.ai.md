+++
title = "CraftProvisionerItem"
api_version = "101051"
category = "General"
+++

# CraftProvisionerItem

Crafts a provisioner item based on the specified recipe list index, recipe index, and number of iterations.

## Signature

```lua
CraftProvisionerItem(luaindex recipeListIndex, luaindex recipeIndex, integer numIterations)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| recipeListIndex | luaindex | The index of the recipe list. |
| recipeIndex | luaindex | The index of the specific recipe within the list. |
| numIterations | integer | The number of times to craft the item. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
CraftProvisionerItem(1, 0, 1)
