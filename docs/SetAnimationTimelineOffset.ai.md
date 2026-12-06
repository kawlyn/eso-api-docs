+++
title = "SetAnimationTimelineOffset"
api_version = "101051"
category = "General"
+++

# SetAnimationTimelineOffset

Sets the offset for a specific animation timeline object.

## Signature

```lua
SetAnimationTimelineOffset(*object* _animation_, *integer* _offset_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| animation | object | The animation timeline object to modify. |
| offset | integer | The offset value to apply. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local nestedTimeline = timeline:GetAnimationTimeline(1)
local delay = 0
timeline:SetAnimationTimelineOffset(nestedTimeline, delay)
