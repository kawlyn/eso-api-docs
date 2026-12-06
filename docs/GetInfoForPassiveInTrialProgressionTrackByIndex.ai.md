+++
title = "GetInfoForPassiveInTrialProgressionTrackByIndex"
api_version = "101051"
category = "General"
+++

# GetInfoForPassiveInTrialProgressionTrackByIndex

Retrieves information about a specific passive ability within a trial progression track at the given indices.

## Signature

```lua
GetInfoForPassiveInTrialProgressionTrackByIndex(luaindex trackIndex, luaindex passiveIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| trackIndex | luaindex | The index of the trial progression track. |
| passiveIndex | luaindex | The index of the passive ability within the track. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| cost | integer | The cost of the passive ability. |
| title | string | The title of the passive ability. |
| description | string | The description of the passive ability. |

## Example

```lua
local cost, title, description = GetInfoForPassiveInTrialProgressionTrackByIndex(trackIndex, passiveIndex)
