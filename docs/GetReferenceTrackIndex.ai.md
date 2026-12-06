+++
title = "GetReferenceTrackIndex"
api_version = "101051"
category = "General"
+++

# GetReferenceTrackIndex

Returns the index of a specific reference track based on the provided track type and reference ID.

## Signature

```lua
GetReferenceTrackIndex(*[RewardTrackType|#RewardTrackType]* _rewardTrackType_, *integer* _referenceTrackId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardTrackType | [RewardTrackType|#RewardTrackType] | The type of reward track. |
| referenceTrackId | integer | The ID of the reference track. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| referenceTrackIndex | luaindex:nilable | The index of the reference track, or nil if the track is not found. |

## Example

```lua
local index = GetReferenceTrackIndex(REWARD_TRACK_TYPE_TAMRIEL_TOMES, tamrielTomeId)
