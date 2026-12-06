+++
title = "GetRewardTrackRewardClaimedState"
api_version = "101051"
category = "General"
+++

# GetRewardTrackRewardClaimedState

Checks the claimed state of a specific reward within a reward track and returns flags indicating if the reward is a fallback or infinitely repeatable.

## Signature

```lua
GetRewardTrackRewardClaimedState(*[RewardTrackType|#RewardTrackType]* _rewardTrackType_, *luaindex* _referenceTrackIndex_, *luaindex* _tier_, *[RewardTrackComponent|#RewardTrackComponent]* _rewardTrackComponent_, *luaindex* _rewardIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardTrackType | [RewardTrackType|#RewardTrackType] | The type of the reward track. |
| referenceTrackIndex | luaindex | The index of the specific reward track. |
| tier | luaindex | The tier within the reward track. |
| rewardTrackComponent | [RewardTrackComponent|#RewardTrackComponent] | The specific component of the reward track. |
| rewardIndex | luaindex | The index of the specific reward. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isClaimed | bool | True if the reward has been claimed. |
| isFallback | bool | True if the reward is a fallback. |
| isInfinitelyRepeatableReward | bool | True if the reward can be claimed infinitely. |

## Example

```lua
local tomeIndex = 1
local tierIndex = 1
local component = REWARD_TRACK_COMPONENT_TOME
local rewardIndex = 1
local isClaimed, isFallback, isInfinitelyRepeatable = GetRewardTrackRewardClaimedState(REWARD_TRACK_TYPE_TAMRIEL_TOMES, tomeIndex, tierIndex, component, rewardIndex)
