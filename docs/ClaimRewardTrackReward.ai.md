+++
title = "ClaimRewardTrackReward"
api_version = "101051"
category = "General"
+++

# ClaimRewardTrackReward

Claims a reward from a specific track, tier, and component.

## Signature

```lua
ClaimRewardTrackReward([RewardTrackType|#RewardTrackType] rewardTrackType, luaindex referenceTrackIndex, luaindex tier, [RewardTrackComponent|#RewardTrackComponent] rewardTrackComponent, luaindex rewardIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardTrackType | [RewardTrackType|#RewardTrackType] | The type of the reward track. |
| referenceTrackIndex | luaindex | The index of the reference track. |
| tier | luaindex | The tier index. |
| rewardTrackComponent | [RewardTrackComponent|#RewardTrackComponent] | The component of the reward track. |
| rewardIndex | luaindex | The index of the reward. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local trackIndex = self:GetTamrielTomeIndex()
local tierIndex = self:GetTierIndex()
local component = self:GetRewardComponent()
local rewardIndex = self:GetRewardIndex()
ClaimRewardTrackReward(REWARD_TRACK_TYPE_TAMRIEL_TOMES, trackIndex, tierIndex, component, rewardIndex)
