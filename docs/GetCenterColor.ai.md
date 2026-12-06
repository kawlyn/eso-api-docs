+++
title = "GetCenterColor"
api_version = "101051"
category = "General"
+++

# GetCenterColor

Returns the RGBA color values of the center color of a backdrop or color object.

## Signature

```lua
GetCenterColor()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| r | number | The red component of the color. |
| g | number | The green component of the color. |
| b | number | The blue component of the color. |
| a | number | The alpha component of the color. |

## Example

```lua
local r, g, b, a = self:GetCenterColor()
