+++
title = "GetBackgroundImageForTrialProgressionTrackByIndex"
api_version = "101051"
category = "General"
+++

# GetBackgroundImageForTrialProgressionTrackByIndex

Retrieves the texture name for the background image of a specific trial progression track.

## Signature

```lua
GetBackgroundImageForTrialProgressionTrackByIndex(*luaindex* _trackIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| trackIndex | luaindex | Identifies the trial progression track to retrieve the background image for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| backgroundImage | textureName | Returns the texture name for the background image of the specified trial progression track. |

## Example

```lua
local backgroundTexture = GetBackgroundImageForTrialProgressionTrackByIndex(data.trackIndex)
