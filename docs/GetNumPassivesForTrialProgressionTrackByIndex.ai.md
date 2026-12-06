+++
title = "GetNumPassivesForTrialProgressionTrackByIndex"
api_version = "101051"
category = "General"
+++

# GetNumPassivesForTrialProgressionTrackByIndex

Returns the number of passives associated with a specific trial progression track index.

## Signature

```lua
GetNumPassivesForTrialProgressionTrackByIndex(luaindex trackIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| trackIndex | luaindex | The index of the trial progression track. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numPassives | integer | The number of passives for the specified track. |

## Example

```lua
local trackIndex = 1
local numPassives = GetNumPassivesForTrialProgressionTrackByIndex(trackIndex)
