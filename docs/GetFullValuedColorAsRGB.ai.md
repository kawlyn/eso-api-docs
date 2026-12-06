+++
title = "GetFullValuedColorAsRGB"
api_version = "101051"
category = "General"
+++

# GetFullValuedColorAsRGB

Returns the red, green, and blue values of a color control.

## Signature

```lua
GetFullValuedColorAsRGB()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| red | number | The red component of the color. |
| green | number | The green component of the color. |
| blue | number | The blue component of the color. |

## Example

```lua
local fullR, fullG, fullB = self.colorSelect:GetFullValuedColorAsRGB()
self.valueTexture:SetGradientColors(ORIENTATION_VERTICAL, 0, 0, 0, 1, fullR, fullG, fullB, 1)
