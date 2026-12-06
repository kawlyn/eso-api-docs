+++
title = "IsPassiveUnlockedInTrialProgressionTrackByIndex"
api_version = "101051"
category = "General"
+++

# IsPassiveUnlockedInTrialProgressionTrackByIndex

Checks whether a specific passive ability is unlocked within a trial progression track at the given indices.

## Signature

```lua
IsPassiveUnlockedInTrialProgressionTrackByIndex(luaindex trackIndex, luaindex passiveIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| trackIndex | luaindex | The index of the trial progression track. |
| passiveIndex | luaindex | The index of the passive ability within the track. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isUnlocked | bool | `true` if the passive is unlocked, `false` otherwise. |

## Example

```lua
local isUnlocked = IsPassiveUnlockedInTrialProgressionTrackByIndex(0, 0)
