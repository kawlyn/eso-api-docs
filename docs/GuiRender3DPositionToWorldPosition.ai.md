+++
title = "GuiRender3DPositionToWorldPosition"
api_version = "101051"
category = "General"
+++

# GuiRender3DPositionToWorldPosition

Converts a 3D position in render space to a world position.

## Signature

```lua
GuiRender3DPositionToWorldPosition(number renderX, number renderY, number renderZ)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| renderX | number | The X coordinate in render space. |
| renderY | number | The Y coordinate in render space. |
| renderZ | number | The Z coordinate in render space. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| worldX | integer | The resulting X coordinate in world space. |
| worldY | integer | The resulting Y coordinate in world space. |
| worldZ | integer | The resulting Z coordinate in world space. |

## Example

```lua
local worldX, worldY, worldZ = GuiRender3DPositionToWorldPosition(renderX, renderY, renderZ)
