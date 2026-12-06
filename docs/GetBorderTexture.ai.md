+++
title = "GetBorderTexture"
api_version = "101051"
category = "General"
+++

# GetBorderTexture

Returns the texture file string for a border.

## Signature

```lua
GetBorderTexture()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| textureFile | string | The texture file string for the border. |

## Example

```lua
local texture = perkData:GetBorderTexture()
self.border:SetTexture(texture)
