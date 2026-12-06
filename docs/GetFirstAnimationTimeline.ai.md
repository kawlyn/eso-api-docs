+++
title = "GetFirstAnimationTimeline"
api_version = "101051"
category = "General"
+++

# GetFirstAnimationTimeline

Retrieves the first animation timeline from an animation object.

## Signature

```lua
GetFirstAnimationTimeline()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| timeline | object | The first animation timeline of the animation object. |

## Example

```lua
local rotationTimeline = animation:GetFirstAnimationTimeline()
