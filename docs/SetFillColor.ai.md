+++
title = "SetFillColor"
api_version = "101051"
category = "General"
+++

# SetFillColor

Sets the fill color of a control using red, green, blue, and alpha values.

## Signature

```lua
SetFillColor(number r, number g, number b, number a)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| r | number | The red component of the color. |
| g | number | The green component of the color. |
| b | number | The blue component of the color. |
| a | number | The alpha component of the color. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local control = GetControl(1, "MyControl")
control:SetFillColor(1, 1, 1, 1)
