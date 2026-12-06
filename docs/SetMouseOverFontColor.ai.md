+++
title = "SetMouseOverFontColor"
api_version = "101051"
category = "General"
+++

# SetMouseOverFontColor

Sets the font color of a control when the mouse cursor is over it.

## Signature

```lua
SetMouseOverFontColor(number r, number g, number b, number a)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| r | number | |
| g | number | |
| b | number | |
| a | number | |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | |

## Example

```lua
self.concedeButton:SetMouseOverFontColor(ZO_ERROR_COLOR:GetBright():UnpackRGBA())
