+++
title = "ProjectRectToScreenAndComputeAABBPoint"
api_version = "101051"
category = "General"
+++

# ProjectRectToScreenAndComputeAABBPoint

Projects a rectangle's anchor point to screen coordinates and calculates the Axis-Aligned Bounding Box (AABB) point.

## Signature

```lua
ProjectRectToScreenAndComputeAABBPoint(point)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| point | AnchorPosition | The anchor position to project. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| screenX | number | The X coordinate on the screen. |
| screenY | number | The Y coordinate on the screen. |

## Example

```lua
local screenX, screenY = self.control:ProjectRectToScreenAndComputeAABBPoint(anchor)
