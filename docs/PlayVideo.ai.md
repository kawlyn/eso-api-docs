+++
title = "PlayVideo"
api_version = "101051"
category = "General"
+++

# PlayVideo

Plays a video file with specified playback settings such as background play, looping, and skipping behavior.

## Signature

```lua
PlayVideo(string filename, bool playImmediately, VideoSkipMode skipMode, integer subtitleId, bool playInBackground, bool loopPlayback, bool mutePlayback)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| filename | string | The name of the video file to play. |
| playImmediately | bool | Whether to start playing immediately. |
| skipMode | [VideoSkipMode|#VideoSkipMode] | The mode for skipping video content. |
| subtitleId | integer | The ID of the subtitle track to display. |
| playInBackground | bool | Whether to play the video in the background. |
| loopPlayback | bool | Whether to loop the video playback. |
| mutePlayback | bool | Whether to mute the video playback. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local PLAY_IMMEDIATELY = true
local PLAY_IN_BACKGROUND = true
local LOOP = true
PlayVideo("MyMovie.mp4", PLAY_IMMEDIATELY, VIDEO_SKIP_MODE_NO_SKIP, nil, PLAY_IN_BACKGROUND, LOOP)
