+++
title = "GetTimeline"
api_version = "101051"
category = "General"
+++

# GetTimeline

Retrieves the timeline object associated with the animation.

## Signature

```lua
GetTimeline()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| owningTimeline | object | Retrieves the timeline object associated with the animation. |

## Example

```lua
local timeline = animation:GetTimeline()
if timeline then
    timeline:Stop()
end
