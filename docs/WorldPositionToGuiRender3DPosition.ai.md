+++
title = "WorldPositionToGuiRender3DPosition"
api_version = "101051"
category = "General"
+++

# WorldPositionToGuiRender3DPosition

Converts world coordinates to render coordinates for a GUI window.

## Signature

```lua
WorldPositionToGuiRender3DPosition(*integer* _worldX_, *integer* _worldY_, *integer* _worldZ_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| worldX | integer | None |
| worldY | integer | None |
| worldZ | integer | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| renderX | number | None |
| renderY | number | None |
| renderZ | number | None |

## Example

```lua
local renderX, renderY, renderZ = WorldPositionToGuiRender3DPosition(centerX, centerY, centerZ)
window:Set3DRenderSpaceOrigin(renderX, renderY, renderZ)
