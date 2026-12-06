+++
title = "InsertAnimation"
api_version = "101051"
category = "General"
+++

# InsertAnimation

Adds an animation of the specified type to a timeline, animating the given control with the specified offset.

## Signature

```lua
InsertAnimation(*[AnimationType|#AnimationType]* _animationType_, *object* _animatedControl_, *integer* _offset_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| animationType | [AnimationType|#AnimationType] | The type of animation to insert into the timeline. |
| animatedControl | object | The control to animate. |
| offset | integer | The time offset in milliseconds. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| animation | object | The created animation object. |

## Example

```lua
local timeline = ANIMATION_MANAGER:CreateTimeline()
local animation = timeline:InsertAnimation(ANIMATION_TRANSLATE, self.windowControl, 0)
animation:SetDuration(1000)
