+++
title = "ClaimAllRewardTrackRewards"
api_version = "101051"
category = "General"
+++

# ClaimAllRewardTrackRewards

Claims all rewards for a specified reward track type and reference track index.

## Signature

```lua
ClaimAllRewardTrackRewards([RewardTrackType|#RewardTrackType] rewardTrackType, luaindex referenceTrackIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardTrackType | [RewardTrackType|#RewardTrackType] | The type of the reward track. |
| referenceTrackIndex | luaindex | The index of the reference track. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local rewardTrackType = REWARD_TRACK_TYPE_VETERANCY
local referenceTrackIndex = 1
ClaimAllRewardTrackRewards(rewardTrackType, referenceTrackIndex)
