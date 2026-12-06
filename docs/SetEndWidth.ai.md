+++
title = "SetEndWidth"
api_version = "101051"
category = "General"
+++

# SetEndWidth

Sets the width of the end of an animation timeline.

## Signature

```lua
SetEndWidth(*number* _endWidth_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| endWidth | number | The width value to set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local sizeAnimation = animationTimeline.areaTexture.animationIn:GetAnimation(5)
local areaTextureWidth, areaTextureHeight = CalculateAreaTextureEndDimensions(animatedControl)
if sizeAnimation:IsPlaying() then
    sizeAnimation:SetEndWidth(areaTextureWidth)
end
