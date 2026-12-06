+++
title = "GetPointsInTrialProgressionTrackByIndex"
api_version = "101051"
category = "General"
+++

# GetPointsInTrialProgressionTrackByIndex

Retrieves the number of points for a specific trial progression track index.

## Signature

```lua
GetPointsInTrialProgressionTrackByIndex(*luaindex* _trackIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| trackIndex | luaindex | The index of the trial progression track. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| points | integer | The number of points in the specified trial progression track. |

## Example

```lua
local currentTrackPoints = GetPointsInTrialProgressionTrackByIndex(trackIndex)
