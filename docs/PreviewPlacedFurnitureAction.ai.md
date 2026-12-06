+++
title = "PreviewPlacedFurnitureAction"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# PreviewPlacedFurnitureAction

Applies a specific variation and action to the preview of placed furniture.

## Signature

```lua
PreviewPlacedFurnitureAction(id64 furnitureId, luaindex variation, luaindex action)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureId | id64 | The ID of the placed furniture to preview. |
| variation | luaindex | The index of the furniture variation to apply. |
| action | luaindex | The index of the action to apply. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local furnitureId = 1234567890123456789
local variation = 1
local action = 0
PreviewPlacedFurnitureAction(furnitureId, variation, action)
