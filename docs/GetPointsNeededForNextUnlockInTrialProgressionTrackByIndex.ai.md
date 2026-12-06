+++
title = "GetPointsNeededForNextUnlockInTrialProgressionTrackByIndex"
api_version = "101051"
category = "General"
+++

# GetPointsNeededForNextUnlockInTrialProgressionTrackByIndex

Returns the number of points required to reach the next unlock in a trial progression track specified by index.

## Signature

```lua
GetPointsNeededForNextUnlockInTrialProgressionTrackByIndex(luaindex trackIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| trackIndex | luaindex | The index of the trial progression track. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| pointsNeeded | integer | The number of points required to reach the next unlock in the specified track. |

## Example

```lua
local trackIndex = 1
local currentPoints = GetPointsInTrialProgressionTrackByIndex(trackIndex)
local requiredPoints = GetPointsNeededForNextUnlockInTrialProgressionTrackByIndex(trackIndex)
local progress = currentPoints / requiredPoints
print("Progress: " .. progress)
