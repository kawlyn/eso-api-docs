+++
title = "GetPlaybackLoopsRemaining"
api_version = "101051"
category = "General"
+++

# GetPlaybackLoopsRemaining

Returns the number of playback loops remaining for a timeline.

## Signature

```lua
GetPlaybackLoopsRemaining()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| loopsRemaining | integer | The number of playback loops remaining. |

## Example

```lua
local remainingPlaybackLoops = self.categoryFlashAnimationTimeline:GetPlaybackLoopsRemaining()
