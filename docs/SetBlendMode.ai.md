+++
title = "SetBlendMode"
api_version = "101051"
category = "General"
+++

# SetBlendMode

Sets the blending mode for a texture control.

## Signature

```lua
SetBlendMode(*[TextureBlendMode|#TextureBlendMode]* _blendMode_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| blendMode | [TextureBlendMode|#TextureBlendMode] | The blending mode to apply. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local texture = control:CreateTexture()
texture:SetBlendMode(TEX_BLEND_MODE_ADD)
