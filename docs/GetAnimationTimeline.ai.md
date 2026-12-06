+++
title = "GetAnimationTimeline"
api_version = "101051"
category = "General"
+++

# GetAnimationTimeline

Retrieves a timeline object from a control or animation, optionally specifying an index.

## Signature

```lua
GetAnimationTimeline(luaindex timelineIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| timelineIndex | luaindex | The index of the timeline to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| timeline | object | The requested timeline object. |

## Example

```lua
local nestedTimeline = control.timeline:GetAnimationTimeline(1)
