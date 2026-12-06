+++
title = "SetBaseTextureCoords"
api_version = "101051"
category = "General"
+++

# SetBaseTextureCoords

Sets the base texture coordinates for an animation or texture object.

## Signature

```lua
SetBaseTextureCoords(number left, number right, number top, number bottom)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| left | number | The left coordinate value. |
| right | number | The right coordinate value. |
| top | number | The top coordinate value. |
| bottom | number | The bottom coordinate value. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
animation:SetBaseTextureCoords(0, 1, 0, 1)
