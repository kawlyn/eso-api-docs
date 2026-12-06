+++
title = "GetCurrentlyAttunedTrialProgressionTrack"
api_version = "101051"
category = "General"
+++

# GetCurrentlyAttunedTrialProgressionTrack

Returns the index of the trial progression track the player is currently attuned to.

## Signature

```lua
GetCurrentlyAttunedTrialProgressionTrack()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| trackIndex | luaindex:nilable | The index of the trial progression track the player is currently attuned to. |

## Example

```lua
local currentTrialProgressionTrack = GetCurrentlyAttunedTrialProgressionTrack()
if currentTrialProgressionTrack then
    local points = GetPointsInTrialProgressionTrackByIndex(currentTrialProgressionTrack)
end
