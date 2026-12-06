+++
title = "SetColor"
api_version = "101051"
category = "General"
+++

# SetColor

Sets the color of a control using red, green, blue, and alpha values.

## Signature

```lua
SetColor(number r, number g, number b, number a)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| r | number | Red component. |
| g | number | Green component. |
| b | number | Blue component. |
| a | number | Alpha component. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
self.lockOverlay:SetColor(0, 0, 0, 0.65)
self.quantityLabel:SetColor(ZO_BLACK:UnpackRGB())
