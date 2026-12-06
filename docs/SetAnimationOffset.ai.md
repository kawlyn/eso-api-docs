+++
title = "SetAnimationOffset"
api_version = "101051"
category = "General"
+++

# SetAnimationOffset

Sets the start time offset for an animation within a timeline.

## Signature

```lua
SetAnimationOffset(*object* _animation_, *integer* _offset_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| animation | object | The animation object. |
| offset | integer | The offset in milliseconds. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local animation = self.timeline:GetAnimation(1)
self.timeline:SetAnimationOffset(animation, 1000)
