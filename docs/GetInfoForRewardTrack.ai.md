+++
title = "GetInfoForRewardTrack"
api_version = "101051"
category = "General"
+++

# GetInfoForRewardTrack

Returns information about a specific reward track, including its ID, current tier, progress to the next tier, and end time.

## Signature

```lua
GetInfoForRewardTrack(*[RewardTrackType|#RewardTrackType]* _rewardTrackType_, *luaindex* _referenceTrackIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardTrackType | [RewardTrackType|#RewardTrackType] | The type of the reward track. |
| referenceTrackIndex | luaindex | The index of the reward track. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| trackId | integer | The ID of the reward track. |
| currentTier | luaindex | The current tier of the reward track. |
| progressToNextTier | integer | The progress value towards the next tier. |
| endTime | integer | The end time of the reward track. |

## Example

```lua
local _, currentTier, progressToNextTier = GetInfoForRewardTrack(REWARD_TRACK_TYPE_TAMRIEL_TOMES, 0)
