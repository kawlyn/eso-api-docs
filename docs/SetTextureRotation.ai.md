+++
title = "SetTextureRotation"
api_version = "101051"
category = "General"
+++

# SetTextureRotation

Sets the rotation angle and rotation point for a texture control.

## Signature

```lua
SetTextureRotation(number angleInRadians, number normalizedRotationPointX, number normalizedRotationPointY)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| angleInRadians | number | The rotation angle in radians. |
| normalizedRotationPointX | number | The X coordinate of the rotation point, normalized to the control's width. |
| normalizedRotationPointY | number | The Y coordinate of the rotation point, normalized to the control's height. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local texture = GetControl("MyControl", "Texture")
texture:SetTextureRotation(1.570796)
