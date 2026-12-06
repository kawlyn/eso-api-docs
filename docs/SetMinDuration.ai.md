+++
title = "SetMinDuration"
api_version = "101051"
category = "General"
+++

# SetMinDuration

Sets the minimum duration for an animation timeline.

## Signature

```lua
SetMinDuration(integer minDuration)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| minDuration | integer | The minimum duration in milliseconds. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local timeline = GetAnimationTimeline()
timeline:SetMinDuration(1000)
