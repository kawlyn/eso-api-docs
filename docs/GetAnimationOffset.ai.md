+++
title = "GetAnimationOffset"
api_version = "101051"
category = "General"
+++

# GetAnimationOffset

Retrieves the offset value for a specific animation timeline.

## Signature

```lua
GetAnimationOffset(*object* _animation_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| animation | object | The animation object to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| offset | integer | The offset value for the animation. |

## Example

```lua
local fadeInAnimation = fadeTimeline:GetAnimation(1)
local fadeInDelay = fadeTimeline:GetAnimationOffset(fadeInAnimation)
