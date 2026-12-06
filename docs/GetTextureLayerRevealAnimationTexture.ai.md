+++
title = "GetTextureLayerRevealAnimationTexture"
api_version = "101051"
category = "General"
+++

# GetTextureLayerRevealAnimationTexture

Returns the texture name associated with the specified texture layer reveal animation ID.

## Signature

```lua
GetTextureLayerRevealAnimationTexture(*integer* _animationId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| animationId | integer | The ID of the texture layer reveal animation. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| texture | textureName | The name of the texture associated with the animation. |

## Example

```lua
local animationId = GetLevelUpTextureLayerRevealAnimation(level, 1)
local texture = GetTextureLayerRevealAnimationTexture(animationId)
layer:SetTexture(texture)
