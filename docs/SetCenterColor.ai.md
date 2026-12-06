+++
title = "SetCenterColor"
api_version = "101051"
category = "General"
+++

# SetCenterColor

Sets the center color of a backdrop or texture control.

## Signature

```lua
SetCenterColor(number r, number g, number b, number a)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| r | number | The red channel value. |
| g | number | The green channel value. |
| b | number | The blue channel value. |
| a | number | The alpha channel value. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local backdrop = CreateControl("MyBackdrop", parent, BACKDROP_CONTROL)
backdrop:SetCenterColor(1, 0, 0, 1)
