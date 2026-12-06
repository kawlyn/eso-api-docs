+++
title = "GetTextureFileName"
api_version = "101051"
category = "General"
+++

# GetTextureFileName

Returns the filename of the texture currently set on the texture control.

## Signature

```lua
GetTextureFileName()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| filename | string | The filename of the texture. |

## Example

```lua
local textureName = textureControl:GetTextureFileName()
textureControl:SetTexture(textureName)
