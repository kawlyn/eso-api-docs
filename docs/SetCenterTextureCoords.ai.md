+++
title = "SetCenterTextureCoords"
api_version = "101051"
category = "General"
+++

# SetCenterTextureCoords

Sets the texture coordinates for the center part of a control's texture.

## Signature

```lua
SetCenterTextureCoords(number left, number right, number top, number bottom)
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
fakeControl:SetCenterTextureCoords(1 - halfTextureRatioX, halfTextureRatioX, 1 - halfTextureRatioY, halfTextureRatioY)
