+++
title = "Get3DRenderSpaceOrientation"
api_version = "101051"
category = "General"
+++

# Get3DRenderSpaceOrientation

Returns the pitch, yaw, and roll angles in radians for a control's 3D render space.

## Signature

```lua
Get3DRenderSpaceOrientation()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| pitchRadians | number | The pitch angle in radians. |
| yawRadians | number | The yaw angle in radians. |
| rollRadians | number | The roll angle in radians. |

## Example

```lua
local pitch, yaw, roll = control:Get3DRenderSpaceOrientation()
