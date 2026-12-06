+++
title = "HousingEditorGetPathNodeWorldPosition"
api_version = "101051"
category = "General"
+++

# HousingEditorGetPathNodeWorldPosition

Returns the world coordinates of a specific path node for a furniture item.

## Signature

```lua
HousingEditorGetPathNodeWorldPosition(id64 furnitureId, luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureId | id64 | The ID of the furniture item. |
| index | luaindex | The index of the path node. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| worldX | integer | The world X coordinate. |
| worldY | integer | The world Y coordinate. |
| worldZ | integer | The world Z coordinate. |

## Example

```lua
local worldX, worldY, worldZ = HousingEditorGetPathNodeWorldPosition(furnitureId, nodeIndex)
