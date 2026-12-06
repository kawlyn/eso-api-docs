+++
title = "GetTextureFileDimensions"
api_version = "101051"
category = "General"
+++

# GetTextureFileDimensions

Returns the pixel width and height of the texture file currently set on a control.

## Signature

```lua
GetTextureFileDimensions()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| pixelWidth | integer | The width of the texture in pixels. |
| pixelHeight | integer | The height of the texture in pixels. |

## Example

```lua
local originalX, originalY = texture:GetTextureFileDimensions()
