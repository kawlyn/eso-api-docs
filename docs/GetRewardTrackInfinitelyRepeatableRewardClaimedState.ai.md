+++
title = "GetRewardTrackInfinitelyRepeatableRewardClaimedState"
api_version = "101051"
category = "General"
+++

# GetRewardTrackInfinitelyRepeatableRewardClaimedState

Returns the number of times an infinitely repeatable reward has been claimed and the number of times it can still be claimed.

## Signature

```lua
GetRewardTrackInfinitelyRepeatableRewardClaimedState(rewardTrackType, referenceTrackIndex, rewardTrackComponent)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardTrackType | [RewardTrackType](#RewardTrackType) | Type of the reward track. |
| referenceTrackIndex | luaindex | Index of the reward track. |
| rewardTrackComponent | [RewardTrackComponent](#RewardTrackComponent) | Component of the reward track. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numTimesAlreadyClaimed | integer:nilable | Number of times the reward has already been claimed. |
| numTimesStillClaimable | integer:nilable | Number of times the reward can still be claimed. |

## Example

```lua
local numTimesClaimed, numTimesStillClaimable = GetRewardTrackInfinitelyRepeatableRewardClaimedState(self.trackType, self.veterancyTrackIndex, self.index, self.component)
self.canClaim = numTimesStillClaimable and numTimesStillClaimable > 0
