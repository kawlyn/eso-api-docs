+++
title = "Set3DRenderSpaceOrientation"
api_version = "101051"
category = "General"
+++

# Set3DRenderSpaceOrientation

Sets the orientation of a 3D render space control by specifying pitch, yaw, and roll angles in radians.

## Signature

```lua
Set3DRenderSpaceOrientation(number pitchRadians, number yawRadians, number rollRadians)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| pitchRadians | number | The pitch angle in radians. |
| yawRadians | number | The yaw angle in radians. |
| rollRadians | number | The roll angle in radians. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
control:Set3DRenderSpaceOrientation(math.rad(45), 0, 0)
