+++
title = "HasUnclaimedRewardTrackRewards"
api_version = "101051"
category = "General"
+++

# HasUnclaimedRewardTrackRewards

Checks if a specific reward track has unclaimed rewards based on the track type, index, and component.

## Signature

```lua
HasUnclaimedRewardTrackRewards(*[RewardTrackType|#RewardTrackType]* _rewardTrackType_, *luaindex* _referenceTrackIndex_, *[RewardTrackComponent|#RewardTrackComponent]* _rewardTrackComponent_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardTrackType | [RewardTrackType|#RewardTrackType] | The type of the reward track. |
| referenceTrackIndex | luaindex | The index of the reward track. |
| rewardTrackComponent | [RewardTrackComponent|#RewardTrackComponent] | The component of the reward track. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasUnclaimedRewards | bool | True if the track has unclaimed rewards, false otherwise. |

## Example

```lua
local hasRewards = HasUnclaimedRewardTrackRewards(REWARD_TRACK_TYPE_VETERANCY, 0, REWARD_TRACK_COMPONENT_RANK)
