+++
title = "SetCurrentVideoPlaybackVolume"
api_version = "101051"
category = "General"
+++

# SetCurrentVideoPlaybackVolume

Sets the volume of the current video playback and specifies the duration of the volume transition.

## Signature

```lua
SetCurrentVideoPlaybackVolume(number volume, number lerpTime)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| volume | number | The target volume level for the video playback. |
| lerpTime | number | The duration of the volume transition. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetCurrentVideoPlaybackVolume(1.0, 4.0)
