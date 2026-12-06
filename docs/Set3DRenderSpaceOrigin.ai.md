+++
title = "Set3DRenderSpaceOrigin"
api_version = "101051"
category = "General"
+++

# Set3DRenderSpaceOrigin

Sets the origin point for a 3D render space on a control.

## Signature

```lua
Set3DRenderSpaceOrigin(number xM, number yM, number zM)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| xM | number | The X coordinate offset. |
| yM | number | The Y coordinate offset. |
| zM | number | The Z coordinate offset. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
self.control:Set3DRenderSpaceOrigin(0, 0, cameraPlaneMetrics.depthFromCamera)
