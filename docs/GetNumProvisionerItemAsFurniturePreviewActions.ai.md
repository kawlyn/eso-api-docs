+++
title = "GetNumProvisionerItemAsFurniturePreviewActions"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetNumProvisionerItemAsFurniturePreviewActions

Returns the number of preview actions available for a specific variation of a provisioner item as furniture.

## Signature

```lua
GetNumProvisionerItemAsFurniturePreviewActions(luaindex recipeListIndex, luaindex recipeIndex, luaindex variation)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| recipeListIndex | luaindex | None |
| recipeIndex | luaindex | None |
| variation | luaindex | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numActions | integer | None |

## Example

```lua
local numActions = GetNumProvisionerItemAsFurniturePreviewActions(recipeListIndex, recipeIndex, variation)
