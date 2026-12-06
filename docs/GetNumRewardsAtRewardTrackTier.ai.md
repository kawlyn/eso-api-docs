+++
title = "GetNumRewardsAtRewardTrackTier"
api_version = "101051"
category = "General"
+++

# GetNumRewardsAtRewardTrackTier

Returns the number of rewards available at a specific tier and component of a reward track.

## Signature

```lua
GetNumRewardsAtRewardTrackTier(*integer* _rewardTrackId_, *luaindex* _tierIndex_, *[RewardTrackComponent|#RewardTrackComponent]* _rewardTrackComponent_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardTrackId | integer | The ID of the reward track. |
| tierIndex | luaindex | The index of the tier within the reward track. |
| rewardTrackComponent | [RewardTrackComponent|#RewardTrackComponent] | The component of the reward track to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numRewards | integer | The number of rewards at the specified tier and component. |

## Example

```lua
local numRewards = GetNumRewardsAtRewardTrackTier(rewardTrackId, tierIndex, REWARD_TRACK_COMPONENT_ITEM)
