+++
title = "SetEdgeColor"
api_version = "101051"
category = "General"
+++

# SetEdgeColor

Sets the color of the edge for a control.

## Signature

```lua
SetEdgeColor(number r, number g, number b, number a)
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
local control = CONTROL_NAME
control:SetEdgeColor(ZO_NORMAL_TEXT:UnpackRGB())
