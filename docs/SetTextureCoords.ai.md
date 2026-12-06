+++
title = "SetTextureCoords"
api_version = "101051"
category = "General"
+++

# SetTextureCoords

Sets the texture coordinates for a control's texture.

## Signature

```lua
SetTextureCoords(number left, number right, number top, number bottom)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| left | number | The left coordinate. |
| right | number | The right coordinate. |
| top | number | The top coordinate. |
| bottom | number | The bottom coordinate. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
texture:SetTextureCoords(0, 1, 0, 1)
