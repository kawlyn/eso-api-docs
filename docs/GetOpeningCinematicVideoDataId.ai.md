+++
title = "GetOpeningCinematicVideoDataId"
api_version = "101051"
category = "General"
+++

# GetOpeningCinematicVideoDataId

Gets the video data ID for the opening cinematic sequence.

## Signature

```lua
GetOpeningCinematicVideoDataId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| openingCinematicVideoDataId | integer | The video data ID for the opening cinematic sequence. |

## Example

```lua
local videoDataId = GetOpeningCinematicVideoDataId()
ZO_PlayVideoAndAdvance(PlayVideoById, videoDataId, QUEUE_VIDEO, VIDEO_SKIP_MODE_REQUIRE_CONFIRMATION_FOR_SKIP)
