+++
title = "Get3DRenderSpaceForward"
api_version = "101051"
category = "General"
+++

# Get3DRenderSpaceForward

Returns the forward vector of the 3D render space.

## Signature

```lua
Get3DRenderSpaceForward()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| x | number | The x component of the forward vector. |
| y | number | The y component of the forward vector. |
| z | number | The z component of the forward vector. |

## Example

```lua
local forwardX, forwardY, forwardZ = cameraControl:Get3DRenderSpaceForward()
