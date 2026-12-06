+++
title = "PlayVideoById"
api_version = "101051"
category = "General"
+++

# PlayVideoById

Plays a video using the specified data ID, optionally immediately, and with a specified skip mode.

## Signature

```lua
PlayVideoById(*integer* _videoDataId_, *bool* _playImmediately_, *[VideoSkipMode|#VideoSkipMode]* _skipMode_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| videoDataId | integer | The ID of the video data to play. |
| playImmediately | bool | Whether to start playing the video immediately. |
| skipMode | [VideoSkipMode|#VideoSkipMode] | The mode for skipping the video. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local videoDataId = 12345
local PLAY_IMMEDIATELY = true
PlayVideoById(videoDataId, PLAY_IMMEDIATELY, VIDEO_SKIP_MODE_REQUIRE_CONFIRMATION_FOR_SKIP)
