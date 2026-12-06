+++
title = "GetActiveCutsceneVideoDataId"
api_version = "101051"
category = "General"
+++

# GetActiveCutsceneVideoDataId

Returns the unique identifier for the currently active cutscene video.

## Signature

```lua
GetActiveCutsceneVideoDataId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| videoDataId | integer | The unique identifier for the currently active cutscene video. |

## Example

```lua
local videoDataId = GetActiveCutsceneVideoDataId()
if videoDataId ~= 0 then
    PlayVideoById(videoDataId, true, VIDEO_SKIP_MODE_REQUIRE_CONFIRMATION_FOR_SKIP)
end
