+++
title = "GetActionLayerCategoryInfo"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetActionLayerCategoryInfo

Retrieves the name and the number of actions for a specific category within a given action layer.

## Signature

```lua
GetActionLayerCategoryInfo(luaindex layerIndex, luaindex categoryIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| layerIndex | luaindex | Index of the action layer. |
| categoryIndex | luaindex | Index of the category within the layer. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryName | string | Name of the category. |
| numActions | integer | Number of actions in the category. |

## Example

```lua
local categoryName, numActions = GetActionLayerCategoryInfo(layerIndex, categoryIndex)
