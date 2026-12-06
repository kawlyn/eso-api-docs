+++
title = "GetTextureLayerRevealAnimationWindowDimensions"
api_version = "101051"
category = "General"
+++

# GetTextureLayerRevealAnimationWindowDimensions

Returns the normalized width and height of the window for a texture layer reveal animation.

## Signature

```lua
GetTextureLayerRevealAnimationWindowDimensions(*integer* _animationId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| animationId | integer | The ID of the texture layer reveal animation. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| normalizedWidth | number | The normalized width of the window. |
| normalizedHeight | number | The normalized height of the window. |

## Example

```lua
local width, height = GetTextureLayerRevealAnimationWindowDimensions(animationId)
