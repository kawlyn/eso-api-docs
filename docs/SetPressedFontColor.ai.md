+++
title = "SetPressedFontColor"
api_version = "101051"
category = "General"
+++

# SetPressedFontColor

Sets the font color of the control when it is pressed.

## Signature

```lua
SetPressedFontColor(number r, number g, number b, number a)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| r | number | Red channel. |
| g | number | Green channel. |
| b | number | Blue channel. |
| a | number | Alpha channel. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local button = GetControl(1, "MyButton")
button:SetPressedFontColor(1.0, 0.0, 0.0, 1.0)
