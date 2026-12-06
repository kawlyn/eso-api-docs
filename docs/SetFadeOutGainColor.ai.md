+++
title = "SetFadeOutGainColor"
api_version = "101051"
category = "General"
+++

# SetFadeOutGainColor

Sets the color used when a status bar fades in.

## Signature

```lua
SetFadeOutGainColor(number r, number g, number b, number a)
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
local r, g, b, a = 1, 1, 1, 1
control:SetFadeOutGainColor(r, g, b, a)
