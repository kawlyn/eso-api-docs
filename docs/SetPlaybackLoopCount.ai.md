+++
title = "SetPlaybackLoopCount"
api_version = "101051"
category = "General"
+++

# SetPlaybackLoopCount

Sets the maximum number of playback loops for the timeline.

## Signature

```lua
SetPlaybackLoopCount(*integer* _maxLoopCount_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| maxLoopCount | integer | The maximum number of playback loops. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local newLoops = 5
self.warnAnimation:SetPlaybackLoopCount(newLoops)
