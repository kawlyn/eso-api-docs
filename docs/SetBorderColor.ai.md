+++
title = "SetBorderColor"
api_version = "101051"
category = "General"
+++

# SetBorderColor

Sets the RGBA color values for the border of a polygon or polygon blob.

## Signature

```lua
SetBorderColor(number r, number g, number b, number a)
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
self.polygon:SetBorderColor(1, 0, 0, 1)
