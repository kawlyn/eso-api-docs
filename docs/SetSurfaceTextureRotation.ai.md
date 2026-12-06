+++
title = "SetSurfaceTextureRotation"
api_version = "101051"
category = "General"
+++

# SetSurfaceTextureRotation

Sets the rotation angle and pivot point for a surface texture on a control.

## Signature

```lua
SetSurfaceTextureRotation(*luaindex* _surfaceIndex_, *number* _angleInRadians_, *number* _normalizedRotationPointX_, *number* _normalizedRotationPointY_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| surfaceIndex | luaindex | The index of the surface texture to rotate. |
| angleInRadians | number | The rotation angle in radians. |
| normalizedRotationPointX | number | The normalized X coordinate (0.0 to 1.0) of the rotation pivot point. |
| normalizedRotationPointY | number | The normalized Y coordinate (0.0 to 1.0) of the rotation pivot point. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local function RotationParameterFactory(control, layerIndex)
    return function(rotationValue)
        control:SetSurfaceTextureRotation(layerIndex, rotationValue)
    end
end
