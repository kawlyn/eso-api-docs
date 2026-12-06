+++
title = "GetNumPlacedFurniturePreviewActions"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetNumPlacedFurniturePreviewActions

Returns the number of preview actions available for a specific placed furniture variation.

## Signature

```lua
GetNumPlacedFurniturePreviewActions(id64 furnitureId, luaindex variation)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureId | id64 | The ID of the placed furniture. |
| variation | luaindex | The index of the furniture variation. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numActions | integer | The number of preview actions. |

## Example

```lua
local numActions = GetNumPlacedFurniturePreviewActions(furnitureId, variationIndex)
