+++
title = "SetTextureCoordsRotation"
api_version = "101051"
category = "General"
+++

# SetTextureCoordsRotation

Sets the rotation of the texture coordinates for a control.

## Signature

```lua
SetTextureCoordsRotation(*number* _angleInRadians_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| angleInRadians | number | The angle in radians to rotate the texture coordinates. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
arrowTexture:SetTextureCoordsRotation(0)
arrowTexture:SetTextureCoordsRotation(ZO_PI)
arrowTexture:SetTextureCoordsRotation(ZO_PI/2)
