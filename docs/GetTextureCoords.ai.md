+++
title = "GetTextureCoords"
api_version = "101051"
category = "General"
+++

# GetTextureCoords

Retrieves the current texture coordinates (left, right, top, and bottom) of a texture control.

## Signature

```lua
GetTextureCoords()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| left | number | The left coordinate of the texture. |
| right | number | The right coordinate of the texture. |
| top | number | The top coordinate of the texture. |
| bottom | number | The bottom coordinate of the texture. |

## Example

```lua
local left, right, top, bottom = self:GetTextureCoords()
