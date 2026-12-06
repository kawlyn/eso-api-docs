+++
title = "GetActionLayerInfo"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetActionLayerInfo

Returns the name and the number of categories for a specific action layer index.

## Signature

```lua
GetActionLayerInfo(luaindex layerIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| layerIndex | luaindex | The index of the action layer to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| layerName | string | The name of the action layer. |
| numLayerCategories | integer | The number of categories within the action layer. |

## Example

```lua
local layerName, numCategories = GetActionLayerInfo(1)
