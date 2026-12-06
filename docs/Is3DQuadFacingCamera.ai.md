+++
title = "Is3DQuadFacingCamera"
api_version = "101051"
category = "General"
+++

# Is3DQuadFacingCamera

Checks if a 3D quad is facing the camera.

## Signature

```lua
Is3DQuadFacingCamera()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isFacing | bool | True if the 3D quad is facing the camera, otherwise false. |

## Example

```lua
if not control:Is3DQuadFacingCamera() then
    -- Logic to handle when the quad is not facing the camera
end
