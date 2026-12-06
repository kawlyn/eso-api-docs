+++
title = "GetNormalizedCameraFacing"
api_version = "101051"
category = "General"
+++

# GetNormalizedCameraFacing

Returns the normalized facing direction of the camera, which can be used to calculate lighting effects based on the angle between the camera and a light source.

## Signature

```lua
GetNormalizedCameraFacing()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| normalizedCameraFacingValue | number | The normalized facing direction of the camera. |

## Example

```lua
local facing = textureControl:GetNormalizedCameraFacing()
