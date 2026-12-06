+++
title = "GetTextureLayerRevealAnimationBlendMode"
api_version = "101051"
category = "General"
+++

# GetTextureLayerRevealAnimationBlendMode

Returns the blend mode used for a texture layer reveal animation.

## Signature

```lua
GetTextureLayerRevealAnimationBlendMode(*integer* _animationId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| animationId | integer | The ID of the texture layer reveal animation. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| blendMode | TextureBlendMode | The blend mode used for the texture layer reveal animation. |

## Example

```lua
layer:SetTextureBlendMode(GetTextureLayerRevealAnimationBlendMode(animationId))
