+++
title = "SetAlphaValues"
api_version = "101051"
category = "General"
+++

# SetAlphaValues

Sets the start and end alpha values for an animation timeline.

## Signature

```lua
SetAlphaValues(number startAlpha, number endAlpha)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| startAlpha | number | The initial alpha value for the animation. |
| endAlpha | number | The final alpha value for the animation. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local currentAlpha = self:GetAlpha()
local targetAlpha = 0
self.alphaAnimation:SetAlphaValues(currentAlpha, targetAlpha)
