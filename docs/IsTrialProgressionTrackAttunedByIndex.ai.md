+++
title = "IsTrialProgressionTrackAttunedByIndex"
api_version = "101051"
category = "General"
+++

# IsTrialProgressionTrackAttunedByIndex

Checks if a trial progression track is attuned at the specified index.

## Signature

```lua
IsTrialProgressionTrackAttunedByIndex(*luaindex* _trackIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| trackIndex | luaindex | The index of the trial progression track. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isAttuned | bool | True if the track is attuned, false otherwise. |

## Example

```lua
local isPerkUnlocked = IsTrialProgressionTrackAttunedByIndex(trackIndex) and IsPassiveUnlockedInTrialProgressionTrackByIndex(trackIndex, perkIndex)
