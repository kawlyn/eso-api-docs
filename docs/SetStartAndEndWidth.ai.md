+++
title = "SetStartAndEndWidth"
api_version = "101051"
category = "General"
+++

# SetStartAndEndWidth

Sets the starting and ending width values for an animation.

## Signature

```lua
SetStartAndEndWidth(number startWidth, number endWidth)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| startWidth | number | The width value at the start of the animation. |
| endWidth | number | The width value at the end of the animation. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local sizeAnimation = GetAnimationControl()
sizeAnimation:SetStartAndEndWidth(0, 100)
