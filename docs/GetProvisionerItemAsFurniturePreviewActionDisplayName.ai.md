+++
title = "GetProvisionerItemAsFurniturePreviewActionDisplayName"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetProvisionerItemAsFurniturePreviewActionDisplayName

Returns the display name of a specific action for a provisioner item furniture preview.

## Signature

```lua
GetProvisionerItemAsFurniturePreviewActionDisplayName(luaindex recipeListIndex, luaindex recipeIndex, luaindex variation, luaindex action)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| recipeListIndex | luaindex | Identifies the recipe list. |
| recipeIndex | luaindex | Identifies the recipe. |
| variation | luaindex | Identifies the variation. |
| action | luaindex | Identifies the action. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| actionDisplayName | string | The display name of the action. |

## Example

```lua
local actionName = GetProvisionerItemAsFurniturePreviewActionDisplayName(recipeListIndex, recipeIndex, variationIndex, actionIndex)
