+++
title = "GetColorAsRGB"
api_version = "101051"
category = "General"
+++

# GetColorAsRGB

Returns the red, green, and blue components of a color.

## Signature

```lua
GetColorAsRGB()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| | | |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| red | number | The red component of the color. |
| green | number | The green component of the color. |
| blue | number | The blue component of the color. |

## Example

```lua
local r, g, b = self.colorSelect:GetColorAsRGB()
