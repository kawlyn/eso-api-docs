+++
title = "GetPlacedFurniturePreviewActionDisplayName"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetPlacedFurniturePreviewActionDisplayName

Returns the display name of a specific action for a placed furniture preview.

## Signature

```lua
GetPlacedFurniturePreviewActionDisplayName(id64 furnitureId, luaindex variation, luaindex action)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureId | id64 | The ID of the placed furniture. |
| variation | luaindex | The index of the furniture variation. |
| action | luaindex | The index of the action. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| actionDisplayName | string | The display name of the action. |

## Example

```lua
local name = GetPlacedFurniturePreviewActionDisplayName(furnitureId, variationIndex, actionIndex)
