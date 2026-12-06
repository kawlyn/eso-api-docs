+++
title = "GetTrialProgressionTrackPointsIconByIndex"
api_version = "101051"
category = "General"
+++

# GetTrialProgressionTrackPointsIconByIndex

Returns the icon texture name for trial progression points at the specified track index.

## Signature

```lua
GetTrialProgressionTrackPointsIconByIndex(*luaindex* _trackIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| trackIndex | luaindex | The index of the trial progression track. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| pointsIcon | textureName | The icon texture name for the trial progression points. |

## Example

```lua
local pointsIcon = GetTrialProgressionTrackPointsIconByIndex(1)
