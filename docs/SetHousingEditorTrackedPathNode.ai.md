+++
title = "SetHousingEditorTrackedPathNode"
api_version = "101051"
category = "General"
+++

# SetHousingEditorTrackedPathNode

Sets the tracked path node for the housing editor based on the provided furniture ID and path index.

## Signature

```lua
SetHousingEditorTrackedPathNode(id64 placedFurnitureId, luaindex pathIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| placedFurnitureId | id64 | The ID of the placed furniture. |
| pathIndex | luaindex | The index of the path node on the furniture. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local furnitureId = housingObject:GetFurnitureId()
local pathIndex = housingObject:GetPathIndex()
SetHousingEditorTrackedPathNode(furnitureId, pathIndex)
