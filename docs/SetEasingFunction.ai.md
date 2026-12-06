+++
title = "SetEasingFunction"
api_version = "101051"
category = "General"
+++

# SetEasingFunction

Sets the easing function used to calculate the value of an animation or object over time.

## Signature

```lua
SetEasingFunction(function functionRef)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| functionRef | function | The easing function to apply. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local rotateAnimation = animationTimeline:InsertAnimation(ANIMATION_ROTATE3D, nil, 0)
rotateAnimation:SetDuration(1000)
rotateAnimation:SetEasingFunction(CardFloatEase)
