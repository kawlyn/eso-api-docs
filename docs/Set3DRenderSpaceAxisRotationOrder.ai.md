+++
title = "Set3DRenderSpaceAxisRotationOrder"
api_version = "101051"
category = "General"
+++

# Set3DRenderSpaceAxisRotationOrder

Sets the order of rotation for the axes in a 3D render space.

## Signature

```lua
Set3DRenderSpaceAxisRotationOrder([AxisRotationOrder|#AxisRotationOrder] axisRotationOrder)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| axisRotationOrder | [AxisRotationOrder|#AxisRotationOrder] | Sets the order of rotation for the axes in the 3D render space. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
window:Set3DRenderSpaceAxisRotationOrder(AXIS_ROTATION_ORDER_ZXY)
