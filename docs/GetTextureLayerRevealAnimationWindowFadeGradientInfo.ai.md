+++
title = "GetTextureLayerRevealAnimationWindowFadeGradientInfo"
api_version = "101051"
category = "General"
+++

# GetTextureLayerRevealAnimationWindowFadeGradientInfo

Retrieves the X and Y coordinates and normalized distance for a specific gradient index of a texture layer reveal animation window.

## Signature

```lua
GetTextureLayerRevealAnimationWindowFadeGradientInfo(*integer* _animationId_, *luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| animationId | integer | The animation ID. |
| index | luaindex | The gradient index. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| x | number | The X coordinate. |
| y | number | The Y coordinate. |
| normalizedDistance | number | The normalized distance. |

## Example

```lua
local x, y, normalizedDistance = GetTextureLayerRevealAnimationWindowFadeGradientInfo(animationId, gradientIndex)
if normalizedDistance > 0 then
    layer:SetWindowFadeGradient(gradientIndex, x, y, normalizedDistance)
end
