+++
title = "SetPlaybackType"
api_version = "101051"
category = "General"
+++

# SetPlaybackType

Sets the playback type and maximum loop count for an animation timeline.

## Signature

```lua
SetPlaybackType([AnimationPlayback|#AnimationPlayback] playbackType, integer maxLoopCount)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| playbackType | AnimationPlayback | The type of playback (e.g., loop, ping-pong). |
| maxLoopCount | integer | The maximum number of times the animation should loop. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local anim = CreateSimpleAnimation(ANIMATION_TEXTURE, self.activationHighlight)
anim:GetTimeline():SetPlaybackType(ANIMATION_PLAYBACK_LOOP, LOOP_INDEFINITELY)
