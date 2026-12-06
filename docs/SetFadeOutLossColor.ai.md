+++
title = "SetFadeOutLossColor"
api_version = "101051"
category = "General"
+++

# SetFadeOutLossColor

Sets the color used when a power bar fades out due to loss.

## Signature

```lua
SetFadeOutLossColor(number r, number g, number b, number a)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| r | number | Red channel value. |
| g | number | Green channel value. |
| b | number | Blue channel value. |
| a | number | Alpha channel value. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local r, g, b, a = 1, 0, 0, 1
statusBar:SetFadeOutLossColor(r, g, b, a)
